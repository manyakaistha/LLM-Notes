(() => {
  'use strict';
  const root = document.documentElement;
  const themes = ['paper', 'midnight', 'scope', 'spectro', 'butter', 'mono'];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let motion = !reduced.matches;
  try { motion = localStorage.getItem('llm-notes-motion') !== 'off' && !reduced.matches; } catch {}
  let repaint = () => {};
  const toggle = document.querySelector('.motion-toggle');
  function updateControls() {
    document.querySelectorAll('.theme-option').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.palette === root.dataset.theme)));
    if (!toggle) return;
    toggle.textContent = reduced.matches ? 'Motion off (system preference)' : motion ? 'Pause header motion' : 'Enable header motion';
    toggle.setAttribute('aria-pressed', String(motion));
    toggle.disabled = reduced.matches;
  }
  document.querySelectorAll('.theme-option').forEach(b => b.addEventListener('click', () => {
    if (!themes.includes(b.dataset.palette)) return;
    root.dataset.theme = b.dataset.palette;
    try { localStorage.setItem('llm-notes-theme', root.dataset.theme); } catch {}
    updateControls(); repaint();
  }));
  if (toggle) toggle.addEventListener('click', () => {
    motion = !motion;
    try { localStorage.setItem('llm-notes-motion', motion ? 'on' : 'off'); } catch {}
    updateControls(); repaint();
  });
  reduced.addEventListener('change', () => { motion = !reduced.matches; updateControls(); repaint(); });
  updateControls();

  const progress = document.querySelector('.reading-progress');
  const updateProgress = () => {
    if (!progress) return;
    const total = document.documentElement.scrollHeight - innerHeight;
    progress.style.width = `${total > 0 ? Math.min(100, scrollY / total * 100) : 0}%`;
  };
  addEventListener('scroll', updateProgress, {passive: true});
  addEventListener('resize', updateProgress); updateProgress();

  // Hero: an attention matrix. Rows are queries, columns are keys; a scan line moves down the rows
  // and each row's weights are a softmax over seeded scores (fixed by the seed for a stable picture).
  const canvas = document.querySelector('.site-hero canvas');
  const ctx = canvas && canvas.getContext('2d');
  if (ctx) {
    let width = 0, height = 0, visible = true, frame = 0, birth = performance.now(), palette;
    const rng = seed => () => {
      seed = (seed + 0x6D2B79F5) | 0;
      let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = (t + Math.imul(t ^ t >>> 7, 61 | t)) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
    const rand = rng(4242);
    const N = 10;
    const scores = Array.from({length: N}, (_, i) => Array.from({length: N}, (_, j) => (rand() * 2.2 - 1.1) + 1.8 * Math.exp(-Math.pow(i - j, 2) / 3.5)));
    const weights = scores.map(row => { const m = Math.max(...row), e = row.map(v => Math.exp(v - m)), z = e.reduce((a, b) => a + b, 0); return e.map(v => v / z); });
    const causal = weights.map((row, i) => { const e = row.map((v, j) => j <= i ? v : 0), z = e.reduce((a, b) => a + b, 0); return e.map(v => v / z); });
    function colors() {
      const css = getComputedStyle(root);
      palette = Object.fromEntries(['ink', 'line', 'stem', 'flower', 'flower-line'].map(k => [k, css.getPropertyValue('--' + k).trim()]));
    }
    function size() {
      const r = canvas.getBoundingClientRect(); width = r.width; height = r.height;
      const dpr = Math.min(devicePixelRatio || 1, 2.5);
      canvas.width = Math.round(width * dpr); canvas.height = Math.round(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); colors(); repaint();
    }
    function grid(x0, y0, cell, mat, grow, scan, tint) {
      for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
        const t = (i * N + j) / (N * N);
        if (t > grow) continue;
        const w = mat[i][j]; if (w <= 0) continue;
        const hot = scan >= 0 && i === scan;
        ctx.globalAlpha = Math.min(.9, .06 + w * (hot ? 3.4 : 2.2));
        ctx.fillStyle = hot ? palette.flower : tint;
        ctx.fillRect(x0 + j * cell + 1, y0 + i * cell + 1, cell - 2, cell - 2);
      }
      ctx.globalAlpha = .5; ctx.strokeStyle = palette.line; ctx.lineWidth = .6;
      ctx.strokeRect(x0 + .5, y0 + .5, cell * N - 1, cell * N - 1); ctx.globalAlpha = 1;
    }
    function draw(now) {
      frame = 0; ctx.clearRect(0, 0, width, height);
      const animate = motion && !reduced.matches;
      const u = animate ? Math.max(0, Math.min(1, (now - birth) / 1200)) : 1;
      const grow = 1 - Math.pow(1 - u, 3);
      const scan = animate ? Math.floor(now / 380) % N : -1;
      const overview = document.body.dataset.overview === 'true';
      const cell = Math.max(8, Math.min(height * .72 / N, 26));
      const side = cell * N, y0 = (height - side) / 2;
      const x1 = width - side - Math.max(18, width * .04);
      const x0 = x1 - side - Math.max(24, width * (overview ? .05 : .03));
      if (x0 > width * (overview ? .4 : .3)) {
        grid(x0, y0, cell, weights, grow, scan, palette.stem);   // bidirectional (encoder) attention
        grid(x1, y0, cell, causal, grow, scan, palette.stem);    // causal (decoder) attention
        ctx.fillStyle = palette.ink; ctx.globalAlpha = .55; ctx.font = "10px 'DM Mono', monospace";
        ctx.fillText('softmax(QKᵀ/√d)', x0, y0 - 6); ctx.fillText('+ causal mask', x1, y0 - 6); ctx.globalAlpha = 1;
      }
      if (animate && visible && !document.hidden) frame = requestAnimationFrame(draw);
    }
    repaint = () => { if (frame) cancelAnimationFrame(frame); frame = 0; colors(); draw(performance.now()); };
    new ResizeObserver(size).observe(canvas);
    new IntersectionObserver(entries => { visible = entries[0].isIntersecting; if (visible) repaint(); else if (frame) { cancelAnimationFrame(frame); frame = 0; } }, {threshold: 0}).observe(canvas);
    document.addEventListener('visibilitychange', () => { if (document.hidden) { cancelAnimationFrame(frame); frame = 0; } else if (visible) repaint(); });
    size();
  }

  // Load the Ask AI helper and the collapsible sidebar relative to this script.
  const current = document.currentScript;
  if (!current) return;
  const assetURL = name => new URL(name, current.src).href;
  const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = assetURL('ask-ai.css');
  const decoration = document.createElement('script'); decoration.src = assetURL('ask-ai-waveform.js');
  decoration.onload = () => { const s = document.createElement('script'); s.src = assetURL('ask-ai.js'); document.head.append(s); };
  document.head.append(css, decoration);
  const sidebar = document.createElement('script'); sidebar.src = assetURL('sidebar.js'); document.head.append(sidebar);
})();

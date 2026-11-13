(function () {
  'use strict';
  var bar = document.getElementById('tf-bar');
  if (!bar) return;
  var topicSel = document.getElementById('tf-topic');
  var yearSel = document.getElementById('tf-year');
  var dedupBox = document.getElementById('tf-dedup');
  var resetBtn = document.getElementById('tf-reset');
  var countEl = document.getElementById('tf-count');
  var rows = Array.prototype.slice.call(document.querySelectorAll('article tbody tr[data-topic]'));
  var sections = Array.prototype.slice.call(document.querySelectorAll('article h2'));

  function links(row) { return Array.prototype.slice.call(row.querySelectorAll('a[data-qid]')); }

  function render() {
    var topic = topicSel.value, year = yearSel.value, dedup = dedupBox.checked;
    var occurrences = 0, shownRows = 0;
    rows.forEach(function (row) {
      var empty = row.getAttribute('data-empty') === '1';
      var inTopic = !topic || row.getAttribute('data-topic') === topic;
      var passing = links(row).filter(function (a) { return !year || a.getAttribute('data-year') === year; });
      var lastByGroup = {};
      passing.forEach(function (a) { var g = a.getAttribute('data-group'); if (g) lastByGroup[g] = a; });
      var visibleCount = 0;
      links(row).forEach(function (a) {
        var g = a.getAttribute('data-group');
        var ok = passing.indexOf(a) !== -1 && (!dedup || !g || lastByGroup[g] === a);
        a.hidden = !ok;
        // hide the separator that follows a hidden link
        var sib = a.nextSibling;
        if (sib && sib.nodeType === 3) {
          if (!a.hasAttribute('data-sep')) a.setAttribute('data-sep', sib.textContent);
          sib.textContent = ok ? a.getAttribute('data-sep') : '';
        }
        if (ok) visibleCount += 1;
      });
      var show = inTopic && (empty ? !year : visibleCount > 0);
      row.hidden = !show;
      if (show) { shownRows += 1; occurrences += visibleCount; }
    });
    sections.forEach(function (h) {
      var table = h.nextElementSibling;
      while (table && table.tagName !== 'TABLE' && table.tagName !== 'H2') table = table.nextElementSibling;
      if (table && table.tagName === 'TABLE') {
        var any = Array.prototype.some.call(table.querySelectorAll('tbody tr'), function (r) { return !r.hidden; });
        h.hidden = !any;
        table.hidden = !any;
      }
    });
    var chosen = topicSel.selectedOptions[0];
    if (shownRows === 0) countEl.textContent = 'No topics match these filters.';
    else countEl.textContent = 'Showing ' + occurrences + ' occurrences in ' + shownRows + ' topics' +
      (dedup ? ' (duplicates merged within each topic)' : '') +
      (chosen && /no direct question/.test(chosen.textContent) ? '. This topic has no direct question; use the study notes.' : '');
    try {
      var params = new URLSearchParams();
      if (topic) params.set('topic', topic);
      if (year) params.set('year', year);
      if (dedup) params.set('dedup', '1');
      var qs = params.toString();
      history.replaceState(history.state, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
    } catch (e) { /* optional */ }
  }

  function readState() {
    try {
      var p = new URLSearchParams(location.search);
      topicSel.value = p.get('topic') || ''; if (topicSel.value !== (p.get('topic') || '')) topicSel.value = '';
      yearSel.value = p.get('year') || ''; if (yearSel.value !== (p.get('year') || '')) yearSel.value = '';
      dedupBox.checked = p.get('dedup') === '1';
    } catch (e) { /* defaults */ }
  }

  readState();
  render();
  topicSel.addEventListener('change', render);
  yearSel.addEventListener('change', render);
  dedupBox.addEventListener('change', render);
  resetBtn.addEventListener('click', function () { topicSel.value = ''; yearSel.value = ''; dedupBox.checked = false; render(); });
})();

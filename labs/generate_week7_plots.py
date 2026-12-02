from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

sns.set_theme(style='whitegrid', context='talk', palette='deep')
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.bbox'] = 'tight'
out = Path(__file__).parent / 'week 7' / 'assets'
out.mkdir(parents=True, exist_ok=True)
fig, axes = plt.subplots(3, 1, figsize=(6, 14), constrained_layout=True)
n, prefix = 6, 3
patterns = [np.ones((n,n)), np.tril(np.ones((n,n))), np.array([[int(j < prefix if i < prefix else j <= i) for j in range(n)] for i in range(n)])]
for ax, mask, title in zip(axes, patterns, ['Bidirectional encoder', 'Causal decoder', 'Prefix LM']):
    sns.heatmap(mask, ax=ax, cmap=sns.color_palette(['#f2e6d8', '#235789']), cbar=False, square=True, linewidths=.5, linecolor='white', vmin=0, vmax=1)
    ax.set(title=title, xlabel='Key position (index)', ylabel='Query position (index)')
    ax.set_xticklabels(range(n)); ax.set_yticklabels(range(n), rotation=0)
fig.savefig(out / 'attention-masks.png', metadata={'Software': 'Matplotlib'})
plt.close(fig)
print('Generated week 7/assets/attention-masks.png')

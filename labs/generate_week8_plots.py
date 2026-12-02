"""Rebuild Week 8 analytical illustrations, not empirical training results."""
from pathlib import Path
import importlib.util
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("lab", ROOT / "week 8/codeblocks/01_scaling_and_data.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)
OUT = ROOT / "week 8/assets"
OUT.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid", context="talk", palette="deep")
plt.rcParams.update({"figure.dpi": 150, "savefig.bbox": "tight"})
n = np.logspace(7, 11, 200)
fig, ax = plt.subplots(figsize=(10, 6))
for d in (1e8, 1e9, 1e10):
    ax.plot(n, lab.loss(n, d), label=f"D = {d:.0e} tokens")
ax.set(xscale="log", xlabel="Non-embedding parameters N (count)", ylabel="Predicted loss (nats/token)", title="Kaplan fitted surface: analytical slices")
ax.legend()
fig.savefig(OUT / "01_scaling_surface.png", metadata={"Software": "LLM Week 8"})
plt.close(fig)
fig, ax = plt.subplots(figsize=(10, 6))
stages = ["Raw documents", "Language", "Quality", "PII policy", "Deduplication"]
ax.bar(stages, [100, 80, 56, 50, 35])
ax.set(ylabel="Retained documents (count)", xlabel="Pipeline stage (ordered)", title="Illustrative attrition; synthetic counts, no corpus benchmark")
ax.tick_params(axis="x", rotation=15)
fig.savefig(OUT / "02_data_pipeline.png", metadata={"Software": "LLM Week 8"})
plt.close(fig)
print("Generated 2 Week 8 analytical/illustrative figures.")

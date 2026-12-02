from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns


OUT = Path(__file__).parent / "week 5" / "assets"
OUT.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid", context="talk", palette="deep")
plt.rcParams["figure.dpi"] = 150
plt.rcParams["savefig.bbox"] = "tight"


def save(fig, name):
    fig.savefig(OUT / name, dpi=180, metadata={"Software": "Matplotlib"})
    plt.close(fig)


def main():
    fig, ax = plt.subplots(figsize=(10, 5.8))
    methods = ["Character", "Subword", "Whole word"]
    vocab = [120, 32000, 500000]
    seq = [100, 42, 24]
    ax.scatter(vocab, seq, s=[220, 300, 400], c=["#4C72B0", "#55A868", "#C44E52"])
    for x, y, name in zip(vocab, seq, methods):
        ax.annotate(name, (x, y), xytext=(8, 8), textcoords="offset points", fontsize=12)
    ax.set_xscale("log")
    ax.set_xlabel("Illustrative vocabulary size |V| (types)")
    ax.set_ylabel("Illustrative tokens per fixed text (tokens)")
    ax.set_title("Vocabulary size and sequence length trade off")
    ax.text(0.02, 0.02, "Schematic values; relative direction only, not a measured corpus result.", transform=ax.transAxes, fontsize=9)
    save(fig, "01_vocab_sequence_tradeoff.png")

    fig, ax = plt.subplots(figsize=(9, 5.5))
    labels = ["BPE", "WordPiece", "Unigram LM"]
    x = [1, 2, 3]
    ax.scatter(x, [1.2, 1.2, 1.2], s=300, c=["#4C72B0", "#DD8452", "#55A868"])
    details = ["merge the\nmost frequent pair", "merge by pair\nassociation score", "prune pieces by\nlikelihood contribution"]
    for xi, label, detail in zip(x, labels, details):
        ax.text(xi, 1.38, label, ha="center", va="bottom", fontsize=12, weight="bold")
        ax.text(xi, 0.95, detail, ha="center", va="top", fontsize=10)
    ax.set_xlim(0.45, 3.55)
    ax.set_ylim(0.45, 1.7)
    ax.set_yticks([])
    ax.set_xticks(x, ["frequency", "association score", "likelihood"])
    ax.set_xlabel("Training selection criterion")
    ax.set_title("Three subword vocabulary learning strategies")
    save(fig, "02_tokenizer_objectives.png")


if __name__ == "__main__":
    main()

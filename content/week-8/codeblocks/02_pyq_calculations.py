"""Check Week 8 PYQ arithmetic against the formula stated in each paper."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "sources/exam-papers"


def main():
    # q280 explicitly states ADDITIVE L=A+B, A=2B, not the joint Kaplan fit.
    ratio = (2 * 2**(-0.076) + 2**(-0.095)) / 3
    retained = 100 * (1-.50) * (1-.24) * (1-.12)
    seen_billions = 1_000_000 * 2048 * 512 / 1e9
    exposure = 2**13 * 2**15
    print(f"2025T2 Q2 Q280 additive loss ratio = {ratio:.9f}; rounded = {ratio:.3f}")
    print(f"2025T3 Q2 Q116 retained percent = {retained:.2f}%")
    print(f"2026T1 ET AN Q9 processed tokens = {seen_billions:.3f} billion")
    print(f"2024T1 Q2 Q141-142 processed tokens = {exposure}; A epochs = {exposure/1e6:.6f}; B epochs = {exposure/1e9:.9f}")
    assert 0.94 < ratio < 0.95 and abs(retained-33.44) < 1e-12


if __name__ == "__main__":
    main()

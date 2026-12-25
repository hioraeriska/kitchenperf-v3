import os
from pathlib import Path

LINES = [
    "Creamy, smoky-leather Santal 33-inspired parfum, 100.00 g at 15%: 15.00 g concentrate + 85.00 g alcohol.",
    "TOP: cardamom oil 10% 0.60 g.",
    "HEART: alpha-ionone 0.90 g; orris butter 10% 1.20 g; violet accord 0.60 g; cypriol 10% 0.80 g; Suederal leather 0.70 g.",
    "BASE: sandalwood oil 2.90 g; Polysantol 1.40 g; Virginia cedarwood 1.60 g; Iso E Super 1.70 g; ambroxan 10% 1.00 g; Cashmeran 0.40 g; musk (ethylene brassylate) 1.20 g.",
    "METHOD: Weigh base, heart, top (0.01 g scale, amber glass). Warm closed bottle 35-40 C, 10 min; swirl clear. Rest concentrate 7 days dark, add alcohol in 3 portions, macerate 3-4 weeks at 18-22 C, shaking daily week 1, then weekly; blotter weeks 2/4. Cloudy? Chill 24 h, filter, rest 48 h.",
    "FIX: Too smoky/leathery: halve cypriol + Suederal, replace with sandalwood. Too powdery: cut alpha-ionone 0.30 g, add musk.",
    "SAFETY: Check supplier IFRA limits at 15%. Patch-test inside elbow 24-48 h; stop if red/itchy. Avoid eyes/broken skin; keep from flames/children.",
]


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

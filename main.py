"""Kitchen Perfumery: inspired-by Libre recipe entry."""

import os
from pathlib import Path

LINES = [
    "Libre-inspired kitchen perfume, one 30 ml bottle (original interpretation, not the proprietary formula).",
    "Top: lavender oil 1.2 g, mandarin oil 0.8 g, blackcurrant bud absolute 0.3 g, petitgrain oil 0.5 g.",
    "Heart: lavender absolute 0.6 g, orange blossom absolute 0.5 g, jasmine absolute 0.4 g.",
    "Base: white musk accord 0.9 g, vanilla absolute 0.6 g, cedarwood oil 0.5 g, ambroxan (ambergris note) 0.4 g.",
    "Carrier: perfumer's alcohol 23.3 g. Total 30.0 g.",
    "Method: weigh base into a clean glass bottle, add heart, then top; swirl gently, add alcohol last.",
    "Macerate sealed in a dark cupboard 14 days, shaking once daily; rest 48 hours, then decant into a spray bottle.",
    "Safety: patch-test a drop on the inner elbow and wait 24 hours; do not use if irritation appears, keep away from eyes and flames.",
]


def build_entry() -> str:
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry() + "\n", encoding="utf-8")
    print(build_entry())


if __name__ == "__main__":
    main()

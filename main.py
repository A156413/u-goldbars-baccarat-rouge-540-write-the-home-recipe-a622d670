#!/usr/bin/env python3
"""Write an original Baccarat Rouge 540-inspired home recipe.

The text is built from the fragrance's public note list only; it is not
the commercial formula. The program validates the competition gate
(UTF-8 text, 1-1000 characters) before and after writing.
"""

import os
import stat
from pathlib import Path

TITLE = "Rouge at Home: Saffron, Amberwood and Fir"

# The recipe is assembled from short sections so each proportion and step
# stays easy to audit against the 1,000-character limit.
SECTIONS = [
    "Rouge at Home: an inspired-by blend (not the commercial formula), "
    "10 ml at 20%.",
    "Buy: Ambroxan 10%, ethyl maltol 10% (sugar-cane sweetness, in alcohol); jasmine, "
    "saffron accord, oakmoss, each 10% in DPG; Iso E Super (amberwood), "
    "Hedione, fir balsam, Atlas cedarwood, perfumer's alcohol, amber sprayer.",
    "Concentrate 2.00 ml, pipetted in order: Ambroxan 10% 0.90 ml; "
    "Iso E Super 0.45; Hedione 0.25; jasmine 10% 0.12; saffron 10% 0.08; "
    "cedarwood 0.07; fir balsam 0.06; ethyl maltol 10% 0.04; oakmoss 10% 0.03. "
    "Ambroxan-amberwood gives the mineral ambergris glow; fir/cedar dry the sweetness.",
    "Swirl, rest 24h, add 8.00 ml perfumer's alcohol (2+8=10 ml). Macerate "
    "14 days dark, shaking daily in week one. Strip-test days 7/14: settled "
    "when alcohol bite fades and saffron melts into smooth woody amber. "
    "Rest 48h more.",
    "Wear 1-2 sprays on pulse points; it projects. Store upright, cool, dark. "
    "Patch-test; keep from eyes/flames; check supplier SDS/IFRA limits "
    "(oakmoss, jasmine) before skin use.",
]

ENTRY_TEXT = "\n\n".join(SECTIONS) + "\n"
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Assert every gate rule the scorer applies to entry.txt."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1-{MAX_CHARS}"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    # Recipe sanity: the concentrate proportions must sum to 2.00 ml.
    parts_ml = [0.90, 0.45, 0.25, 0.12, 0.08, 0.07, 0.06, 0.04, 0.03]
    assert abs(sum(parts_ml) - 2.00) < 1e-9
    for note in ("saffron", "jasmine", "Ambroxan", "fir balsam", "cedarwood"):
        assert note.lower() in text.lower(), f"missing public note: {note}"


def main() -> None:
    validate(ENTRY_TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(out_path, 0o644)

    # Read back and re-verify exactly what the judge will see.
    written = out_path.read_text(encoding="utf-8")
    validate(written)
    assert written == ENTRY_TEXT
    assert stat.S_IMODE(out_path.stat().st_mode) == 0o644
    print(f"wrote {out_path}: {len(written)} chars, mode 0644")


if __name__ == "__main__":
    main()

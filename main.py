"""Scene-locked Milo animation formula, under 1,000 characters.

Craft: consistency comes from repetition, so the formula is built
as paste-verbatim blocks — a character lock with fixed design
tokens (torn left ear, teal scarf), a negative list, frozen seed
and sampler numbers, then six one-line scene beats that move Milo
from rainy street to lantern glow. Sound is locked last, with the
bell motif withheld until the warm scenes so it reads as arrival.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "CHARACTER LOCK (paste verbatim every shot): Milo, small orange tabby kitten, "
    "cream muzzle/chest/paws, torn left ear tip, amber eyes, teal knitted scarf, "
    "3 forehead stripes, pink nose, no collar. NEGATIVE: no extra limbs, text, "
    "watermark, dog, color shift, scarf removal. SETTINGS: seed 48151623, 28 steps, "
    "CFG 6.5, 768x1344, 24fps, motion bucket 127, img2vid 0.62. WORKFLOW: "
    "1) keyframe/scene 2) img2vid 4s clips 3) upscale 2x 4) sound last. SCENES: "
    "1 Rainy street, Milo shakes one paw, puddle reflects neon. "
    "2 Drags soggy paper boat past shuttered shops. "
    "3 Thunder; hides under crate, scarf dripping. "
    "4 Window opens, warm light spills, boat floats toward it. "
    "5 Lantern glow: old woman sets down milk, Milo sits, ear twitching. "
    "6 Close-up: sleeps by lantern, boat drying beside him. "
    "SOUND LOCK: rain -18dB, thunder 0:09/0:17, 3-note bell (E5-G5-B5) "
    "scenes 5-6 only, no dialogue. CHECKS: frame 1 vs lock sheet; "
    "reject if scarf hue shifts >5% or ear tear flips."
)
CAP = 1000


def main() -> int:
    required = ("CHARACTER LOCK", "NEGATIVE", "SETTINGS", "SOUND LOCK", "CHECKS")
    if "\n" in ENTRY or len(ENTRY) > CAP or not all(t in ENTRY for t in required):
        print(f"gate violated: {len(ENTRY)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

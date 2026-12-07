#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the chosen formula (LOCK-3) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python 3 standard library only, no
dependencies. Deterministic: the same text on every run.
"""

import os
import sys

ENTRY = "LOCK-3 FORMULA — AI ANIMATION VIDEO\n1. CHARACTER SHEET (paste verbatim every prompt): 'Milo, small orange tabby cat, big green eyes, blue knitted scarf, round face, short legs.' Ref: milo_ref.png (front/side/3/4). Seed 4242 fixed; drift → redo keyframe, never seed.\n2. TEMPLATE: [CHAR] [ACTION] [SETTING] [LIGHT] [CAMERA], same order every scene.\n3. TOOLCHAIN: Midjourney keyframes → Kling 2.1 image-to-video 5s → ElevenLabs voice → CapCut edit.\n4. SOUND LOCK: Milo = ElevenLabs clone 'Milo-warm' (stab. 45, sim. 80). Rain loop -18dB; one piano track 72bpm, same file all scenes.\n5. QUALITY LOCK: 9:16 1080x1920, 24fps, Pixar-style 3D, soft warm light, static/slow push-in camera, low motion.\n6. MILO SCENES: S1 Milo walks alone in gentle rain, lantern unlit (wide). S2 lantern glows warm gold, rain turns to sparkles (close-up). S3 Milo shares light with friends under one umbrella (group).\n7. CARRY-OVER: last frame of N = first frame of N+1; re-paste sheet+seed+ref every prompt; QC vs ref."


def validate_entry(text: str) -> str:
    """Reject control characters and enforce the 1-1000 char limit."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if any(ord(ch) < 0x20 and ch not in "\n\t" for ch in text):
        raise ValueError("entry contains a forbidden control character")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_entry(ENTRY))
    print(f"wrote {path}: {len(ENTRY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())

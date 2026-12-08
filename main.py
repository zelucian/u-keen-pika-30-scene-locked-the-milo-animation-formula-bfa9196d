#!/usr/bin/env python3
"""Milo Animation Formula — writes the scene-locked formula to entry.txt.

Stdlib only, no network. Entry: one UTF-8 text, 1-1000 characters.
Writes to /output/entry.txt, or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set.
"""

import os

ENTRY = """MILO FORMULA — "Milo the Orange Cat and the Rain Lantern"
LOCK (paste verbatim in every prompt): Milo, small orange tabby, fur #E8821E, cream belly #F7E3C0, green eyes #3E7A3A, round head, short ears, red collar + brass bell, paper lantern #FFB347 glow. 16:9, 24fps, seed 42.
TOOLS: Kling 2.1 image-to-video, 5s/clip, steps 30, CFG 7, motion 5; ref frame locked; Topaz 2x upscale; DaVinci grade.
TEMPLATE: "[LOCK] + [action], [camera], [light], [sound]."
LOOK: cool blue rain vs warm amber lantern light, every scene.
FLOW: lock ref frame > gen clips > upscale > grade > mix > QC.
VOICE: no dialogue; warm narrator, 1 line/scene.
SCENES:
1 Rainy street, wide: Milo under awning; rain -14dB, soft piano.
2 Lantern found in a puddle, close-up: glow warms fur; hum 220Hz -20dB.
3 Carrying lantern home, tracking: reflections on wet cobbles.
4 Lantern lights the dark lane, crane up: music swells, rain steady.
QC: reject clips where fur, eyes or collar drift; re-render with same seed + ref frame."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

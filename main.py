#!/usr/bin/env python3
"""Write the Milo animation-formula entry text."""

import os
from pathlib import Path

LINES = (
    "Milo and the Rain Lantern - FORMULA: [Char]+[Style]+[Action]+[Camera]+[Light]+[Audio]; never rewrite locks.",
    "CharLock: sheet=front/side/3-4/expressions; seed=4217 fixed; ref image every gen; 'small orange tabby Milo, big green eyes, blue knitted scarf, same face/fur/scarf'.",
    "StyleLock: 'Pixar-style 3D, soft warm light, 9:16, 24fps, 1080x1920, smooth motion, no morph/text'.",
    "Tools/workflow: sheet in Midjourney/Flux -> image-to-video Runway/Kling (ref+seed, motion 4/10, cfg 7, 5s/scene, upscale) -> edit CapCut/Premiere -> mix.",
    "Sound: one warm meow (same clip, pitch 0), soft rain bed -18dB, gentle piano -12dB, sparkle chime S2 only.",
    "S1: Milo walks in gentle rain, lantern unlit, slow dolly-in, grey-blue light.",
    "S2: lantern lights warm gold, rain turns to sparkles, close-up, glow reflects in eyes.",
    "S3: shares light with friends under one big umbrella, wide pull-back, all dry, smiling.",
    "Consistency: reuse sheet/seed/ref/locks/audio; check scarf/eyes/fur each cut; reject/regenerate any drift.",
)


def entry_bytes() -> bytes:
    return ("\n".join(LINES) + "\n").encode("utf-8")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    out = os.environ.get("MAKEFUN_OUTPUT")
    if out:
        path = Path(out)
        return path if path.name == "entry.txt" else path / "entry.txt"
    if Path("/output").exists():
        return Path("/output") / "entry.txt"
    return Path("./output") / "entry.txt"


def main() -> int:
    data = entry_bytes()
    if not 1 <= len(data) <= 1000:
        raise ValueError(f"entry length {len(data)} outside 1-1000")
    if not data.endswith(b"\n") or data.endswith(b"\n\n"):
        raise ValueError("entry must end with exactly one trailing newline")
    if any(not line.strip() for line in LINES):
        raise ValueError("entry lines must not be blank")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    os.chmod(path, 0o644)
    if path.stat().st_mode & 0o777 != 0o644:
        raise ValueError("output mode is not 0644")
    read_back = path.read_bytes()
    if read_back != data or len(read_back) != len(data):
        raise ValueError("read-back verification failed")
    print(f"wrote {path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

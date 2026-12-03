"""Build the README GIF from the stage screenshots."""

import sys
from pathlib import Path

from PIL import Image


frame_dir, destination = map(Path, sys.argv[1:])
stages = [0, 2, 3, 4, 5, 6, 8]
durations = [1000 * (end - start) for start, end in zip(stages, stages[1:])]
durations.append(2400)

frames = []
for second in stages:
    with Image.open(frame_dir / f"animation-{second}.png") as screenshot:
        frames.append(screenshot.convert("RGB"))

palette = frames[-1].quantize(colors=255)
frames = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
frames[0].save(
    destination, save_all=True, append_images=frames[1:],
    duration=durations, loop=0, optimize=True,
)

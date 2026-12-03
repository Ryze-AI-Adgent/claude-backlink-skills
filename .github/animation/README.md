# Build the README animation

The HTML page in assets/features/skill-and-ryze.html shows one stage at a time. Set the URL fragment to #t=0, #t=2, #t=3, #t=4, #t=5, #t=6, or #t=8 to inspect a stage.

From the repo root, use Playwright with Chromium to save frames, then use Pillow to build the GIF. Set FRAME_DIR to a working folder on your machine.

```bash
node .github/animation/frames.js assets/features/skill-and-ryze.html "$FRAME_DIR"
python .github/animation/assemble.py "$FRAME_DIR" assets/features/skill-and-ryze.gif
```

You can also capture the same stages with headless Chrome at 1280 × 640. Use animation-<second>.png for the file names.

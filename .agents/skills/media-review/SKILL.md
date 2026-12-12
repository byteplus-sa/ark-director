---
name: media-review
description: >-
  Open image variants or videos in macOS apps when explicitly requested or
  when Studio or the pre-Studio canvas is unavailable. Fallback only. Does
  not satisfy production review or approval.
---

# Media Review

> **Fallback only.** Project workflows review shot takes in HyperFrames Studio
> and everything else from its manifests at every stage (pre-Studio canvas projects with `showcase.json` keep the `showcase-html` canvas);
> see the [production policy](../../contracts/production-policy.md). Use this
> skill only when the Studio preview or pre-Studio canvas is unavailable or the user
> explicitly requests the OS default player. Record the unavailable-surface
> evidence and restore it before the stage exits; this fallback never satisfies
> the stage checkpoint.

Open local image variants individually or as a labeled comparison sheet.
Open videos directly for playback. Do not extract keyframes as a substitute.
Use only selected local assets and quote absolute paths.

## Opening files

Use the macOS `open` command to launch the default apps:

```bash
open path/to/file.mp4
```

Open multiple assets at once (each opens in its own window):

```bash
open variant_a.mp4 variant_b.mp4 variant_c.mp4
```

To force a specific app (optional):

```bash
open -a "QuickTime Player" file.mp4
open -a Preview file.png
```

## Contact sheets for images

To compare many image variations at once, build a montage/contact sheet with
Python (PIL). This puts all variants in a single image with labels.

### Contact sheet helper

Use this optional helper in Python with Pillow installed. Otherwise open
the originals directly. Supply one label per file and a fresh output path.

```python
from contextlib import ExitStack
from PIL import Image, ImageDraw

def contact_sheet(images, labels, out=None, cols=3, cell_pad=10, header_h=60, bg=(255,255,255)):
    if not images or cols <= 0 or len(images) != len(labels):
        raise ValueError("Supply images, one label per image and positive columns")
    measure = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    boxes = [measure.multiline_textbbox((0, 0), text) for text in labels]
    width = max(max(im.width for im in images), max(r - l for l, _, r, _ in boxes))
    height = max(im.height for im in images)
    header_h = max(header_h, max(b - t for _, t, _, b in boxes))
    rows = (len(images) + cols - 1) // cols
    sheet = Image.new('RGB', (cols*(width+cell_pad)+cell_pad,
                              rows*(height+header_h+cell_pad)+cell_pad), bg)
    draw = ImageDraw.Draw(sheet)
    for i, (im, text, box) in enumerate(zip(images, labels, boxes)):
        row, col = divmod(i, cols)
        x = cell_pad + col*(width+cell_pad)
        y = cell_pad + row*(height+header_h+cell_pad)
        sheet.paste(im, (x, y+header_h))
        draw.multiline_text((x-box[0], y-box[1]), text, fill='black')
    return sheet

def sheet_from_paths(paths, labels, out):
    with ExitStack() as stack:
        images = [stack.enter_context(Image.open(path)) for path in paths]
        sheet = contact_sheet(images, labels)
        with open(out, 'xb') as handle:
            sheet.save(handle, format="PNG")
```

Run `sheet_from_paths(["a.png", "b.png"], ["A", "B"], "_review_sheet.png")`
with the helper above, then `open "_review_sheet.png"`.

## Return to the caller

Report which files opened and any unavailable review surface. Ask for a
choice only when the user wants to decide or the project uses
`ask_for_approval`. The orchestrator records a mode-authorized decision after
the required inspection, syncs Studio and runs the stage checks. Pre-Studio
canvas projects regenerate the canvas and check freshness.

- Contact sheets preserve the original images unchanged — they only composite
  copies into a labeled grid for viewing.
- Clean up any throwaway `_review_*.png` sheets after the user has decided
  (CLAYGO), unless the user wants to keep them.
- For video before/after comparison clips, compose with `ffmpeg-side-by-side-comparison`.

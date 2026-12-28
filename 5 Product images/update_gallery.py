"""Makes small copies of the concept images that the main README shows.

The README shows only a few images, so that it stays short. To swap one, change its file name below, then run
    python update_gallery.py        (needs pillow)
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Docs", "Art")
SHOWN = {                                  # small copy: (image, centre of a square crop from 0 to 1, or None to keep the whole image)
    "concept-empty.webp": ("06-empty-stand-front-right.png", .49),
    "concept-upright.webp": ("15-ipad-upright-wide.png", .47),
    "concept-sideways.webp": ("10-ipad-sideways.png", .49),
    "concept-exploded.webp": ("22-exploded-view.png", None),
    "concept-base.webp": ("20-inside-base-with-board.png", None),
}

if __name__ == "__main__":
    for small, (name, at) in SHOWN.items():
        img = Image.open(os.path.join(HERE, "ChatGPT images", name)).convert("RGB")
        if at is not None:
            x = min(max(round(img.width * at - img.height / 2), 0), img.width - img.height)
            img = img.crop((x, 0, x + img.height, img.height))
        img.thumbnail((960, 960) if at is None else (640, 640), Image.LANCZOS)
        img.save(os.path.join(OUT, small), quality=80, method=6)
        print(small, img.size)

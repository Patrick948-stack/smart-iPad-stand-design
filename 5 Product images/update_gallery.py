"""Makes small copies of the concept images that the main README shows.

The README shows only a few images, so that it stays short. To swap one, change its file name below, then run
    python update_gallery.py        (needs pillow)
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Docs", "Art")
SHOWN = {
    "concept-ipad.webp": "10-ipad-sideways.png",
    "concept-iphone.webp": "23-iphone-sideways.png",
    "concept-exploded.webp": "22-exploded-view.png",
    "concept-base.webp": "20-inside-base-with-board.png",
    "concept-load-cell.webp": "21-load-cell-close-up.png",
}

if __name__ == "__main__":
    for small, name in SHOWN.items():
        img = Image.open(os.path.join(HERE, "ChatGPT images", name)).convert("RGB")
        img.thumbnail((960, 960), Image.LANCZOS)
        img.save(os.path.join(OUT, small), quality=80, method=6)
        print(small, img.size)

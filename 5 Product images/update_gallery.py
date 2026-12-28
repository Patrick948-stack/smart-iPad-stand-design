"""Makes small copies of the concept images that the main README shows.

The README shows only a few images, so that it stays short. To swap one, change its file name below, then run
    python update_gallery.py        (needs pillow)
The banner uses 01-main-front-right.png. After changing that one, run make_art.py in Docs/Art.
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Docs", "Art")
SHOWN = {
    "concept-sideways.jpg": "10-ipad-sideways.png",
    "concept-jaw.jpg": "25-jaw-close-up.png",
    "concept-exploded.jpg": "22-exploded-view.png",
}

if __name__ == "__main__":
    for small, name in SHOWN.items():
        img = Image.open(os.path.join(HERE, "ChatGPT images", name)).convert("RGB")
        img.thumbnail((1200, 1200), Image.LANCZOS)
        img.save(os.path.join(OUT, small), quality=88)
        print(small, img.size)

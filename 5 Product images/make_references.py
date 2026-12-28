"""Draws the clean outline pictures in References/ that go to ChatGPT with the prompt.
Each picture shows one view, with no dimensions. They come from the same code as the drawings.
Run:  python make_references.py     (needs numpy, ezdxf, shapely, matplotlib)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "3 Drawings"))
import make_drawings as D
import params as P
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, ColorPolicy, BackgroundPolicy, LineweightPolicy

OUT = os.path.join(HERE, "References")
CFG = Configuration(color_policy=ColorPolicy.COLOR, background_policy=BackgroundPolicy.WHITE,
                    lineweight_policy=LineweightPolicy.ABSOLUTE, lineweight_scaling=2.0, min_lineweight=.7)
SHAPE = {"OUTLINE", "THIN", "DEVICE", "ACCENT"}


def save(sheet, name, x0, y0, x1, y1, layers=SHAPE):
    """Save one window of a sheet. Corners are in model mm."""
    w, h = x1 - x0, y1 - y0
    k = 11 / max(w, h)
    fig = plt.figure(figsize=(w * k, h * k)); ax = fig.add_axes([0, 0, 1, 1])
    Frontend(RenderContext(sheet.doc), MatplotlibBackend(ax, adjust_figure=False), config=CFG).draw_layout(
        sheet.m, filter_func=lambda e: e.dxf.layer in layers)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=130); plt.close(fig)


def around(view, x0, y0, x1, y1):
    return (*view.p(x0, y0), *view.p(x1, y1))


def side(name, tilt, dev=D.IPAD, device=True, q=None):
    s = D.Sheet(1, 1, "", 2.5); s.m.delete_all_entities()
    v = s.view(150, 60)
    D.side_view(v, tilt, dev, q=q, detail=False, device=device, dial=False)
    v.line((-215, 0), (225, 0))
    save(s, name, *around(v, -215, -25, 225, 415))


def cradle(name, jaw_height, top):
    s = D.Sheet(7, 1, "", 1.5); s.m.delete_all_entities()
    v = s.view(150, 100); D.cradle_front(v, jaw_height)
    save(s, name, *around(v, -75, -112, 75, top))


def lift_off(sheet, x0, y0, x1, y1):
    """Remove shapes and labels that lie wholly inside a window."""
    for e in list(sheet.m):
        if e.dxftype() == "LWPOLYLINE":
            p = [q[:2] for q in e.get_points()]
        elif e.dxftype() == "TEXT":
            q = e.get_placement()[1]; p = [(q.x, q.y)]
        else:
            continue
        if all(x0 < x < x1 and y0 < y < y1 for x, y in p):
            sheet.m.delete_entity(e)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    side("A Side view, screen at 70 degrees", 70)
    s, _ = D.sheet1()
    save(s, "B Front view, screen at 70 degrees", *around(s.view(212, 50), -135, -12, 135, 350))
    cradle("C Empty cradle from the front", P.JAW[0], 60)
    s, _ = D.sheet3()
    v = s.view(92, 208)
    lift_off(s, *around(v, -91, -24, 15, 24))          # the shoulder drive sits above the cover, so it goes with it
    save(s, "D Inside the base from above", *around(v, -106, -96, 106, 101.5), SHAPE | {"TEXT"})
    s, _ = D.sheet6()
    save(s, "E Joint cut open", *around(s.view(140, 165), -34, -45, 34, 30), SHAPE | {"HATCH"})
    for letter, t in zip("FGHI", (20, 45, 90, 100)):
        side(f"{letter} Side view, screen at {t} degrees", t)
    side("J Side view, empty stand", 75, device=False, q=D.WAIT)
    side("K Side view, iPhone at 70 degrees", 70, P.DEVICES["iPhone 18 Pro Max portrait"])
    side("L Side view, small iPhone sideways at 70 degrees", 70, P.DEVICES["iPhone 13 mini landscape"])
    cradle("M Empty cradle from the front, jaw fully open", P.JAW[1], 212)

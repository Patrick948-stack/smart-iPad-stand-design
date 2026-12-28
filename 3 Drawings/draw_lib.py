"""Small drawing kit: A3 sheets in DXF at full size (1 unit = 1 mm), plotted to one PDF."""
import math
import ezdxf
from ezdxf.enums import TextEntityAlignment as TA
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity

LAYERS = {"OUTLINE": (7, 50, "Continuous"), "THIN": (7, 18, "Continuous"), "HIDDEN": (8, 25, "DASHED"),
          "CENTER": (1, 18, "CENTER"), "DIM": (5, 18, "Continuous"), "TEXT": (7, 18, "Continuous"),
          "HATCH": (8, 13, "Continuous"), "DEVICE": (150, 35, "Continuous"), "PHANTOM": (30, 25, "PHANTOM"),
          "FRAME": (7, 70, "Continuous"), "ACCENT": (30, 40, "Continuous")}


def circle(x, y, r):
    return Point(x, y).buffer(r, 48)


def hull(*s):
    return unary_union(s).convex_hull


def rbox(x0, y0, x1, y1, r):
    return box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, 24) if r else box(x0, y0, x1, y1)


def place(shape, at, deg):
    """Local link coordinates -> drawing: turn by deg about the origin, then move."""
    return affinity.translate(affinity.rotate(shape, deg, origin=(0, 0)), *at)


class Sheet:
    def __init__(self, no, total, title, scale, note=""):
        self.k = k = scale                     # model mm per paper mm
        self.no, self.title = no, title
        self.doc = ezdxf.new("R2010", setup=True)
        self.doc.units = 4
        self.doc.header["$LTSCALE"] = 0.35 * k
        self.m = self.doc.modelspace()
        self.doc.styles.add("S", font="LiberationSans-Regular.ttf")
        self.doc.styles.add("B", font="LiberationSans-Bold.ttf")
        for n, (c, w, lt) in LAYERS.items():
            self.doc.layers.add(n, color=c, lineweight=w, linetype=lt)
        self.W, self.H = 420 * k, 297 * k
        f = [(10, 10), (410, 10), (410, 287), (10, 287)]
        self.m.add_lwpolyline([(x * k, y * k) for x, y in f], close=True, dxfattribs={"layer": "FRAME"})
        self.m.add_lwpolyline([(0, 0), (self.W, 0), (self.W, self.H), (0, self.H)], close=True, dxfattribs={"layer": "THIN"})
        s = f"1:{scale:g}" if scale >= 1 else f"{1/scale:g}:1"
        X, Y = 230, 10
        for x0, y0, x1, y1 in [(X, Y, 410, Y + 30), (X, Y + 15, 410, Y + 15), (X + 90, Y, X + 90, Y + 15), (X + 118, Y, X + 118, Y + 15), (X + 150, Y, X + 150, Y + 15)]:
            if y0 != y1 and x0 != x1:
                self.m.add_lwpolyline([(a * k, b * k) for a, b in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]], close=True, dxfattribs={"layer": "OUTLINE"})
            else:
                self.m.add_line((x0 * k, y0 * k), (x1 * k, y1 * k), dxfattribs={"layer": "THIN"})
        self.ptext(X + 3, Y + 20, title, 5, "B")
        for x, a, b in [(X + 3, "PROJECT", "Smart iPad stand, design rev B"), (X + 93, "SCALE", s + " on A3"), (X + 121, "DATE", "2026-12-27"), (X + 153, "SHEET", f"{no} of {total}")]:
            self.ptext(x, Y + 10, a, 1.8); self.ptext(x, Y + 4, b, 2.9)
        self.ptext(13, 13, "Dimensions in mm. Third-angle projection. Tolerances +/-0.2 unless stated. Planning drawing, not released for manufacture. " , 2.2)
        if note:
            self.ptext(13, 17.5, note, 2.2)
        ds = self.doc.dimstyles.new("D")
        ds.dxf.dimtxt, ds.dxf.dimasz, ds.dxf.dimexe, ds.dxf.dimexo, ds.dxf.dimgap = 2.6 * k, 2.2 * k, 1.2 * k, 1.0 * k, 0.8 * k
        ds.dxf.dimtxsty, ds.dxf.dimdec, ds.dxf.dimzin, ds.dxf.dimclrt, ds.dxf.dimclrd, ds.dxf.dimclre, ds.dxf.dimtad = "S", 1, 8, 5, 5, 5, 1
        ds.dxf.dimdsep = ord(".")

    # ---- paper-space helpers (mm on the A3 sheet) ----
    def ptext(self, x, y, s, h=2.8, style="S", align="LEFT", layer="TEXT"):
        self.m.add_text(s, height=h * self.k, dxfattribs={"style": style, "layer": layer}).set_placement((x * self.k, y * self.k), align=TA[align])

    def ptable(self, x, y, cols, rows, h=2.5, lead=4.6, head=True):
        """Table with its top-left corner at paper x, y. cols = widths."""
        W = sum(cols)
        for i, r in enumerate(rows):
            yy = y - lead * (i + 1); xx = x
            for w, c in zip(cols, r):
                self.ptext(xx + 1.2, yy + 1.3, str(c), h, "B" if head and i == 0 else "S"); xx += w
            self.m.add_line((x * self.k, yy * self.k), ((x + W) * self.k, yy * self.k), dxfattribs={"layer": "THIN"})
        self.m.add_lwpolyline([(a * self.k, b * self.k) for a, b in [(x, y), (x + W, y), (x + W, y - lead * len(rows)), (x, y - lead * len(rows))]], close=True, dxfattribs={"layer": "OUTLINE"})

    def view(self, px, py, zoom=1.0):
        return View(self, px * self.k, py * self.k, zoom)

    def save(self, folder, name):
        self.doc.saveas(f"{folder}/{name}.dxf")


class View:
    """A view with its own origin on the sheet. zoom > 1 is an enlarged detail; dimensions still read true."""

    def __init__(self, sheet, ox, oy, zoom):
        self.s, self.m, self.k, self.o, self.z = sheet, sheet.m, sheet.k, (ox, oy), zoom

    def p(self, x, y):
        return (self.o[0] + x * self.z, self.o[1] + y * self.z)

    def geom(self, g, layer="OUTLINE"):
        if g.is_empty:
            return
        if g.geom_type.startswith("Multi") or g.geom_type == "GeometryCollection":
            for q in g.geoms:
                self.geom(q, layer)
        elif g.geom_type == "Polygon":
            for r in [g.exterior, *g.interiors]:
                self.m.add_lwpolyline([self.p(*c) for c in r.coords[:-1]], close=True, dxfattribs={"layer": layer})
        elif g.geom_type in ("LineString", "LinearRing"):
            self.m.add_lwpolyline([self.p(*c) for c in g.coords], dxfattribs={"layer": layer})

    def stack(self, items):
        """Back-to-front list of (shape, layer, [inner lines]). Hides whatever is behind."""
        for i, (g, layer, inner) in enumerate(items):
            cover = unary_union([q[0] for q in items[i + 1:]]) if i + 1 < len(items) else Polygon()
            polys = g.geoms if g.geom_type == "MultiPolygon" else [g]
            for q in polys:
                for r in [q.exterior, *q.interiors]:
                    line = LineString(r.coords).difference(cover.buffer(-1e-6))
                    if line.equals(LineString(r.coords)):
                        self.geom(Polygon(r), layer)
                    else:
                        from shapely.ops import linemerge
                        self.geom(linemerge(line) if line.geom_type == "MultiLineString" else line, layer)
            for l in inner:
                self.geom(l.difference(cover), "THIN")

    def line(self, a, b, layer="THIN"):
        self.m.add_line(self.p(*a), self.p(*b), dxfattribs={"layer": layer})

    def circ(self, x, y, r, layer="OUTLINE", mark=False):
        self.m.add_circle(self.p(x, y), r * self.z, dxfattribs={"layer": layer})
        if mark:
            e = r + 2.5 * self.k / self.z
            self.line((x - e, y), (x + e, y), "CENTER"); self.line((x, y - e), (x, y + e), "CENTER")

    def hatch(self, g, angle=45, scale=1.0, color=8):
        for q in (g.geoms if hasattr(g, "geoms") else [g]):
            h = self.m.add_hatch(color=color, dxfattribs={"layer": "HATCH"})
            h.set_pattern_fill("ANSI31", scale=0.55 * self.k * scale, angle=angle - 45)
            h.paths.add_polyline_path([self.p(*c) for c in q.exterior.coords], is_closed=True)
            for r in q.interiors:
                h.paths.add_polyline_path([self.p(*c) for c in r.coords], is_closed=True, flags=16)

    def text(self, x, y, s, h=2.6, style="S", align="LEFT", dx=0, dy=0, layer="TEXT"):
        a = self.p(x, y)
        self.m.add_text(s, height=h * self.k, dxfattribs={"style": style, "layer": layer}).set_placement((a[0] + dx * self.k, a[1] + dy * self.k), align=TA[align])

    def dim(self, a, b, off, angle=0, text="<>"):
        """Linear dimension; off = distance of the dimension line from a, in paper mm. angle 0, 90 or 'al' (aligned)."""
        A, B = self.p(*a), self.p(*b)
        ov = {"dimlfac": 1 / self.z}
        if angle == "al":
            d = self.m.add_aligned_dim(p1=A, p2=B, distance=off * self.k, text=text, dimstyle="D", override=ov)
        else:
            base = (A[0], A[1] + off * self.k) if angle == 0 else (A[0] + off * self.k, A[1])
            d = self.m.add_linear_dim(base=base, p1=A, p2=B, angle=angle, text=text, dimstyle="D", override=ov)
        d.set_dxf = None
        d.dimension.dxf.layer = "DIM"
        d.render()

    def leader(self, tip, dx, dy, s, h=2.5, arrow=True):
        """Note with a leader. dx, dy = text position from the tip, in paper mm."""
        t = self.p(*tip); e = (t[0] + dx * self.k, t[1] + dy * self.k)
        side = 1 if dx >= 0 else -1
        f = (e[0] + side * 3 * self.k, e[1])
        self.m.add_lwpolyline([t, e, f], dxfattribs={"layer": "DIM"})
        if arrow:
            self.m.add_circle(t, 0.45 * self.k, dxfattribs={"layer": "DIM"})
        for i, part in enumerate(s.split("\n")):
            self.m.add_text(part, height=h * self.k, dxfattribs={"style": "S", "layer": "TEXT"}).set_placement(
                (f[0] + side * 1 * self.k, f[1] - (0.35 * h + i * 1.45 * h) * self.k), align=TA.LEFT if side > 0 else TA.RIGHT)

    def balloon(self, tip, dx, dy, n):
        t = self.p(*tip); e = (t[0] + dx * self.k, t[1] + dy * self.k); r = 3.6 * self.k
        L = math.hypot(dx, dy) * self.k
        self.m.add_line(t, (e[0] - dx * self.k / L * r, e[1] - dy * self.k / L * r), dxfattribs={"layer": "DIM"})
        self.m.add_circle(t, 0.5 * self.k, dxfattribs={"layer": "DIM"})
        self.m.add_circle(e, r, dxfattribs={"layer": "DIM"})
        self.m.add_text(str(n), height=3 * self.k, dxfattribs={"style": "B", "layer": "TEXT"}).set_placement(e, align=TA.MIDDLE_CENTER)

    def title(self, x, y, s, sub=""):
        self.text(x, y, s, 3.6, "B", "MIDDLE_CENTER")
        if sub:
            self.text(x, y, sub, 2.4, "S", "MIDDLE_CENTER", dy=-4.6)

"""A simple 3D block model of the stand, extruded from the same outlines as the engineering sheets.
It is a preview for the README, not the CAD model: no holes, gears, wiring or fillets.
Writes block-model.stl, puts the same model in the README, and gives make_hero.py its parts.
Run:  python block_model.py     (needs numpy, shapely, ezdxf, trimesh, mapbox_earcut)
"""
import os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
sys.path[:0] = [os.path.join(ROOT, d) for d in ("3 Drawings", "4 Simulation")]
import make_drawings as D
import params as P
import geometry as K
from shapely import affinity

IPAD = P.DEVICES["iPad Air 13 portrait"]


def parts(dev=IPAD):
    """List of (level, kind, outline, start, depth, material). level: 0 base, 1 and 2 links, 3 cradle and device.
    kind "side": outline in (x, z), from y = start to start + depth.  kind "top": outline in (x, y), from z = start up.
    The cradle's own axes are x = up the screen, z = away from the user, as in make_art.py."""
    m, h, w, t = dev; o = P.HEAD_OFF; u = h - P.LIP; out = []
    side = lambda lv, g, y0, y1, mat: out.append((lv, "side", g, y0, y1 - y0, mat))
    top = lambda lv, g, z0, z1, mat: out.append((lv, "top", g, z0, z1 - z0, mat))
    flip = lambda g: affinity.scale(g, 1, -1, origin=(0, 0))
    hs = lambda g, y0, y1, mat: side(3, flip(g), y0, y1, mat)              # cradle part drawn from the side
    hf = lambda g, o0, o1, mat: top(3, affinity.affine_transform(g, [0, 1, 1, 0, 0, 0]), -o1, -o0, mat)   # drawn from the front
    H, F = D.HW / 2, D.FW / 2
    for x in (-P.FOOT_X, P.FOOT_X):
        for y in (-P.FOOT_Y, P.FOOT_Y):
            top(0, D.circle(x, y, 8), 0, 6, "rubber")
    top(0, D.rbox(-100, -90, 100, 90, 22), 6, P.BASE_H, "base")
    side(0, D.pedestal(), -H, H, "base")
    side(0, D.circle(10, 18, 13), 90, 100, "alu")
    side(0, D.circle(*P.J1, 9), -F - 1.5, F + 1.5, "pin")
    for lv, L in ((1, D.LINK1), (2, D.LINK2)):
        length = (P.L1, P.L2)[lv - 1]
        side(lv, L["all"].intersection(D.box(30, -200, 400, 200)), -H, H, "alu")
        side(lv, L["fork"], H + .5, F, "alu2"); side(lv, L["fork"], -F, -H - .5, "alu2")
        side(lv, L["fork"].intersection(D.box(30, -200, 400, 200)), -F, F, "alu2")
        side(lv, D.circle(length, 0, 9), -F - 1.5, F + 1.5, "pin")
    fork = D.hull(D.circle(0, 0, 16), D.box(-15, 20, 15, o - 10))
    hs(fork, H + .5, F, "alu2"); hs(fork, -F, -H - .5, "alu2")
    spine = D.unary_union([D.rbox(-30, -99, 30, 45, 4), D.rbox(-60, -99, 60, -62, 6), D.rbox(-55, 15, 55, 41, 6)]).buffer(-4).buffer(4)
    hf(spine, o - 10, o - 5, "alu")
    hs(D.hull(*[c.buffer(.3) for c in D.coils()], D.box(-P.LIP - 3, o - 12, -42, o - 9)), -26, 26, "alu2")
    for s in (-1, 1):
        hs(D.unary_union([D.box(-P.LIP - 4, o - 10, -P.LIP, o + 19), D.box(-P.LIP - 4, o + 15, -P.LIP + 5, o + 19)]), min(20 * s, 60 * s), max(20 * s, 60 * s), "alu")
        for a, b, c, d in ((19, -85, 29, 5), (45, 18, 55, 38), (40, -85, 56, -67)):
            hf(D.rbox(min(a * s, c * s), b, max(a * s, c * s), d, 3), o - 5, o, "rubber")
        hs(D.jaw(h, t), min(14 * s, 28 * s), max(14 * s, 28 * s), "alu")
    hs(D.box(u + t * D.TAN + 2, o - 9, u + t * D.TAN + 8, o + 22), -28, 28, "alu")
    for g, half in zip(D.slides(h, t) or (), (10.6, 7)):
        hs(g, -half, half, "alu2")
    hf(D.rbox(-w / 2, -P.LIP, w / 2, u, 17), o, o + t, "device")
    hf(D.rbox(-w / 2 + 8, -P.LIP + 8, w / 2 - 8, u - 8, 10), o + t, o + t + .3, "screen")
    return out


def solid(outline, tol):
    import trimesh
    g = outline.simplify(tol)
    return [trimesh.creation.extrude_polygon(p, 1.0) for p in getattr(g, "geoms", [g])]


def triangles(tilt=70, tol=1.6):
    q = K.best_pose(IPAD, tilt); q1, q2 = q["q1"], q["q2"]
    j2, j3 = K.fk(q1, q2)
    place = {0: (np.zeros(2), 0), 1: (P.J1, q1), 2: (j2, q2), 3: (j3, 180 - tilt)}
    for level, kind, g, start, depth, mat in parts():
        if mat in ("screen", "rubber") and level or g.area < 40:                 # too small to see in the viewer
            continue
        for m in solid(g, tol):
            v = m.vertices * [1, 1, depth] + [0, 0, start]
            f = m.faces
            if kind == "side":
                v = v[:, [0, 2, 1]]; f = f[:, ::-1]
            at, a = place[level]; c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
            x, z = v[:, 0] * c - v[:, 2] * s + at[0], v[:, 0] * s + v[:, 2] * c + at[1]
            y, t = v[:, 1], np.radians(-24)                # turned so that the viewer on GitHub opens with the screen and the arm in sight
            yield from np.c_[x * np.cos(t) - y * np.sin(t), x * np.sin(t) + y * np.cos(t), z][f]


def stl():
    n = lambda v: " ".join(str(int(x)) for x in v)
    rows = ["solid stand"]
    for tri in triangles():
        tri = np.round(tri)
        r = np.cross(tri[1] - tri[0], tri[2] - tri[0]); a = np.linalg.norm(r)
        if a < .5:
            continue
        rows.append(f"facet normal {' '.join(f'{x + 0:.2g}' for x in r / a)}\nouter loop\n" + "".join(f"vertex {n(v)}\n" for v in tri) + "endloop\nendfacet")
    return "\n".join(rows + ["endsolid stand"]) + "\n"


if __name__ == "__main__":
    s = stl()
    open(os.path.join(HERE, "block-model.stl"), "w").write(s)
    readme = os.path.join(ROOT, "README.md"); text = open(readme, encoding="utf-8").read()
    text = re.sub(r"```stl\n.*?```", lambda _: "```stl\n" + s + "```", text, flags=re.S)
    open(readme, "w", encoding="utf-8").write(text)
    print(s.count("facet normal"), "triangles,", len(s) // 1024, "KB")

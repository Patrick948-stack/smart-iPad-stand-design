"""Draws all eight sheets from the same numbers the simulation uses: one PDF, plus a DXF
and two PNGs of each (Pictures, and Pictures/Dark for dark screens).
Run:  python make_drawings.py     (needs numpy, ezdxf, shapely, matplotlib, pymupdf)
"""
import json, math, os, sys
import numpy as np
from draw_lib import *
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "4 Simulation"))
import params as P
import geometry as K

N = 8
R1, R3 = 26.0, 21.0            # drum radius: shoulder and elbow, wrist
HW, CH = 46.0, 5.0             # housing width, fork cheek thickness
FW = HW + 2 * CH + 1.0         # over the fork cheeks
IPAD = P.DEVICES["iPad Air 13 portrait"]


# ---------- parts in their own coordinates (x along the link, joint at 0) ----------
def link(L, off, r_drum, side, r_fork, r_end):
    """Side silhouette of a link: fork at 0, drum and slanted motor bay at L. side = +1 or -1."""
    a = math.asin(off / L)
    d = np.array([-math.cos(a), -side * math.sin(a)])
    p = np.array([L, 0]) + off * np.array([-math.sin(a), side * math.cos(a)])
    bay = hull(circle(*(p - 20 * d), 11), circle(*(p + 68 * d), 13.5), circle(L, 0, r_drum))
    arm = hull(circle(*(p + 66 * d), 13.5), circle(36, 0, r_end))
    fork = hull(circle(0, 0, r_fork), circle(46, 0, r_fork - 3))
    return dict(all=unary_union([bay, arm, fork]), fork=fork, bay=bay, worm=p, d=d, a=math.degrees(a))


WAIT = tuple(K.best_pose(P.DEVICES["iPhone 18 Pro Max portrait"], 75)[k] for k in ("q1", "q2"))    # pose for an empty stand
LINK1 = link(P.L1, 28, R1, 1, 18, 13)
LINK2 = link(P.L2, 23, R3, -1, 18, 13)


TAN = math.tan(math.radians(P.JAW_SLOPE))


def jaw(h, t):
    """Top jaw, side silhouette, resting on a device of height h and thickness t. Same axes as head()."""
    o = P.HEAD_OFF; u = h - P.LIP
    xi, xo = u + t * TAN, u + (t - 17) * TAN             # the sloped face meets the device's front edge
    return Polygon([(xi, o - 9), (xi, o), (xo, o + 17), (xo + 5, o + 22), (xi + 8, o + 22), (xi + 8, o - 9)])


def slides(h, t):
    """The two sliding stages where they show above the cradle plate: (outer channel, inner strip) or None."""
    o = P.HEAD_OFF; top = h - P.LIP + t * TAN + 8
    if top <= P.CRADLE_TOP:
        return None
    mid = P.CRADLE_TOP + (top - P.CRADLE_TOP) * 112 / 154         # the two stages share the travel
    return box(P.CRADLE_TOP - 1, o - 9.5, mid, o - 5.5), box(mid - 1, o - 8.7, top, o - 6.3)


def coils():
    """The two constant-force springs behind the lower end of the plate."""
    y = P.HEAD_OFF - P.PAD - P.PLATE - 10
    return [circle(P.COIL[0] + 10.5, y, 9.7), circle(P.COIL[1] - 10.5, y, 9.7)]


def head(jaw_at=None):
    """Cradle side silhouette. Local axes: x = up the screen, y = out of the screen. jaw_at = (height, thickness)."""
    o = P.HEAD_OFF
    fork = hull(circle(0, 0, 16), box(-15, 20, 15, o - 10))
    plate = rbox(-P.LIP - 4, o - 10, P.CRADLE_TOP, o - 5, 1.5)
    ledge = unary_union([box(-P.LIP - 4, o - 10, -P.LIP, o + 19), rbox(-P.LIP - 4, o + 15, -P.LIP + 5, o + 19, 1)])
    cover = hull(*[c.buffer(.3) for c in coils()], box(-P.LIP - 3, o - 12, -42, o - 9))     # smooth cover over the springs
    s = [fork, plate, ledge, cover]
    if jaw_at:
        s += [jaw(*jaw_at), *(slides(*jaw_at) or ())]
    return unary_union(s)


def pads():
    o = P.HEAD_OFF
    return [rbox(-85, o - 5, 5, o, .8), rbox(18, o - 5, 38, o, .8)]


def to_side(shape, j3, tilt):
    """Head coordinates -> side view (x forward, z up). Local y is 'out', which is clockwise from 'up'."""
    m = affinity.scale(shape, 1, -1, origin=(0, 0))
    return place(m, j3, 180 - tilt)


def pedestal():
    j = P.J1
    return unary_union([hull(circle(*j, R1), box(j[0] - 30, 30, j[0] + 30, 34)),
                        hull(rbox(-62, 32, 14, 55, 6), box(-62, 32, 26, 33))]).difference(box(-200, 0, 200, P.BASE_H))


def side_view(v, tilt, dev=IPAD, q=None, detail=True, device=True, dial=True):
    if q is None:
        s = K.best_pose(dev, tilt); q = (s["q1"], s["q2"])
    m, h, w, t = dev
    j2, j3 = K.fk(*q)
    base = rbox(-100, 6, 100, P.BASE_H, 5)
    feet = [box(x - 8, 0, x + 8, 6) for x in (-P.FOOT_X, P.FOOT_X)]
    items = [(f, "OUTLINE", []) for f in feet] + [(base, "OUTLINE", [LineString([(-100, 11), (100, 11)])])]
    items.append((pedestal(), "OUTLINE", []))
    if device:
        items.append((to_side(rbox(-P.LIP, P.HEAD_OFF, h - P.LIP, P.HEAD_OFF + t, min(2.5, t / 2.2)), j3, tilt), "DEVICE", []))
    items.append((to_side(head((h, t) if device else (P.JAW[0], 6)), j3, tilt), "OUTLINE", []))
    items += [(to_side(p, j3, tilt), "THIN", []) for p in pads()]
    # links: each fork wraps the drum of the part below it, so later parts are drawn on top
    l1, l2 = place(LINK1["all"], P.J1, q[0]), place(LINK2["all"], j2, q[1])
    items.append((l2, "OUTLINE", [LineString(place(LINK2["fork"], j2, q[1]).exterior.coords)]))
    items.insert(len(items) - 1, (l1, "OUTLINE", [LineString(place(LINK1["fork"], P.J1, q[0]).exterior.coords)]))
    items.append((to_side(hull(circle(0, 0, 16), box(-15, 20, 15, P.HEAD_OFF - 10)), j3, tilt), "OUTLINE", []))
    v.stack(items)
    for j, r in ((P.J1, 6), (j2, 6), (j3, 6)):
        v.circ(*j, r, "THIN")
        if detail:
            v.circ(*j, 9, "THIN", mark=True)
    if dial:
        v.circ(10, 18, 13, "HIDDEN")
    return dict(q=q, j2=j2, j3=j3, tilt=tilt, h=h, t=t, state=K.state(dev, tilt, *q))


def jaw_front(top, t, k=1.0):
    """Top jaw from the front: a bridge with two fingers. top = top edge of the device, k = foreshortening."""
    lo, hi = top + (t - 17) * TAN * k, top + (t * TAN + 8) * k
    fingers = [rbox(sx * 21 - 7, lo, sx * 21 + 7, hi, 2) for sx in (-1, 1)]
    return unary_union([rbox(-28, hi - 6, 28, hi, 2), *fingers])


# ---------- sheets ----------
def sheet1():
    s = Sheet(1, N, "General arrangement", 2.5, "Shown with a 13-inch iPad Air in portrait at 70 degrees, in the pose the stand chooses for it.")
    v = s.view(82, 50)
    r = side_view(v, 70)
    st = r["state"]; up, out = K.frame(70)
    top = r["j3"] + up * (r["h"] + 8 + r["t"] * TAN - P.LIP) + out * (P.HEAD_OFF - 5)
    v.dim((-100, 6), (100, 6), -16)
    v.dim((-85, 0), (85, 0), -9, text="170 feet")
    v.dim((-100, 0), (-100, P.BASE_H), -8, 90)
    v.dim((P.J1[0], 0), (P.J1[0], P.J1[1]), -33, 90)
    v.dim((100, 0), tuple(top), 43, 90, "<> overall")
    v.dim((100, 0), tuple(st["centre"]), 34, 90, "<> screen centre")
    v.dim(tuple(P.J1), tuple(r["j2"]), 33, "al")
    v.dim(tuple(r["j2"]), tuple(r["j3"]), 16, "al")
    # tilt angle
    b = r["j3"] - up * (P.LIP + 4) + out * (P.HEAD_OFF + 24)
    v.line(tuple(b), tuple(b + [40, 0])); v.line(tuple(b), tuple(b + up * 45), "CENTER")
    s.m.add_arc(v.p(*b), 30, 0, 180 - 70, dxfattribs={"layer": "DIM"})
    v.text(*b, "70 deg", 2.2, dx=.8, dy=2.5)
    v.circ(*st["cg"], 3.5, "ACCENT"); v.line((st["cg"][0], st["cg"][1]), (st["cg"][0], 0), "CENTER")
    v.leader(tuple(st["cg"]), 4, -10, "Centre of\ngravity")
    v.title(10, -57, "SIDE VIEW", "User sits to the right. Dial is on the far side.")
    for tip, dx, dy, n in [((75, 24), 14, 4, 1), ((-83, 58), -10, 3, 2), (place(circle(85, 6, 1), P.J1, r["q"][0]).centroid.coords[0], -14, -4, 3),
                           (tuple(r["j2"] + [-8, 14]), -14, 13, 4), (place(circle(60, 0, 1), r["j2"], r["q"][1]).centroid.coords[0], -3, -17, 5),
                           (tuple(r["j3"] + [-9, 0]), -11, -8, 6), (tuple(r["j3"] - up * 30 + out * 27), -9, -9, 7),
                           (tuple(top - up * 3), -12, 6, 8), (tuple(r["j3"] - up * 97 + out * 50), 11, -6, 9), ((85, 3), 9, -5, 10)]:
        v.balloon(tip, dx, dy, n)
    # front view (third angle: placed to the right of the left-side view)
    f = s.view(212, 50)
    h, w, t = IPAD[1:]
    lo, hi = (r["j3"] - up * P.LIP)[1], (r["j3"] + up * (h - P.LIP))[1]
    sn = math.sin(math.radians(70))
    dev = rbox(-w / 2, lo, w / 2, hi + 0, 10)
    base = rbox(-90, 6, 90, P.BASE_H, 5)
    items = [(box(x - 8, 0, x + 8, 6), "OUTLINE", []) for x in (-75, 75)] + [
        (box(90, 5, 100, 31), "OUTLINE", [LineString([(92, 5), (92, 31)])]), (base, "OUTLINE", [LineString([(-90, 11), (90, 11)])]),
        (rbox(-FW / 2, 34, FW / 2, 96, 4), "OUTLINE", []),
        (box(-28, hi - 2, 28, hi + 4), "OUTLINE", []), (dev, "DEVICE", []), (rbox(-w / 2 + 9, lo + 9 * sn, w / 2 - 9, hi - 9 * sn, 5), "THIN", []),
        (unary_union([rbox(-60, lo - 5, -20, lo + 5, 2), rbox(20, lo - 5, 60, lo + 5, 2), box(-22, lo - 5, 22, lo - 1)]), "OUTLINE", []),
        (jaw_front(hi, 6, sn), "OUTLINE", []), (rbox(-12, 16, 12, 19, 1.5), "ACCENT", [])]
    f.stack(items)
    f.geom(rbox(-23, r["j2"][1] - 26, 23, r["j2"][1] + 26, 3), "HIDDEN"); f.geom(rbox(-FW / 2, r["j3"][1] - 21, FW / 2, r["j3"][1] + 21, 3), "HIDDEN")
    f.line((0, -8), (0, hi + 18), "CENTER")
    f.dim((-90, 6), (90, 6), -11.2); f.dim((-75, 0), (75, 0), -4.2, text="150 feet")
    f.dim((-w / 2, hi), (w / 2, hi), -28, text="214.9 iPad"); f.dim((-60, lo - 5), (60, lo - 5), -7, text="120 ledge")
    f.title(-40, -57, "FRONT VIEW")
    f.balloon((98, 18), 10, 9, 11); f.balloon((8, 17.5), 26, 5, 12)
    # top view above the front view, front edge toward the bottom of the sheet
    g = s.view(212, 244.5)
    T = lambda sh: affinity.rotate(sh, -90, origin=(0, 0))       # x forward -> down the sheet
    A = lambda x0, x1, yy: T(box(min(x0, x1), -yy, max(x0, x1), yy))
    j2, j3 = r["j2"], r["j3"]
    xt, xl = (j3 + up * (h - P.LIP))[0] , (j3 - up * P.LIP)[0]
    ob, ot = out * P.HEAD_OFF, out * (P.HEAD_OFF + t)
    dv = T(rbox(xt + ob[0], -w / 2, xl + ot[0], w / 2, 5))
    l1 = place(LINK1["all"], P.J1, r["q"][0]).bounds; l2 = place(LINK2["all"], j2, r["q"][1]).bounds
    led = (j3 - up * P.LIP + out * (P.HEAD_OFF + 19))[0]
    g.stack([(T(box(-3, 90, 23, 100)), "OUTLINE", []), (T(rbox(-100, -90, 100, 90, 25)), "OUTLINE", [T(LineString(rbox(-97, -87, 97, 87, 22).exterior.coords))]),
             (A(-90, 14, 28.5), "OUTLINE", []), (A(l1[0], l1[2], FW / 2), "OUTLINE", []), (A(l2[0], l2[2], FW / 2), "OUTLINE", []),
             (A(xl, led, 60), "OUTLINE", []), (dv, "DEVICE", []), (A(xt + 24, xt + 54, 28), "OUTLINE", [])])
    g.line((0, 48), (0, -60), "CENTER")
    g.dim((90, 100), (90, -100), 17, 90, "200")
    g.text(-90, 100, "TOP VIEW", 3.6, "B", dx=-34, dy=-6); g.text(-90, 100, "Front edge at the bottom", 2.4, dx=-46, dy=-11)
    s.ptable(292, 278, [9, 46, 60], [["No", "Part", "What it does"], [1, "Base with steel ballast", "Weight, battery, electronics"], [2, "Shoulder pedestal", "First drive, fixed to the base"],
        [3, "Lower link", "Carries the elbow drive"], [4, "Elbow joint", "Worm drive with slip clutch"], [5, "Upper link", "Carries the wrist drive"],
        [6, "Wrist joint", "Sets the screen angle"], [7, "Open cradle", "Pads hold the device, cameras clear"], [8, "Top jaw", f"Sprung, grips {P.JAW[0]:.0f} to {P.JAW[1]:.0f} mm"],
        [9, "Ledge", "Two hooks, gap for the cable"], [10, "Sensing feet, 4 off", "Load cell above each foot"], [11, "Tilt dial", "Roll back to lean back"], [12, "Status light", "Moving, steady, low battery"]], 2.4)
    s.ptable(292, 212, [55, 60], [["Key figure", "Value"], ["Mass of the stand", f"{P.M_STAND:.2f} kg (estimate)"], ["Screen angle", "20 to 100 deg"], ["Device mass", "up to 1.0 kg with case"],
        ["Press that lifts a foot", f"{st['tip']:.1f} N in this pose"], ["Shoulder, elbow in this pose", f"{r['q'][0]:.0f} deg, {r['q'][1]:.0f} deg"]], 2.4)
    return s, "Sheet 1 General arrangement"


def sheet2():
    s = Sheet(2, N, "Range of motion", 5, "Each pose is the steadiest one the control program found. Dot: combined centre of gravity, always between the feet.")
    rows = [["Device", "Screen", "Shoulder", "Elbow", "Screen centre", "Press to lift a foot", "Slope margin"]]
    px = [52, 122, 192, 262]
    for i, t in enumerate((20, 45, 70, 100)):
        v = s.view(px[i], 198); r = side_view(v, t, detail=False, dial=False); c = r["state"]["cg"]
        v.circ(*c, 5, "ACCENT"); v.line((c[0], c[1]), (c[0], -8), "CENTER"); v.line((-150, 0), (150, 0))
        v.title(0, -45, f"iPad portrait, {t} deg")
        v = s.view(px[i], 108); r = side_view(v, t, P.DEVICES["iPhone 18 Pro Max portrait"], detail=False, dial=False); c = r["state"]["cg"]
        v.circ(*c, 5, "ACCENT"); v.line((c[0], c[1]), (c[0], -8), "CENTER"); v.line((-150, 0), (150, 0))
        v.title(0, -45, f"iPhone Pro Max, {t} deg")
    for name in ("iPad Air 13 portrait", "iPad Air 13 landscape", "iPhone 18 Pro Max portrait", "iPhone 13 mini landscape", "Tab S11 Ultra landscape"):
        for t in (20, 70, 100):
            b = K.best_pose(P.DEVICES[name], t)
            rows.append([name, f"{t} deg", f"{b['q1']:.0f} deg", f"{b['q2']:.0f} deg", f"{b['centre'][1]:.0f} mm high", f"{b['tip']:.1f} N" if b["tip"] < 40 else "over 40 N", f"{b['slope_margin']:.0f} deg"])
    s.ptable(20, 92, [48, 18, 19, 17, 30, 34, 26], rows, 2.5, 4.4)
    # parked pose
    v = s.view(350, 198); side_view(v, 75, IPAD, WAIT, detail=False, device=False, dial=False); v.line((-150, 0), (150, 0))
    v.title(0, -45, "Waiting for a device", "Screen angle 75 deg, jaw closed")
    s.ptable(305, 160, [50, 50], [["Joint", "Travel"], ["Shoulder, from horizontal", "30 to 150 deg"], ["Elbow, against lower link", "-150 to +30 deg"], ["Screen angle", "20 to 100 deg"],
                                  ["Top jaw", f"grips {P.JAW[0]:.0f} to {P.JAW[1]:.0f} mm tall"], ["Shoulder and elbow speed", "about 9.5 and 10 deg/s"], ["Wrist speed", "about 28 deg/s"]], 2.5, 4.8)
    return s, "Sheet 2 Range of motion"


BAR = (55, 12.7, 12.7)


def sheet3():
    s = Sheet(3, N, "Base assembly", 1.5, "Plan is shown with the cover removed.")
    v = s.view(92, 208)
    v.geom(rbox(-100, -90, 100, 90, 25)); v.geom(rbox(-97.5, -87.5, 97.5, 87.5, 22.5), "THIN")
    for sx in (-1, 1):
        for sy in (-1, 1):
            v.circ(sx * 85, sy * 75, 8, "HIDDEN", mark=True)
            v.geom(rbox(min(sx * 90, sx * 35), sy * 75 - 6.35, max(sx * 90, sx * 35), sy * 75 + 6.35, 0))
            for x in (85, 70, 55, 40):
                v.circ(sx * x, sy * 75, 2.2, "THIN") if x in (85, 40) else None
    for sy in (-1, 1):
        c = rbox(-88, sy * 47 - 9.3, -23, sy * 47 + 9.3, 1.5); v.geom(c); v.text(-55.5, sy * 47, "18650 cell", 2.4, align="MIDDLE_CENTER")
    ped = rbox(-90, -23, 14, 23, 5); v.geom(ped)
    v.geom(rbox(-79, -8, -47 + 6, 8, 2), "THIN"); v.text(-62, 14, "Worm 1", 2.3, align="MIDDLE_CENTER")
    v.geom(rbox(-40, -10, 6, 10, 1)); v.text(-17, 0, "Motor 1", 2.4, align="MIDDLE_CENTER")
    pcb = rbox(25, -60, 88, 60, 2); v.geom(pcb, "ACCENT")
    for sh, tx in ((rbox(60, -9, 85.5, 9, .5), "ESP32-S3"), (rbox(30, 20, 40, 30, .5), "ADC"), (rbox(30, -32, 40, -22, .5), "IMU"), (rbox(50, 28, 80, 52, .5), "3 motor drivers"), (rbox(50, -52, 80, -28, .5), "Charger")):
        v.geom(sh, "THIN"); c = sh.centroid; v.text(c.x, c.y, tx, 2.0, align="MIDDLE_CENTER")
    v.geom(rbox(-3, 78, 17, 87, 1), "THIN"); v.geom(rbox(-3, 90, 23, 100, 1)); v.geom(rbox(-3, 87, 17, 90, 0), "THIN")
    v.geom(rbox(-100, -20 - 5, -92, -20 + 5 - 0, 1), "ACCENT")
    v.line((-108, 0), (108, 0), "CENTER"); v.line((0, -98), (0, 98), "CENTER")
    v.dim((-100, -90), (100, -90), -12); v.dim((-85, -75), (85, -75), -17.5 + 0, text="170"); v.dim((100, -75), (100, 75), 9, 90, "150"); v.dim((100, -90), (100, 90), 17, 90, "180")
    v.text(-95, -33, "USB-C", 2.4); v.leader((20, 96), 12, 6, "Tilt dial, 26 dia. Rolls the same way the screen tilts"); v.leader((62, 78), 44, 5, "Load cell bar 55 x 12.7 x 12.7, 4 off")
    v.leader((75, -56), 36, 5, "Main board 63 x 120")
    v.title(0, -119, "PLAN, COVER REMOVED", "User sits to the right")
    # section
    w = s.view(92, 50)
    plate = box(-97.5, 6, 97.5, 11); cover = unary_union([rbox(-100, 6, 100, 34, 5)]).difference(rbox(-97.5, 0, 97.5, 31.5, 3))
    w.geom(plate); w.hatch(plate, 45); w.geom(cover); w.hatch(cover, 135, .6)
    for sx in (-1, 1):
        w.geom(box(sx * 85 - 8, 0, sx * 85 + 8, 4)); w.geom(box(sx * 85 - 2.5, 4, sx * 85 + 2.5, 12.5), "THIN")
        w.geom(box(min(sx * 90, sx * 35), 12.5, max(sx * 90, sx * 35), 25.2)); w.geom(box(min(sx * 48, sx * 35), 11, max(sx * 48, sx * 35), 12.5), "THIN")
    w.geom(pedestal()); w.circ(*P.J1, 21.5, "HIDDEN"); w.circ(*P.J1, 4, "THIN", mark=True)
    w.geom(rbox(-76, 33, -44, 51, 1), "HIDDEN"); w.geom(rbox(-40, 32, 6, 52, 1), "HIDDEN"); w.circ(10, 18, 13, "PHANTOM")
    w.dim((-100, 6), (-100, 34), -8, 90, "28"); w.dim((100, 0), (100, 34), 9, 90); w.dim((P.J1[0], 34), (P.J1[0], 70), -34, 90, "36"); w.dim((-60, 42), (-60, 70), 62, 90, "28 centres")
    w.dim((-60, 100), (0, 100), 3); w.line((0, 0), (0, 104), "CENTER")
    w.leader((60, 8.5), 34, 14, "Steel ballast plate, 5 thick (sheet 4)"); w.leader((95, 32.8), 14, 12, "Moulded cover, 2.5 wall")
    w.title(0, -24, "SECTION THROUGH THE FEET AND PEDESTAL", "Pedestal drive shown dashed")
    # foot detail
    d = s.view(268, 160, 2.6)
    pl = box(0, 6, 62, 11).difference(box(9, 5, 19, 12)); d.geom(pl); d.hatch(pl, 45)
    d.geom(rbox(6, 0, 22, 3, 1)); d.hatch(rbox(6, 0, 22, 3, 1), 135, .5); d.geom(box(7, 3, 21, 5.6))
    d.geom(box(11.5, 5.6, 16.5, 25.2), "THIN"); d.geom(box(9, 12.5, 64, 25.2)); d.geom(box(48, 11, 64, 12.5)); d.geom(box(56.5, 6, 61.5, 29), "THIN")
    d.geom(hull(circle(29, 18.9, 4), circle(43, 18.9, 4)), "THIN")
    d.leader((20, 5.8), 12, -9, "0.4 stop gap"); d.dim((6, 0), (22, 0), -7, text="16 dia"); d.dim((64, 12.5), (64, 25.2), 8, 90)
    d.leader((7, 1.5), -14, -3, "Rubber pad"); d.leader((14, 22), -6, 15, "M5 screw joins foot\nto the free end"); d.leader((59, 28), 5, 4, "M5 screw\nto plate"); d.leader((36, 18.9), 3, 27, "Bar bends under load:\nthis is what is measured")
    d.title(35, -11, "DETAIL: ONE SENSING FOOT", "Enlarged. If someone leans on the stand, the gap closes and protects the load cell.")
    s.ptable(232, 106, [44, 130], [["Item", "Note"], ["Ballast plate", "Steel, 1.28 kg. Low and wide, so it does most of the work of staying upright"], ["Cells", "Two 18650 in series, 24 Wh, in a wrapped pack with its own protection board"],
        ["Main board", "Kept at the front, away from the motor and clear of the steel under the antenna"], ["Radio antenna", "Plate is cut away 15 mm around the antenna end of the ESP32-S3 (sheet 4)"],
        ["Dial", "Its axis is parallel to the joints, so rolling it back leans the screen back"], ["Load path", "Pedestal bolts through the cover into the steel plate, never into plastic alone"]], 2.4, 5)
    return s, "Sheet 3 Base assembly"


def sheet4():
    s = Sheet(4, N, "Ballast plate", 1, "Material: S235 or 1018 steel, 5 thick. Laser cut, deburr, zinc plate. Break all edges 0.5.")
    v = s.view(130, 165)
    g = rbox(-97.5, -87.5, 97.5, 87.5, 22.5).difference(rbox(72, -14, 110, 14, 3))
    feet = [(sx * 85, sy * 75) for sx in (-1, 1) for sy in (-1, 1)]
    fix = [(sx * 40, sy * 75) for sx in (-1, 1) for sy in (-1, 1)]
    ped = [(-84, -30), (-84, 30), (20, -30), (20, 30)]
    pcb = [(29, -56), (29, 56), (84, -56), (84, 56)]
    v.geom(g)
    for x, y in feet: v.circ(x, y, 5, mark=True)
    for x, y in fix: v.circ(x, y, 2.75, mark=True)
    for x, y in ped: v.circ(x, y, 2.25, mark=True)
    for x, y in pcb: v.circ(x, y, 1.25, mark=True)
    v.line((-106, 0), (106, 0), "CENTER"); v.line((0, -96), (0, 96), "CENTER")
    v.dim((-97.5, -87.5), (97.5, -87.5), -30); v.dim((-85, -75), (85, -75), -34, text="170"); v.dim((-40, -75), (40, -75), -26, text="80")
    v.dim((-97.5, 87.5), (-97.5, -87.5), -16, 90, "175"); v.dim((-85, -75), (-85, 75), -21, 90, "150"); v.dim((-84, -30), (-84, 30), -30 + 13, 90, "60")
    v.dim((-84, 30), (20, 30), 75, text="104"); v.dim((29, 56), (84, 56), 49, text="55"); v.dim((84, -56), (84, 56), 32, 90, "112"); v.dim((97.5, -14), (97.5, 14), 10, 90, "28 radio gap"); v.dim((72, 14), (97.5, 14), 11 + 0, text="25.5")
    v.dim((0, 0), (20, 0), 12, text="20"); v.dim((0, 0), (29, 0), -10, text="29")
    v.leader((97.5 - 6.6, -87.5 + 6.6), 9, -9, "R22.5, 4 corners")
    v.title(0, -137 + 0, "BALLAST PLATE, 1 OFF", "User side to the right")
    s.ptable(262, 280, [12, 34, 26, 74], [["Holes", "Size", "Quantity", "Purpose"], ["A", "10.0 dia, clearance", "4 at 170 x 150", "Foot post passes through to the load cell"], ["B", "5.5 dia", "4 at 80 x 150", "Fixed end of each load cell, M5"],
        ["C", "4.5 dia", "4 at 104 x 60", "Pedestal, M4 from below"], ["D", "M3 tapped", "4 at 55 x 112", "Main board standoffs"]], 2.4, 5)
    a = g.area - 4 * math.pi * 25 - 4 * math.pi * 2.75**2 - 4 * math.pi * 2.25**2 - 4 * math.pi * 1.25**2
    s.ptext(262, 247, f"Mass by calculation: {a*5*7.85e-6:.2f} kg", 3, "B")
    for i, l in enumerate(["Flatness 0.3 over the full plate. All four feet must touch the desk.", "Feet holes A: position within 0.2, because the balance point is", "calculated from where the feet are.", "", "Why steel and not a bigger base: weight placed low lets the base stay", "close to the footprint of an 11-inch iPad and still resist a firm press."]):
        s.ptext(262, 238 - 5 * i, l, 2.6)
    return s, "Sheet 4 Ballast plate"


def draw_link(s, px, py, py2, L, spec, r_drum, off, worm_d, wheel_d, worm_l, motor_l, name, side, lab):
    v = s.view(px, py)
    v.stack([(spec["all"], "OUTLINE", [LineString(spec["fork"].exterior.coords)])])
    for x in (0, L):
        v.circ(x, 0, 4, "OUTLINE", mark=True)
    v.circ(L, 0, wheel_d / 2, "HIDDEN")
    p, d = spec["worm"], spec["d"]; ang = math.degrees(math.atan2(d[1], d[0]))
    v.geom(place(box(-worm_l / 2, -worm_d / 2, worm_l / 2, worm_d / 2), p, ang), "HIDDEN")
    v.geom(place(box(20, -10, 20 + motor_l, 10), p, ang), "HIDDEN")
    v.line(tuple(p - 26 * d), tuple(p + 75 * d), "CENTER")
    o1, o2 = (-24, 24) if side > 0 else (24, -24)
    v.dim((0, 0), (L, 0), o1 - 4 * side); v.dim((0, -18), (0, 18), -14, 90, "R18"); v.dim((L, -r_drum), (L, r_drum), 24, 90, f"{2*r_drum:g} dia")
    v.dim((L, 0), tuple(p), 34, 90, f"{off} centres")
    v.leader(tuple(p + 45 * d), -22, 17 * side, "Motor, 20 dia gearmotor"); v.leader(tuple(p), 6, 15 * side, "Worm")
    v.leader((L - wheel_d * .25, -side * wheel_d * .2), 12, -17 * side, f"Worm wheel, {wheel_d:g} pitch dia")
    v.title(L / 2, (-58 if side > 0 else -66), f"{name}: SIDE")
    t = s.view(px, py2)
    body = unary_union([box(30, -HW / 2, L + r_drum, HW / 2)]).buffer(-3).buffer(3)
    cheeks = [box(-18, sy * (FW / 2) - (CH if sy > 0 else 0), 40, sy * (FW / 2) + (0 if sy > 0 else CH)) for sy in (1, -1)]
    root = box(30, -FW / 2, 50, FW / 2)
    al = unary_union([body, *cheeks, root]).buffer(-1).buffer(1); t.geom(al)
    for x in (0, L):
        t.line((x, -FW / 2 - 6), (x, FW / 2 + 6), "CENTER")
    t.line((-24, 0), (L + r_drum + 8, 0), "CENTER"); t.geom(box(-5, FW / 2 - CH, 5, FW / 2), "HIDDEN"); t.geom(box(-5, -FW / 2, 5, -FW / 2 + CH), "HIDDEN")
    t.dim((-18, -FW / 2), (-18, FW / 2), -9, 90); t.dim((-6, -FW / 2 + CH), (-6, FW / 2 - CH), 0, 90, f"{HW+1:g} inside") ; t.dim((L + r_drum, -HW / 2), (L + r_drum, HW / 2), 9, 90)
    t.title(L / 2, -FW / 2 - 14, f"{name}: TOP")


def sheet5():
    s = Sheet(5, N, "Lower and upper links", 1.5, "Housings: 6061 aluminium for prototypes, die-cast ADC12 for production. Wall 3. Covers and screws not shown.")
    draw_link(s, 55, 225, 125, P.L1, LINK1, R1, 28, 18, 40, 32, 46.2, "LOWER LINK", 1, "")
    draw_link(s, 240, 225, 125, P.L2, LINK2, R3, 23, 15.6, 32, 28, 44.7, "UPPER LINK", -1, "")
    s.ptable(20, 88, [46, 70, 70], [["Feature", "Lower link", "Upper link"], ["Axis to axis", "150 +/-0.1", "130 +/-0.1"], ["Drive inside", "Elbow: module 1 worm, 40:1, 156:1 motor", "Wrist: module 0.8 worm, 40:1, 63:1 motor"], ["Worm centre distance", "28 +/-0.05", "23 +/-0.05"],
        ["Bearing seats, both sides", "16 H7 x 5 deep", "16 H7 x 5 deep"], ["Fork bores", "8 H7 with 7 flat, clamps the shaft", "8 H7 with 7 flat, clamps the shaft"], ["Motor line slant", "10.8 deg, so the link can taper", "10.2 deg, so the link can taper"], ["Mass with drive", "0.47 kg (estimate)", "0.34 kg (estimate)"]], 2.5, 5)
    s.ptext(20, 42, "The centre distance matters most. Too wide gives play in the screen; too tight makes the worm bind.", 2.6)
    s.ptext(20, 37, "Cables run inside the link and cross each joint in a loose loop beside the shaft.", 2.6)
    s.ptext(20, 32, "Each fork wraps around the drum of the part below it, so the load is held on both sides of the joint.", 2.6)
    return s, "Sheet 5 Links"


def sheet6():
    s = Sheet(6, N, "Joint section (shoulder and elbow)", 0.4, "Wrist joint is the same design with a module 0.8 wheel, 32 pitch diameter, in a 42 drum.")
    v = s.view(140, 165)
    rect = lambda y0, y1, r0, r1: unary_union([box(y0, r0, y1, r1), box(y0, -r1, y1, -r0)])
    drum = unary_union([rect(-23, -20, 8, 26), rect(20, 23, 8, 26), rect(-23, 23, 23, 26)]); drum = unary_union([drum, rect(-20, -18, 8, 11), rect(18, 20, 8, 11)])
    parts = [(drum, 45, 1.2)]
    shaft = box(-28.5, -4, 28.5, 4)
    v.geom(shaft)
    cheeks = [box(-28.5, -18, -23.5, 18).difference(shaft), box(23.5, -18, 28.5, 18).difference(shaft)]
    for c in cheeks: v.geom(c); v.hatch(c, 135, 1.6)
    window = box(-17, -40, 3, -22); drum = drum.difference(window)      # opening where the worm meets the wheel
    v.geom(drum); v.hatch(drum, 45, 1.2)
    # stack along the shaft, left to right
    y = -17.5
    seq = [("plate", 4.0, 4, 18, 90), ("lining", 1.5, 10, 18, None), ("wheel", 10.0, 5, 21.5, 0), ("lining", 1.5, 10, 18, None), ("plate", 3.0, 4, 18, 90), ("spring", 4.0, 4.1, 10, None), ("nut", 5.0, 4, 9, 30)]
    pos = {}
    for i, (n, w, r0, r1, h) in enumerate(seq):
        g = rect(y, y + w, r0, r1); pos[i] = (y, y + w, r1)
        if n == "spring":
            for q in range(2):
                for sg in (1, -1):
                    v.line((y + 2 * q, sg * 4.2), (y + 2 * q + 1.4, sg * 10), "OUTLINE"); v.line((y + 2 * q + .8, sg * 4.2), (y + 2 * q + 2.0, sg * 10), "OUTLINE")
        else:
            v.geom(g, "ACCENT" if n == "lining" else "OUTLINE")
            if h is not None: v.hatch(g, h if h else 45, 1.0 if n != "wheel" else 2.0)
        y += w
    bush = rect(pos[2][0], pos[2][1], 4, 5); v.geom(bush, "THIN")
    for y0, y1 in ((-23, -18), (18, 23)):
        b = rect(y0, y1, 4, 8); v.geom(b)
        for sg in (1, -1): v.circ((y0 + y1) / 2, sg * 6, 1.4, "THIN")
    mag = rect(13, 16.5, 4, 7); v.geom(mag, "ACCENT"); v.geom(box(13.2, 8.4, 14.2, 13.4), "ACCENT")
    # worm below the wheel
    wy = (pos[2][0] + pos[2][1]) / 2
    bay = unary_union([box(wy - 14, -42, wy + 14, -26)]).difference(circle(wy, -28, 10.5)); bay = bay.difference(box(-50, -26, 50, 0))
    v.geom(bay); v.hatch(bay, 45, 1.2); v.circ(wy, -28, 8, "CENTER"); v.circ(wy, -28, 9, mark=True); v.circ(wy, -28, 3, "THIN")
    v.line((-36, 0), (36, 0), "CENTER"); v.line((wy, -44), (wy, 30), "CENTER")
    v.dim((-28.5, 18), (28.5, 18), 34, text="57 over fork"); v.dim((-23, 26), (23, 26), 6, text="46"); v.dim((-23, -26), (-23, 26), -30, 90, "52 dia"); v.dim((wy, 0), (wy, -28), 92, 90, "28 +/-0.05")
    L = [((-26, 12), -20, 34, "Fork of the next link.\nIts D-flat clamps\nthe shaft"), ((-20.5, 6), -46, 2, "Bearing 688ZZ\n8 x 16 x 5"), ((pos[0][0] + 2, -14), -52, -14, "Fixed plate, keyed\nto the shaft by\na D-flat"), ((pos[1][0] + .7, -16.5), -58, -34, "Friction lining,\nboth sides of\nthe wheel"),
         ((pos[2][0] + 6, 19), 62, 50, "Bronze worm wheel, 40 teeth. Free to turn on the shaft until the clutch grips it"), ((pos[4][0] + 1.5, 15.5), 60, 28, "Moving plate, keyed, slides along the shaft"), ((pos[5][0] + 2.5, 8.5), 56, 20, "Disc springs, 510 N at 5.0 N m"),
         ((pos[6][0] + 2.5, -7.5), 60, -10, "Locknut sets the slip torque (test T-04)"), ((16, 6.4), 50, -2, "Ring magnet on the shaft"), ((14, 12.5), 64, 14, "")]
    for tip, dx, dy, t in L[:-1]: v.leader(tip, dx, dy, t, 2.6)
    v.leader((wy + 7, -33), 38, -10, "Steel worm, single start.\nLead angle 3.6 deg", 2.6)
    v.leader((13.9, 12.5), 54, 4, "Angle sensor MA732 on a small board, reads the shaft itself", 2.6)
    v.title(0, -54, "SECTION ALONG THE JOINT AXIS")
    s.ptable(228, 113, [44, 136], [["Question", "Answer"], ["How does it hold with", "The worm is so shallow that the wheel cannot normally drive it back. No"], ["no battery?", "power is needed to stay in place."],
        ["How is it moved by hand?", "Push harder than the clutch grips and the shaft turns inside the wheel. The clutch"], ["", "then holds the new position."], ["What protects the gears?", "The clutch slips at 5.0 N m +/-15 %. The wheel is rated 5.79 N m at 100 rpm."],
        ["How does it sense angle?", "The sensor reads the shaft, after the clutch, so it sees hand moves and slips too."]], 2.5, 5)
    s.ptext(228, 70, "Friction lining must stay dry: grease the worm sparingly and keep the wheel rim shield fitted.", 2.6)
    return s, "Sheet 6 Joint section"


def cradle_front(v, h, t=6):
    """The empty cradle from the front, with the jaw where a device of height h would hold it."""
    spine = rbox(-30, -99, 30, 45, 4)
    fr = unary_union([spine, rbox(-60, -99, 60, -62, 6), rbox(-55, 15, 55, 41, 6)]).buffer(-4).buffer(4).difference(box(-11, -88, 11, 60))
    top = max(h - P.LIP + t * TAN + 8, -99 + 70)
    out = max(0, top - P.CRADLE_TOP) * 112 / 154
    channel, strip = box(-10.6, -87 + out, 10.6, 45 + out), box(-7, max(top - 66, -87), 7, top)
    v.stack([(fr, "OUTLINE", []), (channel, "THIN", []), (strip, "THIN", [])] + [(rbox(sx * 24 - 5, -85, sx * 24 + 5, 5, 3), "ACCENT", []) for sx in (-1, 1)]
            + [(rbox(sx * 50 - 5, 18, sx * 50 + 5, 38, 3), "ACCENT", []) for sx in (-1, 1)] + [(rbox(sx * 48 - 8, -85, sx * 48 + 8, -67, 3), "ACCENT", []) for sx in (-1, 1)]
            + [(rbox(-60, -99, -20, -90, 2), "OUTLINE", []), (rbox(20, -99, 60, -90, 2), "OUTLINE", []), (jaw_front(h - P.LIP, t), "OUTLINE", [])])


def sheet7():
    s = Sheet(7, N, "Cradle, ledge and top jaw", 1.5, "Cradle: aluminium plate and machined fork for prototypes. Pads and jaw faces: silicone, bonded.")
    LO, HI = P.JAW
    v = s.view(80, 140)
    v.geom(jaw_front(HI - P.LIP, 6), "PHANTOM"); v.geom(box(-10.6, 45, 10.6, 157), "PHANTOM"); v.geom(box(-7, 157, 7, 199), "PHANTOM")
    cradle_front(v, LO)
    v.line((0, -106), (0, 208), "CENTER"); v.line((-68, 0), (68, 0), "CENTER"); v.text(38, 0, "Wrist axis", 2.4, dy=1.2)
    v.dim((-60, -99), (60, -99), -9)
    v.dim((-55, 41), (55, 41), 9, text="110"); v.dim((-11, 45), (11, 45), 16, text="22 slot")
    v.dim((-60, -95), (-60, 0), -9, 90, "95 to ledge"); v.dim((-55, 0), (-55, 45), -14, 90, "45")
    v.dim((-28, 199), (28, 199), 5, text="56"); v.dim((-14, 190), (14, 190), -10, text="28 clear for camera")
    v.leader((26, 187), 16, -4, "Jaw at its\nhighest"); v.leader((22, -24), 32, 8, "Jaw at its\nlowest"); v.leader((26, -50), 29, 2, "Long pads: every\nphone rests here"); v.leader((50, 34), 12, 14, "Outer pads\nfor tablets")
    v.title(0, -129, "CRADLE FROM THE FRONT", "Ledge fixed, jaw slides")
    # side
    w = s.view(192, 140)
    T = lambda g: affinity.rotate(affinity.scale(g, 1, -1, origin=(0, 0)), 90, origin=(0, 0))      # up -> up, out -> right
    o = P.HEAD_OFF
    w.geom(T(jaw(HI, 6)), "PHANTOM"); [w.geom(T(g), "PHANTOM") for g in slides(HI, 6)]
    w.stack([(T(head((LO, 7.65))), "OUTLINE", []), (T(hull(circle(0, 0, 16), box(-15, 20, 15, o - 10))), "OUTLINE", [])]); [w.geom(T(p), "ACCENT") for p in pads()]
    for c in coils(): w.geom(T(c), "HIDDEN"); w.circ(T(c).centroid.x, T(c).centroid.y, 7.9, "HIDDEN")
    w.circ(0, 0, 4, mark=True); w.geom(T(rbox(-95, o, LO - 95, o + 7.65, 2)), "DEVICE")
    w.geom(T(rbox(-95, o, HI - 95, o + 6, 2)), "PHANTOM")
    w.dim((o, -90), (o + 15, -90), -16, text="15 max device"); w.dim((o + 15, -95), (o + 15, LO - 95), 9, 90, f"{LO:.0f} min"); w.dim((o + 15, -95), (o + 15, HI - 95), 20, 90, f"{HI:.0f} max")
    w.leader((o + 9, HI - 95 - 1), 30, -58, "Jaw face slopes 30 deg, so the\nspring's pull becomes grip\nfor any thickness")
    w.leader((o - 7.5, 80), -20, 12, "Outer channel\nslides in the slot"); w.leader((o - 7.5, 170), -20, 6, "Inner strip slides\nin the channel")
    w.leader((T(coils()[1]).centroid.x, T(coils()[1]).centroid.y), -24, -9, "Two springs, 6.6 N\neach, under a cover"); w.leader((o - 2.5, -20), -34, 26, "Pads stand\n5 proud")
    w.title(28, -129, "CRADLE FROM THE SIDE", "Small phone solid, 13-inch iPad dashed")
    s.ptable(258, 278, [38, 110], [["Choice", "Reason"], ["Jaw at the top", "With a ledge alone, the device came out in the simulation when"], ["", "bumped (70 deg and up) or pulled by its top edge (any angle)"],
        ["Spring, not a motor", "Follows any size by itself and grips with a flat battery"], ["Fixed ledge", "The charging gap stays put, and the weight never fights the springs"], [f"{P.JAW_FORCE:.0f} N of pull", "Holds a 10 N hand pull even with slippery faces (friction 0.2)"],
        ["30 deg face", "A 20 deg face slipped when pulled, a 40 deg one when bumped"], ["Two fingers", "Front camera stays clear in portrait and landscape"], ["Pads 5 proud", "Room for camera bumps. Measure on the real phone"], ["No side grips", "They would press the phone's side buttons"]], 2.3, 5)
    # section across the spine
    q = s.view(338, 128, 1.9)
    plate = box(-30, 0, 30, 5).difference(unary_union([box(-11, -1, 11, 6), box(-12.6, 1.6, 12.6, 3.4)]))
    chan = unary_union([box(-10.6, .2, 10.6, 4.8), box(-12.3, 1.8, 12.3, 3.2)]).difference(unary_union([box(-7.3, 1.2, 7.3, 3.9), box(-5, 3, 5, 6)]))
    strip = box(-7, 1.6, 7, 3.7)
    for g, a in ((plate, 45), (chan, 135), (strip, 45)): q.geom(g); q.hatch(g, a, .5)
    for sx in (-1, 1):
        q.geom(rbox(sx * 24 - 5, 5, sx * 24 + 5, 10, 1), "ACCENT"); c = box(sx * 26 - 2.5, -13, sx * 26 + 2.5, 0); q.geom(c); q.hatch(c, 135, .5)
    q.geom(box(-4.8, 1.25, 4.8, 1.55), "ACCENT"); q.geom(box(-36, 10, 36, 16), "DEVICE")
    q.dim((-11, 0), (11, 0), -9, text="22")
    q.leader((-24, 7), -4, 20, "Pad"); q.leader((-9.5, 2.4), 4, 24, "Outer channel"); q.leader((5, 2.6), 6, 19, "Inner strip"); q.leader((-3, 1.3), -26, -24, "Spring tapes"); q.leader((26, -8), 8, -4, "Fork")
    q.title(0, -26, "SECTION ACROSS THE SPINE", "Enlarged. Device back in blue")
    s.ptext(276, 78, "Fitting a device: put its top edge under the jaw, slide it up, then drop", 2.6); s.ptext(276, 73.5, "the lower edge behind the ledge. To remove it, lift and swing it out.", 2.6)
    s.ptext(276, 66, "Taller than 288 mm, such as a 14.6-inch tablet: use it sideways.", 2.6)
    return s, "Sheet 7 Cradle and latch"


def sheet8():
    s = Sheet(8, N, "Electrical block diagram", 1, "Block diagram only. The circuit schematic and board layout follow after the simulation phase.")
    v = s.view(0, 0)
    def b(x, y, w, h, t, sub="", layer="OUTLINE"):
        v.geom(rbox(x, y, x + w, y + h, 1.5), layer); lines = sub.split("\n") if sub else []
        v.text(x + w / 2, y + h - 5.5, t, 3, "B", "MIDDLE_CENTER")
        for i, l in enumerate(lines): v.text(x + w / 2, y + h - 10.5 - 4 * i, l, 2.3, align="MIDDLE_CENTER")
    def a(pts, lab="", at=None, layer="OUTLINE", both=False):
        v.m.add_lwpolyline(pts, dxfattribs={"layer": layer})
        for (p, q) in ([(pts[-2], pts[-1])] + ([(pts[1], pts[0])] if both else [])):
            an = math.atan2(q[1] - p[1], q[0] - p[0]); c = [q] + [(q[0] - 3 * math.cos(an + d), q[1] - 3 * math.sin(an + d)) for d in (.35, -.35)]
            h = v.m.add_hatch(color=30 if layer == "ACCENT" else 7, dxfattribs={"layer": layer}); h.paths.add_polyline_path(c, is_closed=True)
        if lab: v.text(*(at or ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2 + 1.5)), lab, 2.3, align="MIDDLE_CENTER")
    # power column
    b(20, 238, 48, 24, "USB-C socket", "5 V, up to 3 A\n5.1 k on CC1 and CC2"); b(20, 192, 48, 28, "Charger BQ25887", "Boosts 5 V to 8.4 V\nBalances both cells\n1 A charge"); b(20, 142, 48, 32, "Battery 2S 18650", "7.2 V, 3.35 Ah, 24 Wh\nProtection board\nTemperature sensor"); b(20, 96, 48, 28, "3.3 V buck supply", "Always on for the\ncontroller, switched\nfor the sensors")
    a([(44, 238), (44, 220)], layer="ACCENT"); a([(44, 192), (44, 174)], layer="ACCENT", both=True); a([(44, 142), (44, 124)], layer="ACCENT")
    # controller
    b(150, 100, 62, 120, "ESP32-S3-WROOM-1", "")
    for i, l in enumerate(["100 Hz control loop", "", "SPI bus: all sensors", "PWM x 6: motors", "ADC x 3: motor current", "ADC x 1: battery", "I2C: charger", "GPIO: dial, light", "Bluetooth: phone app", "", "Hardware watchdog:", "if the program stops,", "motors go off and", "the worms hold"]): v.text(181, 204 - 6.2 * i, l, 2.5, align="MIDDLE_CENTER")
    a([(68, 110), (150, 110)], "3.3 V", (109, 112.5), "ACCENT"); a([(68, 206), (150, 206)], "I2C: charge state", (109, 208.5), "THIN", True)
    a([(68, 158), (92, 158), (92, 232), (262, 232), (262, 220)], "Battery 6.0 to 8.4 V, 5 A fuse, switched off in sleep", (180, 234.5), "ACCENT")
    b(232, 192, 60, 28, "Motor drivers", "DRV8874 x 3\nCurrent limit 1.5 A each\nPWM capped at 6 V average"); b(330, 238, 66, 20, "Shoulder motor", "20D 156:1, 6 V"); b(330, 206, 66, 20, "Elbow motor", "20D 156:1, 6 V"); b(330, 174, 66, 20, "Wrist motor", "20D 63:1, 6 V")
    a([(212, 206), (232, 206)], "PWM", (222, 208.5), "THIN", True)
    for y in (248, 216, 184): a([(292, 206), (311, 206), (311, y), (330, y)], layer="ACCENT")
    b(232, 146, 60, 30, "Load cell converter", "ADS131M04, 24 bit\n4 inputs read at the\nsame instant"); b(330, 140, 66, 24, "Four load cells", "5 kg bar, one per foot\nExcited from 3.3 V")
    a([(330, 152), (311, 152), (311, 161), (292, 161)], layer="THIN"); a([(232, 161), (212, 161)], "SPI", (222, 163.5), "THIN")
    b(232, 104, 60, 30, "Joint angle sensors", "MA732 x 3\n0.7 deg accuracy at 25 C\n14 bit output"); a([(232, 119), (212, 119)], "SPI", (222, 121.5), "THIN")
    b(330, 100, 66, 28, "Motion sensors", "LSM6DSOX x 2\nOne in the base, one\nin the cradle"); a([(330, 106), (311, 106), (311, 97), (222, 97), (222, 108), (212, 108)], "SPI, and wake on touch", (272, 94.5), "THIN")
    b(150, 62, 62, 24, "Dial, button, status light", "Turn: angle. Press: hold still\nHold 2 s: off"); a([(181, 86), (181, 100)], layer="THIN", both=True)
    b(82, 62, 56, 24, "Phone or iPad app", "Optional: saved angles,\nupdates", "PHANTOM"); a([(138, 74), (144, 74), (144, 122), (150, 122)], layer="PHANTOM", both=True)
    s.ptable(20, 88, [50], [["Line colours"], ["Orange: power"], ["Thin black: signals"], ["Dashed orange: radio"]], 2.5, 5)
    s.ptable(232, 86, [52, 112], [["If this fails", "The stand does this"], ["Battery empty or removed", "Worms hold. Move joints by hand against the clutches"], ["Load cell or angle sensor", "Stops all motors, slow red light, stays usable by hand"], ["Motor stalls or finger trapped", "Current limit, stops within 0.1 s, backs off 3 deg"], ["Program crash", "Watchdog resets it with motors off"], ["Battery too hot or cold", "Charging stops below 0 C and above 45 C"]], 2.5, 5)
    return s, "Sheet 8 Electrical block diagram"


def dark(png, out):
    """Copy a sheet for dark screens: light and dark swap, hues stay, colours get lighter so thin lines still show."""
    from PIL import Image
    a = np.asarray(Image.open(png).convert("RGB")).astype(np.float32)
    hi, lo = a.max(2, keepdims=True), a.min(2, keepdims=True)
    b = a + 255 - hi - lo
    b += .45 * (hi - lo) / 255 * (255 - b)
    lo, hi = np.array([18, 20, 23]), np.array([236, 238, 241])         # #121417 behind near-white lines
    Image.fromarray(np.uint8(np.clip(lo + b / 255 * (hi - lo), 0, 255))).save(out, compress_level=9)


def render(sheets):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from ezdxf.addons.drawing import RenderContext, Frontend
    from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
    from ezdxf.addons.drawing.config import Configuration, ColorPolicy, BackgroundPolicy, LineweightPolicy
    from matplotlib.backends.backend_pdf import PdfPages
    cfg = Configuration(color_policy=ColorPolicy.COLOR, background_policy=BackgroundPolicy.WHITE, lineweight_policy=LineweightPolicy.ABSOLUTE, lineweight_scaling=1.0, min_lineweight=.35)
    with PdfPages(os.path.join(HERE, "Smart stand drawings.pdf")) as pdf:
        for s, name in sheets:
            fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4)); ax = fig.add_axes([0, 0, 1, 1])
            Frontend(RenderContext(s.doc), MatplotlibBackend(ax, adjust_figure=False), config=cfg).draw_layout(s.m)
            ax.set_xlim(0, s.W); ax.set_ylim(0, s.H); ax.set_aspect("equal"); ax.axis("off")
            pdf.savefig(fig)
            png = os.path.join(HERE, "Pictures", name + ".png")
            fig.savefig(png, dpi=130, pil_kwargs=dict(compress_level=9)); plt.close(fig)
            dark(png, os.path.join(HERE, "Pictures", "Dark", name + ".png"))


if __name__ == "__main__":
    pick = [int(a) for a in sys.argv[1:]] or range(1, N + 1)
    out = [globals()[f"sheet{i}"]() for i in pick]
    for d in ("DXF", os.path.join("Pictures", "Dark")):
        os.makedirs(os.path.join(HERE, d), exist_ok=True)
    for s, n in out:
        s.save(os.path.join(HERE, "DXF"), n)
    render(out)

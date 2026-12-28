"""Draws the still views in the README from the block model and the drawing dimensions:
the stand taken apart, the inside of the base, and the stand empty, with an iPad upright and with an iPad sideways.
Versions without labels go to 5 Product images/References, for use with the ChatGPT prompts.
Sizes come from the drawing sheets: 3 (base), 4 (plate), 5 (links), 6 (joint) and 7 (cradle).
Run:  python make_views.py     (needs what make_hero.py needs)
"""
import io, json, math, os
import numpy as np
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
from block_model import D, IPAD, K, P, parts

REF = os.path.join(HERE, "..", "..", "5 Product images", "References")
MOTOR_L = 43.0


class Scene:
    """A list of shapes to draw. Outlines are pushed out into solids, rods are cylinders lying along x."""

    def __init__(self):
        self.items = []

    def add(self, kind, g, start, depth, mat, at=(0, 0, 0), a=0):
        for p in getattr(g, "geoms", [g]):
            r = lambda c: [[round(x, 2), round(y, 2)] for x, y in list(c.coords)[:-1]]
            p = p.simplify(.03)
            self.items.append(dict(k=kind, o=r(p.exterior), h=[r(h) for h in p.interiors], s=start, d=depth, m=mat, at=[float(v) for v in at], a=float(a)))

    def rod(self, start, length, radius, mat, at, a=0, pitch=0):
        self.items.append(dict(k="rod", s=start, d=length, r=radius, m=mat, w=pitch, at=[float(v) for v in at], a=float(a)))

    def part(self, p, at, a, mat=None):
        """One part of the block model. The cradle plate also gets the slot that the jaw slides in."""
        level, kind, g, start, depth, m = p
        if level == 3 and m == "alu" and kind == "top":
            g = g.difference(D.box(-88, -11, 60, 11))
        self.add(kind, g, start, depth, mat or m, at, a)


def base_inside(s, lift, plate):
    """Everything under the cover, sheets 3 and 4."""
    holes = [D.circle(sx * 85, sy * 75, 5) for sx in (-1, 1) for sy in (-1, 1)]
    s.add("top", D.rbox(-97.5, -87.5, 97.5, 87.5, 22.5).difference(D.unary_union([D.rbox(72, -14, 110, 14, 3), *holes])), 6, 5, "steel", (0, 0, plate))
    for sx in (-1, 1):
        for sy in (-1, 1):
            bar = D.box(min(sx * 90, sx * 35), 12.5, max(sx * 90, sx * 35), 25.2)
            s.add("side", bar.difference(D.hull(D.circle(sx * 57, 18.9, 4), D.circle(sx * 69, 18.9, 4))), sy * 75 - 6.35, 12.7, "bar", (0, 0, lift))
            for x in (85, 40):
                s.add("top", D.circle(sx * x, sy * 75, 3.6), 25.2, 1.6, "pin", (0, 0, lift))
    for sy in (-1, 1):
        s.rod(-88, 65, 9.3, "cell", (0, sy * 47, 21 + lift))
    pcb = lambda g, z, h, m: s.add("top", g, z, h, m, (0, 0, lift))
    pcb(D.rbox(25, -60, 88, 60, 2), 16, 1.6, "pcb"); pcb(D.rbox(60, -9, 80, 9, .5), 17.6, 3, "shield")
    for y in (31, 40, 49):
        pcb(D.box(60, y - 3, 67, y + 3), 17.6, 1.5, "chip")
    for g in (D.box(30, 20, 40, 30), D.box(31, -31, 39, -23), D.box(52, -50, 60, -42)):
        pcb(g, 17.6, 1.5, "chip")
    pcb(D.box(66, -48, 79, -35), 17.6, 5, "dark")


def exploded():
    q = K.best_pose(IPAD, 70); q1, q2 = q["q1"], q["q2"]; j2, j3 = K.fk(q1, q2); up, out = K.frame(70)
    s = Scene(); add, rod = s.add, s.rod

    def shift(p, dx=0, dy=0, dz=0):
        return (p[0] + dx, dy, p[1] + dz)
    zero = np.zeros(2)
    PLATE, GUTS, COVER, PED, L1, L2 = 50, 105, 190, 262, 330, 392            # how far each layer is lifted, mm
    HEAD = np.array([75, 412]); TAB = HEAD + out * 215; JAW = HEAD + up * 48
    moved = {0: shift(zero, dz=PED), 1: shift(P.J1, dz=L1), 2: shift(j2, dz=L2, dx=12), 3: shift(j3, HEAD[0], 0, HEAD[1])}
    angle = {0: 0, 1: q1, 2: q2, 3: 110}
    jaw_g, u = [D.jaw(IPAD[1], IPAD[3])], IPAD[1] - P.LIP
    for part in parts():
        level, kind, g, start, depth, mat = part
        at = moved[level]
        if level == 0:
            if mat == "rubber": at = (0, 0, 0)
            elif mat == "base" and kind == "top":
                at = (0, 0, COVER)
            elif mat == "base": mat = "alu"
            elif mat == "alu": at = (0, 62, GUTS)                            # the dial, pulled out sideways
        if level == 3 and mat in ("device", "screen"):
            at = shift(j3, TAB[0], 0, TAB[1])
        elif level == 3 and kind == "side" and mat in ("alu", "alu2") and g.bounds[0] > P.CRADLE_TOP - 2:
            at = shift(j3, JAW[0], 0, JAW[1])
        if level < 3 and mat == "pin":
            continue
        s.part(part, at, angle[level], mat)
    add("top", D.box(100, -12, 100.8, 12), 16, 4, "led", (0, 0, COVER))
    base_inside(s, GUTS, PLATE)
    add("side", D.rbox(-3, 10, 17, 26, 1), 78, 9, "dark", (0, 32, GUTS))
    # ---- drives, sheets 5 and 6. y0 = middle of the wheel; gap spreads the clutch parts along the shaft
    def drive(at, a, off, side, mod, gap, spread_gear=0):
        teeth = 40; r = mod * teeth / 2
        ring = lambda ro, ri: D.circle(0, 0, ro).difference(D.circle(0, 0, ri))
        pts = [((r + (mod if k % 4 in (0, 1) else -1.1 * mod)) * math.cos(2 * math.pi * k / 160), (r + (mod if k % 4 in (0, 1) else -1.1 * mod)) * math.sin(2 * math.pi * k / 160)) for k in range(160)]
        k = r / 20
        stack = [("pin", ring(8, 4), 5), ("steel", ring(18 * k, 4), 4), ("dark", ring(18 * k, 10 * k), 1.5), ("bronze", D.Polygon(pts).difference(D.circle(0, 0, 5)), 10),
                 ("dark", ring(18 * k, 10 * k), 1.5), ("steel", ring(18 * k, 4), 3), ("pin", ring(10, 4.1), 1.5), ("pin", ring(10, 4.1), 1.5), ("steel", ring(9, 4), 5), ("dark", ring(7, 4), 3.5), ("pin", ring(8, 4), 5)]
        total = sum(w for *_, w in stack) + gap * (len(stack) - 1); y = -total / 2
        for m, g, w in stack:
            add("side", g, y, w, m, at, a)
            if m == "bronze": mid = y + w / 2
            y += w + gap
        add("side", D.circle(0, 0, 4), -total / 2 - 8, total + 16, "steel", at, a)
        slant = math.asin(off / (P.L1 if side > 0 else P.L2)) if side else 0
        d = np.array([-math.cos(slant), -side * math.sin(slant)]) if side else np.array([1.0, 0.0])
        n = np.array([-math.sin(slant), side * math.cos(slant)]) if side else np.array([0.0, -1.0])
        c, z = math.cos(math.radians(a)), math.sin(math.radians(a)); w0 = (off + spread_gear) * n
        pos = (at[0] + w0[0] * c - w0[1] * z, at[1] + mid, at[2] + w0[0] * z + w0[1] * c); ang = a + math.degrees(math.atan2(d[1], d[0]))
        rod(-16, 32, 6.3 * mod, "steel", pos, ang, math.pi * mod); rod(14, 8, 3, "pin", pos, ang); rod(20, MOTOR_L, 10, "motor", pos, ang)
        return pos
    y = 122
    sh = shift(P.J1, dz=PED, dy=y); el = shift(j2, dz=L1, dy=y + 48); wr = shift(j3, dz=L2, dx=12, dy=y)
    s_w = drive(sh, 0, 28, 0, 1.0, 0); e_w = drive(el, q1, 28, 1, 1.0, 7); drive(wr, q2, 23, -1, .8, 0)
    on = lambda base, along, off, y: (j3[0] + base[0] + up[0] * along + out[0] * off, y, j3[1] + base[1] + up[1] * along + out[1] * off)
    labels = [("l", 34, 92, 52, "iPad", on(TAB, 150, 40, -107)), ("r", 960, 92, 0, "Sprung top jaw", on(JAW, u + 6, 36, 28)), ("l", 34, 600, 148, "Open cradle", on(HEAD, -97, 40, -50)),
              ("r", 1010, 300, 0, "Bronze worm wheel", (el[0], el[1] - 14, el[2] + 20)), ("r", 1010, 548, 0, "Slip clutch", (el[0], el[1] + 14, el[2] - 14)),
              ("r", 1010, 806, 0, "Motor and worm", (s_w[0] - 6, s_w[1], s_w[2] - 6)), ("l", 34, 720, 136, "Base cover", (100, -50, COVER + 24)),
              ("l", 34, 860, 182, "Four load cells", (90, -75, GUTS + 18)), ("r", 1040, 950, 0, "Battery cells", (-60, 47, GUTS + 30)), ("l", 34, 985, 142, "Main board", (88, -30, GUTS + 17)),
              ("r", 1040, 1070, 0, "Tilt dial", (10, 162, GUTS + 14)), ("l", 34, 1110, 132, "Steel plate", (97, -55, PLATE + 8))]
    return dict(items=s.items, labels=labels, cam=[1250, 1130, -2050], look=[45, 395, 0], up=[0, 1, 0], size=[1280, 1240], floor=1)


def base():
    """The base from straight above with the cover's top cut away. The front is at the bottom of the picture."""
    s = Scene(); base_inside(s, 0, 0)
    s.add("top", D.rbox(-100, -90, 100, 90, 25).difference(D.unary_union([D.rbox(-97.5, -87.5, 97.5, 87.5, 22.5), D.box(-101, -25, -96, -15)])), 6, 25, "base")
    s.add("top", D.rbox(-3, 78, 17, 87, 1), 8, 18, "dark"); s.add("side", D.circle(7, 18, 3), 87, 4, "steel"); s.add("side", D.circle(10, 18, 13), 90.5, 10, "alu")
    s.add("top", D.rbox(-101, -25, -92, -15, 1), 14, 5, "shield")
    s.add("top", D.box(97.6, -12, 101, 12), 16, 16, "led")
    labels = [("r", 625, 46, 0, "USB-C port, at the back", (-97, -20, 19)), ("l", 34, 264, 158, "Battery cells", (-60, -56, 30)), ("r", 1060, 256, 0, "Load cell, one", (-62, 78, 25)), ("r", 1060, 288, 0, "in each corner", None),
              ("l", 34, 504, 130, "Steel plate", (0, -72, 11)), ("r", 1096, 552, 0, "Tilt dial", (10, 99, 18)), ("l", 34, 664, 136, "Main board", (40, -56, 18)),
              ("r", 1060, 768, 0, "Motor drivers", (64, 52, 19)), ("l", 250, 984, 166, "ESP32 module", (74, -7, 20)), ("r", 740, 984, 0, "Status light, at the front", (100, 6, 24))]
    return dict(items=s.items, labels=labels, cam=[4, 1822, 0], look=[4, 0, 0], up=[-1, 0, 0], size=[1280, 1020], floor=1, fov=8, dim=.42)


def standing(dev, tilt, device=True):
    s = Scene()
    if device:
        p = K.best_pose(dev, tilt); q = p["q1"], p["q2"]
    else:
        q = D.WAIT
    j2, j3 = K.fk(*q)
    place = {0: ((0, 0, 0), 0), 1: ((P.J1[0], 0, P.J1[1]), q[0]), 2: ((j2[0], 0, j2[1]), q[1]), 3: ((j3[0], 0, j3[1]), 180 - tilt)}
    for part in parts(dev):
        if device or part[5] not in ("device", "screen"):
            s.part(part, *place[part[0]])
    o = P.HEAD_OFF
    if not D.slides(dev[1], dev[3]):                         # jaw right down: the slide sits inside the cradle's slot
        s.add("top", D.box(-87, -10.6, 45, 10.6), -(o - 5.5), 4, "alu2", *place[3])
    s.add("top", D.box(100, -12, 100.8, 12), 16, 4, "led")
    return dict(items=s.items, labels=[], cam=[800, 400, -900], look=[12, 165, 0], up=[0, 1, 0], size=[760, 760], floor=.3)


VIEWS = {   # name: (scene, corner radius, name of the unlabelled copy for ChatGPT)
    "exploded": (exploded, 20, "N Exploded view"),
    "base": (base, 20, "O Inside the base, front at the bottom"),
    "stand-empty": (lambda: standing((0, P.JAW[0], 215.0, 6.1), 75, False), 16, "P Empty stand"),
    "stand-upright": (lambda: standing(IPAD, 70), 16, "Q iPad upright"),
    "stand-sideways": (lambda: standing(P.DEVICES["iPad Air 13 landscape"], 60), 16, "R iPad sideways"),
}


def main(route=None):
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for name, (make, radius, ref) in VIEWS.items():
            data = make(); w, h = data["size"]
            data["labels"] = [dict(side=a, x=x, y=y, w=t, t=words, p=p and [float(v) for v in p]) for a, x, y, t, words, p in data["labels"]]
            page = b.new_page(viewport=dict(width=w, height=h)); page.on("pageerror", lambda e: print("page error:", e))
            if route:
                route(page)
            page.add_init_script("window.DATA=" + json.dumps(data))
            page.goto("file://" + os.path.join(HERE, "views.html")); page.wait_for_function("window.ready", timeout=120000)
            page.screenshot(path=os.path.join(REF, ref + ".png")); page.evaluate("label()")
            img = Image.open(io.BytesIO(page.screenshot())).convert("RGB"); page.close()
            big = Image.new("L", (4 * w, 4 * h)); ImageDraw.Draw(big).rounded_rectangle((0, 0, 4 * w - 1, 4 * h - 1), 4 * radius, fill=255)
            img.putalpha(big.resize(img.size, Image.LANCZOS)); img.save(os.path.join(HERE, name + ".webp"), quality=84, method=6)
        b.close()


if __name__ == "__main__":
    main()

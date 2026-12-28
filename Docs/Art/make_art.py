"""Draws the README artwork, each in a dark and a light version: the banner, the key figure tiles
and animated replays of simulated tests. The replays draw the stand from the same shapes as the engineering
sheets and move it with recorded simulation data. The banner uses an AI-generated concept image.
Run:  python make_art.py     (needs numpy, mujoco, ezdxf, shapely, pillow)
"""
import base64, io, os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "..", d) for d in ("3 Drawings", "4 Simulation")]
import make_drawings as D
import params as P
import geometry as K
from run_tests import Run
from shapely import affinity

THEMES = {
    "dark": dict(bg="#121417", panel="#1E2229", line="#343B46", grid="#1D2127", ink="#F3F4F6", soft="#9CA3AF",
                 accent="#FF6B00", on="#3B82F6", off="#EA6100", base="#3A424E", arm="#AEB6C2", arm2="#8C95A3",
                 cradle="#6B7482", pad="#23282F", edge="#0C0E10", glass="#2F6FDE"),
    "light": dict(bg="#F6F7F9", panel="#FFFFFF", line="#CDD3DB", grid="#E9ECF0", ink="#16191D", soft="#59616D",
                  accent="#C2500A", on="#2563EB", off="#D95700", base="#3A424E", arm="#C6CCD5", arm2="#A7AFBB",
                  cradle="#828B98", pad="#23282F", edge="#2A3038", glass="#2F6FDE"),
}
FONT = "font-family:'Segoe UI',Inter,Helvetica,Arial,sans-serif"
CONCEPT = os.path.join(HERE, "..", "..", "5 Product images", "ChatGPT images", "01-main-front-right.png")
IPAD = P.DEVICES["iPad Air 13 portrait"]


# ---------- the stand as SVG. y points up inside these groups ----------
def path(shape, fill, edge, w=1.4):
    polys = getattr(shape, "geoms", [shape])
    d = "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in list(r.simplify(.08).coords)[:-1]) + "Z"
                for p in polys for r in (p.exterior, *p.interiors))
    return f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{w}" stroke-linejoin="round"/>'


def stand(c, tag, extra=""):
    """Side view with nested joints: the CSS classes {tag}1, {tag}2 and {tag}3 turn the shoulder, elbow and wrist."""
    m, h, w, t = IPAD
    flip = lambda s: affinity.scale(s, 1, -1, origin=(0, 0))
    p = lambda s, fill, w=1.4: path(s, fill, c["edge"], w)

    def chain(depth, inner):
        if depth == 3:
            inner = f'<g transform="translate({P.L2} 0)"><g class="{tag}3">{inner}</g></g>'
        if depth >= 2:
            inner = f'<g transform="translate({P.L1} 0)"><g class="{tag}2">{inner}</g></g>'
        return f'<g transform="translate({P.J1[0]:g} {P.J1[1]:g})"><g class="{tag}1">{inner}</g></g>'
    pin = f'<circle r="6" fill="{c["accent"]}" stroke="{c["edge"]}" stroke-width="1.2"/>'
    ipad = D.rbox(-P.LIP, P.HEAD_OFF, h - P.LIP, P.HEAD_OFF + t, 2.5)
    screen = D.box(-P.LIP + 6, P.HEAD_OFF + t - 1.6, h - P.LIP - 6, P.HEAD_OFF + t)
    out = [p(D.box(x - 8, 0, x + 8, 6), c["pad"]) for x in (-P.FOOT_X, P.FOOT_X)]
    out += [p(D.rbox(-100, 6, 100, P.BASE_H, 5), c["base"]), p(D.pedestal(), c["base"]),
            f'<rect x="60" y="18" width="26" height="3" rx="1.5" fill="{c["accent"]}"/>']
    out.append(chain(3, p(flip(ipad), "#15181C") + path(flip(screen), c["glass"], "none", 0)
                     + p(flip(D.head((h, t))), c["cradle"]) + "".join(p(flip(s), c["pad"], .8) for s in D.pads()) + extra))
    out.append(chain(1, p(D.LINK1["all"], c["arm2"]) + p(D.LINK1["fork"], c["arm2"], 1) + pin))
    out.append(chain(2, p(D.LINK2["all"], c["arm"]) + p(D.LINK2["fork"], c["arm"], 1) + pin))
    fork = D.hull(D.circle(0, 0, 16), D.box(-15, 20, 15, P.HEAD_OFF - 10))
    out.append(chain(3, p(flip(fork), c["cradle"]) + pin))
    return "".join(out)


def joints(q1, q2, tilt):
    return q1, q2 - q1, 180 - tilt - q2


def keys(name, times, values, fmt, total, still, ease="linear"):
    """A CSS animation through (time, value) pairs. still = the value shown when motion is turned off."""
    k = "".join(f"{100 * t / total:.2f}%{{transform:{fmt % v}}}" for t, v in zip(times, values))
    return (f"@keyframes k{name}{{{k}}}.{name}{{transform:{fmt % still};"
            f"animation:k{name} {total:g}s {ease} infinite}}")


REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def save(name, theme, w, h, label, css, body):
    with open(os.path.join(HERE, f"{name}-{theme}.svg"), "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
                f'aria-label="{label}"><title>{label}</title><style>text{{{FONT}}}{css}{REDUCED}</style>{body}</svg>\n')


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>'


def grid(w, h, c, step=40):
    d = "".join(f"M{x} 0V{h}" for x in range(step, w, step)) + "".join(f"M0 {y}H{w}" for y in range(step, h, step))
    return f'<rect width="{w}" height="{h}" rx="14" fill="{c["bg"]}"/><path d="{d}" stroke="{c["grid"]}" stroke-width="1"/>'


# ---------- banner: an AI-generated concept image with the title beside it ----------
def banner(theme, c):
    img = Image.open(CONCEPT).convert("RGB").resize((1200, 800), Image.LANCZOS)
    buf = io.BytesIO(); img.save(buf, "JPEG", quality=88)
    W, H, back = 1280, 600, "#0B0B0C"
    fade = "".join(f'<stop offset="{o}" stop-color="{back}" stop-opacity="{a}"/>' for o, a in ((0, 1), (.3, .35), (.5, 0)))
    body = (f'<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath><linearGradient id="f">{fade}</linearGradient></defs>'
            f'<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{back}"/>'
            f'<image x="390" y="0" width="900" height="600" href="data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}"/>'
            f'<rect x="388" y="0" width="900" height="{H}" fill="url(#f)"/>')
    body += f'<rect x="64" y="176" width="6" height="184" fill="#FF6B00"/>'
    body += text(96, 236, "SMART", 68, "#F3F4F6", 800, extra='letter-spacing="2"') + text(96, 310, "IPAD STAND", 68, "#F3F4F6", 800, extra='letter-spacing="2"')
    body += text(96, 356, "Set the angle. It finds its own balance.", 25, "#B6BCC6")
    x = 64
    for s, w in (("TESTED IN SIMULATION", 250), ("NOT BUILT YET", 172)):
        body += f'<rect x="{x}" y="406" width="{w}" height="38" rx="4" fill="#1E2229" stroke="#3A424E"/>'
        body += text(x + w / 2, 431, s, 16, "#F3F4F6", 600, "middle", 'letter-spacing="1"'); x += w + 12
    body += text(64, 566, "AI-generated image, for illustrative purposes only", 17, "#9CA3AF") + "</g>"
    save("banner", theme, W, H, "Smart iPad stand. Set the angle and it finds its own balance. Tested in simulation, not built yet. Concept image, AI-generated", "", body)


# ---------- key figures ----------
def tiles(theme, c):
    items = [("64 to 288", "mm", "device height, no setup"), ("20 to 100", "°", "screen angle"),
             ("0", "falls", "in 246 simulated test runs"), ("3.3", "kg", "with a steel base plate")]
    W, H, gap = 1280, 176, 14; widths = [342, 312, 316, 268]
    body, x = "", 0
    for (n, u, s), w in zip(items, widths):
        body += f'<rect x="{x + 1}" y="1" width="{w - 2}" height="{H - 2}" rx="10" fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
        body += f'<rect x="{x + 24}" y="28" width="34" height="5" fill="{c["accent"]}"/>'
        body += f'<text x="{x + 24}" y="94" font-size="48" font-weight="700" fill="{c["ink"]}">{n}<tspan font-size="{40 if u == "°" else 25}" fill="{c["soft"]}" dx="{0 if u == "°" else 8}">{u}</tspan></text>'
        body += text(x + 24, 138, s, 20.5, c["soft"]); x += w + gap
    save("figures", theme, W, H, "64 to 288 mm device height. 20 to 100 degree screen angle. 0 falls in 246 simulated test runs. 3.3 kg with a steel base plate", "", body)


# ---------- replay of one simulated test ----------
STEP, T_END = 0.25, 22.0


def record(adaptive):
    """The desk tips 12 degrees toward the user, waits, and returns. Same test as results/adapting.png."""
    r = Run("iPad Air 13 portrait", 70, adaptive); rows, t0 = [], r.now

    def keep(_=None):
        if r.now - t0 >= len(rows) * STEP - 1e-6:
            a = r.s.angles(0)
            rows.append((r.s.slope + r.s.base_pitch(), *joints(*a), r.s.screen()))
    r.wait(2, keep)
    for p, q in ((0, 12), (12, 0)):
        r.wait(4, lambda t: (r.s.set_slope(p + (q - p) * min(1, t / 4)), keep())); r.wait(6, keep)
    keep()
    return np.array(rows)


def replay(theme, c, runs):
    W, H, X0, X1, Y0, Y1 = 1280, 690, 110, 1236, 640, 500
    n = min(len(r) for r in runs.values()); T = np.arange(n) * STEP; total = T[-1]; pause = int(10 / STEP)
    px = lambda t: X0 + (X1 - X0) * t / total
    py = lambda a: Y0 - (Y0 - Y1) * (a - 66) / 20
    css, body = "", f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/><clipPath id="n"><rect width="150" height="46"/></clipPath>'
    for k, (name, title, sub) in enumerate((("off", "Adapting off", "The screen tips with the desk"), ("on", "Adapting on", "The arm moves, the screen comes back"))):
        r = runs[name][:n]; x = 20 + k * 625; col = c[name]
        css += keys(name + "s", T, -r[:, 0], "rotate(%.2fdeg)", total, -r[pause, 0])
        css += "".join(keys(f"{name}{j}", T, r[:, j], "rotate(%.2fdeg)", total, r[pause, j]) for j in (1, 2, 3))
        body += f'<rect x="{x}" y="20" width="615" height="432" rx="10" fill="{c["panel"]}" stroke="{c["line"]}"/>'
        body += f'<rect x="{x + 24}" y="44" width="30" height="4" fill="{col}"/>' + text(x + 24, 80, title, 27, c["ink"], 700) + text(x + 24, 108, sub, 19, c["soft"])
        body += (f'<g transform="translate({x + 300} 402) scale(.78 -.78)"><g class="{name}s">'
                 f'<rect x="-250" y="-12" width="500" height="12" rx="3" fill="{c["line"]}"/>{stand(c, name)}</g></g>')
        rows = "".join(f'<text x="150" y="{36 + 46 * i}" text-anchor="end" font-size="36" font-weight="700" fill="{c["ink"]}">{a:.0f}°</text>' for i, a in enumerate(r[:, 4]))
        css += (f"@keyframes n{name}{{from{{transform:translateY(0)}}to{{transform:translateY({-46 * (n - 1)}px)}}}}.n{name}{{transform:translateY({-46 * pause}px);"
                f"animation:n{name} {total:g}s steps({n - 1}) infinite}}")
        body += f'<g transform="translate({x + 441} 40)" clip-path="url(#n)"><g class="n{name}">{rows}</g></g>' + text(x + 591, 108, "screen angle", 19, c["soft"], anchor="end")
    for a in (70, 78, 86):
        body += f'<path d="M{X0} {py(a):.1f}H{X1}" stroke="{c["line"]}" stroke-width="1"/>' + text(X0 - 12, round(py(a) + 7), f"{a}°", 19, c["soft"], anchor="end")
    body += text(X1, Y1 - 16, "Screen angle above level", 19, c["soft"], anchor="end")
    for a, b, s in ((2, 6, "desk tips 12°"), (12, 16, "desk levels")):
        body += f'<rect x="{px(a):.0f}" y="{Y1 - 8}" width="{px(b) - px(a):.0f}" height="{Y0 - Y1 + 8}" fill="{c["line"]}" opacity=".35"/>' + text(round(px((a + b) / 2)), Y1 - 16, s, 19, c["soft"], anchor="middle")
    for name in ("off", "on"):
        r = runs[name][:n]
        body += f'<path d="M{"L".join(f"{px(t):.1f} {py(a):.1f}" for t, a in zip(T, r[:, 4]))}" fill="none" stroke="{c[name]}" stroke-width="3" stroke-linejoin="round"/>'
        css += (f"@keyframes d{name}{{" + "".join(f"{100 * t / total:.2f}%{{transform:translate({px(t):.1f}px,{py(a):.1f}px)}}" for t, a in zip(T, r[:, 4]))
                + f"}}.d{name}{{transform:translate({px(T[pause]):.1f}px,{py(r[pause, 4]):.1f}px);animation:d{name} {total:g}s linear infinite}}")
        body += f'<circle class="d{name}" r="7" fill="{c[name]}" stroke="{c["bg"]}" stroke-width="2"/>'
    body += text(round(px(8)), round(py(82) - 9), "Adapting off", 19, c["ink"], 600, "middle") + text(round(px(8)), round(py(71) - 11), "Adapting on", 19, c["ink"], 600, "middle")
    body += "".join(text(round(px(t)), Y0 + 32, f"{t} s", 19, c["soft"], anchor="middle") for t in (0, 5, 10, 15, 20))
    save("replay", theme, W, H, "Simulation replay. When the desk tips 12 degrees, the screen drifts to 82 degrees with adapting off, and comes back to about 70 degrees with adapting on", css, body)


# ---------- one test at a time: tap it, knock it, turn it, carry it ----------
FINE = 0.04


class Recorder:
    """Runs one scenario and keeps what is needed to draw it: base position, slope, joints, screen angle, pushes."""

    def __init__(self):
        self.r = Run("iPad Air 13 portrait", 70, True); self.rows, self.t0 = [], self.r.now
        self.p0 = self.r.s.d.xpos[self.r.s.base].copy()

    def keep(self):
        s = self.r.s
        if self.r.now - self.t0 >= len(self.rows) * FINE - 1e-6:
            n = s.push_dir(); push = [0.0, 0.0]
            for body, at, F in s.forces:
                if body == s.head:
                    push[0 if at[0] > 0 else 1] += float(np.dot(F, n))
            x = (s.d.xpos[s.base] - self.p0) * 1000
            self.rows.append((x[0], max(x[2], 0), -(s.slope + s.base_pitch()), *joints(*s.angles(0)), s.screen(), push[0], push[1], -s.slope))

    def wait(self, T, each=None):
        self.r.wait(T, lambda t: (each and each(t), self.keep()))

    def done(self):
        return np.array(self.rows)


def tap_it():
    k = Recorder(); r = k.r; k.wait(1)
    for i in range(6):
        k.wait(.7, lambda t: r.touch(3 if t < .13 else 0, "low" if i % 2 else "top", 0))
    k.wait(1.8)
    return k.done()


def knock_it():
    k = Recorder(); r = k.r; k.wait(1)
    hold = [(r.s.base, (x, 0, 0), (0, 0, -25)) for x in (-.06, .06)]
    k.wait(.5, lambda t: (r.touch(14 if t < .15 else 0), r.s.forces.extend(hold)))
    r.s.forces = []; k.wait(5.5)
    return k.done()


def turn_it():
    k = Recorder(); r = k.r; k.wait(1); a0 = r.s.screen()

    def turn(t):
        F = float(np.clip(6 * (a0 - 25 * min(1, t / 2) - r.s.screen()), -30, 30)); n = r.s.push_dir()
        r.s.forces = [(r.s.head, r.s.edge_point("top"), -F * n), (r.s.head, r.s.edge_point("low"), F * n)]
    k.wait(2.5, turn); r.touch(0); k.wait(4.5)
    return k.done()


def carry_it():
    """Lifted 80 mm, moved 150 mm, and set down on a surface that slopes 6 degrees."""
    k = Recorder(); r = k.r; s = r.s; k.wait(1)
    W = P.G * (P.M_STAND + r.dev[0]); p0 = s.d.xpos[s.base].copy()

    def hand(goal):
        R = s.d.xmat[s.base].reshape(3, 3); c = np.array([0, 0, .02])
        F = 400 * (goal - s.d.xpos[s.base]) - 60 * s.d.qvel[:3] + [0, 0, W]
        T = 25 * np.cross(R[:, 2], [0, 0, 1]) - 1.5 * R @ s.d.qvel[3:6]
        s.forces = [(s.base, c, F)]
        for ax in range(3):
            arm, f = np.zeros(3), np.zeros(3); arm[(ax + 1) % 3] = .05; f[(ax + 2) % 3] = T[ax] / .1
            s.forces += [(s.base, R.T @ arm, f), (s.base, -R.T @ arm, -f)]
    up, over = np.array([0, 0, .08]), np.array([.15, 0, 0])
    k.wait(1.2, lambda t: hand(p0 + up * min(1, t)))
    k.wait(1.6, lambda t: (s.set_slope(6 * min(1, t / 1.5)), hand(p0 + up + over * min(1, t / 1.5))))
    k.wait(1.2, lambda t: hand(p0 + over + up * (1 - t / 1.2)))
    s.forces = []; k.wait(5)
    return k.done()


def thin(T, v, tol):
    """Drop samples that a straight line between their neighbours already gives."""
    keep = [0]
    for i in range(1, len(T) - 1):
        a = keep[-1]; k = np.arange(a + 1, i + 1)
        line = v[a] + np.outer((T[k] - T[a]) / (T[i + 1] - T[a]), v[i + 1] - v[a])
        if np.abs(line - v[k]).max() > tol:
            keep.append(i)
    return keep + [len(T) - 1]


def move(name, T, v, fmt, still, tol):
    v = v.reshape(len(T), -1); k = thin(T, v, tol)
    return keys(name, T[k], [tuple(v[i]) for i in k], fmt, T[-1], tuple(v[still]))


def scene(name, theme, c, rows, big, line1, line2, marks, still_at, shift=0):
    W, H = 1280, 440; T = np.arange(len(rows)) * FINE; still = int(still_at / FINE)
    lo, hi = np.floor(rows[:, 6].min() / 10) * 10, np.ceil(rows[:, 6].max() / 10) * 10
    lo, hi = min(lo, 60), max(hi, 80); X0, X1, Y0, Y1 = 700, 1236, 380, 210
    px = lambda t: X0 + (X1 - X0) * t / T[-1]
    py = lambda a: Y0 - (Y0 - Y1) * (a - lo) / (hi - lo)
    css = move("sd", T, rows[:, 9], "rotate(%.2fdeg)", still, .05) + move("sp", T, rows[:, :2], "translate(%.1fpx,%.1fpx)", still, .4)
    css += move("sr", T, rows[:, 2] - rows[:, 9], "rotate(%.2fdeg)", still, .05)
    css += "".join(move(f"s{j}", T, rows[:, 2 + j], "rotate(%.2fdeg)", still, .08) for j in (1, 2, 3))
    pts = np.c_[px(T), py(rows[:, 6])]; css += move("dot", T, pts, "translate(%.1fpx,%.1fpx)", still, .5)
    arrows = ""
    for j, (tag, at) in enumerate((("top", IPAD[1] - P.LIP - 10), ("low", -P.LIP + 24))):
        on = rows[:, 7 + j] > .6
        if not on.any():
            continue
        t, show, k = T[-1], [], 0
        while k < len(on):                                   # each push shows its arrow for at least 0.25 s
            if on[k]:
                e = k
                while e < len(on) and on[e]:
                    e += 1
                a, b = T[k], max(T[min(e, len(T) - 1)], T[k] + .25); show.append((a, b)); k = max(e, int(b / FINE) + 1)
            else:
                k += 1
        kf = "0%{opacity:0}" + "".join(f"{100 * a / t - .01:.2f}%{{opacity:0}}{100 * a / t:.2f}%{{opacity:1}}{100 * b / t:.2f}%{{opacity:1}}{100 * b / t + .01:.2f}%{{opacity:0}}" for a, b in show) + "100%{opacity:0}"
        css += f"@keyframes o{tag}{{{kf}}}.o{tag}{{opacity:0;animation:o{tag} {t:g}s linear infinite}}"
        y = -(P.HEAD_OFF + 12)
        arrows += f'<path class="o{tag}" d="M{at} {y}l-13 -20h8v-44h10v44h8z" fill="{c["accent"]}"/>'
    body = f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/><rect x="20" y="20" width="600" height="{H - 40}" rx="10" fill="{c["panel"]}" stroke="{c["line"]}"/>'
    body += f'<clipPath id="p"><rect x="21" y="21" width="598" height="{H - 42}" rx="9"/></clipPath><g clip-path="url(#p)">'
    body += (f'<g transform="translate({300 + shift} 392) scale(.84 -.84)"><g class="sd"><rect x="{-300 - shift / .84:.0f}" y="-12" width="600" height="12" rx="3" fill="{c["line"]}"/>'
             f'<g class="sp"><g class="sr">{stand(c, "s", arrows)}</g></g></g></g></g>')
    body += text(700, 92, big, 60, c["ink"], 700) + text(700, 128, line1, 21, c["ink"], 600) + text(700, 156, line2, 19, c["soft"])
    for a in np.arange(lo, hi + 1, 10 if hi - lo <= 30 else 20):
        body += f'<path d="M{X0} {py(a):.1f}H{X1}" stroke="{c["line"]}"/>' + text(X0 - 10, round(py(a) + 6), f"{a:.0f}°", 17, c["soft"], anchor="end")
    for t, s in marks:
        body += f'<path d="M{px(t):.0f} {Y1 - 8}V{Y0}" stroke="{c["soft"]}" stroke-dasharray="3 4"/>' + text(round(px(t)) + 6, Y1 - 12, s, 17, c["soft"])
    k = thin(T, pts, .5)
    body += f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts[k])}" fill="none" stroke="{c["on"]}" stroke-width="3" stroke-linejoin="round"/>'
    body += f'<circle class="dot" r="7" fill="{c["on"]}" stroke="{c["bg"]}" stroke-width="2"/>' + text(X1, 408, f"screen angle over {T[-1]:.0f} seconds", 17, c["soft"], anchor="end")
    save(name, theme, W, H, f"Simulation replay. {big}. {line1}. {line2}", css, body)


if __name__ == "__main__":
    runs = {"on": record(True), "off": record(False)}
    tap, knock, turn, carry = tap_it(), knock_it(), turn_it(), carry_it()
    a = {k: v[:, 6] for k, v in dict(tap=tap, knock=knock, turn=turn, carry=carry).items()}
    err = lambda x: f"{abs(x[-1] - x[0]):.1f}°"
    print({k: (round(v[0], 1), round(v.min(), 1), round(v.max(), 1), round(v[-1], 1)) for k, v in a.items()})
    for name, c in THEMES.items():
        banner(name, c); tiles(name, c); replay(name, c, runs)
        scene("tap", name, c, tap, f"{np.abs(a['tap'] - a['tap'][0]).max():.1f}°", "is the most the screen moves", "Six 3 N taps. The motors stay off.", [(1, "tapping")], 2)
        scene("knock", name, c, knock, f"{np.abs(a['knock'] - a['knock'][0]).max():.0f}° and back", f"It returns to within {err(a['knock'])}", "A 14 N knock slips the clutches. The base is held.", [(1, "knock")], 1.4)
        scene("turn", name, c, turn, f"{a['turn'][0]:.0f}° to {a['turn'][-1]:.0f}°", "It keeps the angle set by hand", "A slow turn counts as a request, not a knock.", [(1, "hand turns it"), (3.5, "let go")], 3.4)
        scene("carry", name, c, carry, f"{err(a['carry'])} off", "after being moved to a 6° slope", "It holds still in the air and balances again on landing.", [(1, "lifted"), (5, "set down")], 2.4, shift=-70)

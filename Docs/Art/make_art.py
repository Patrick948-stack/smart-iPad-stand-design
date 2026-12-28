"""Draws the README artwork: the key figures, the step timeline, small previews of the drawing sheets
and animated replays of simulated tests. The replays draw the stand from the same shapes as the engineering
sheets and move it with recorded simulation data. One light gray set serves light and dark pages.
The banner is made by make_hero.py and the 3D model by block_model.py.
Run:  python make_art.py     (needs numpy, mujoco, ezdxf, shapely, pillow)
"""
import glob, os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "..", d) for d in ("3 Drawings", "4 Simulation")]
import make_drawings as D
import params as P
import geometry as K
from run_tests import Run
from shapely import affinity

C = dict(bg="#E4E6E9", panel="#F3F4F6", line="#CBCFD5", ink="#17191C", soft="#4B5158", accent="#5B626B", on="#2B5FC4", off="#7C838C",
         base="#3A3E44", arm="#D3D6DA", arm2="#B4B9BF", cradle="#8E959E", pad="#23262A", edge="#2A2E33", glass="#2B5FC4")
FONT = "font-family:'Segoe UI',Inter,Helvetica,Arial,sans-serif"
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


def save(name, w, h, label, css, body):
    with open(os.path.join(HERE, f"{name}.svg"), "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
                f'aria-label="{label}"><title>{label}</title><style>text{{{FONT}}}{css}{REDUCED}</style>{body}</svg>\n')


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>'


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


def replay(c, runs):
    W, H, X0, X1, Y0, Y1 = 880, 660, 66, 852, 600, 486
    n = min(len(r) for r in runs.values()); T = np.arange(n) * STEP; total = T[-1]; pause = int(10 / STEP)
    px = lambda t: X0 + (X1 - X0) * t / total
    py = lambda a: Y0 - (Y0 - Y1) * (a - 66) / 20
    css, body = "", f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/><clipPath id="n"><rect width="110" height="46"/></clipPath>'
    for k, (name, title, sub) in enumerate((("off", "Adapting off", "Tips with the desk"), ("on", "Adapting on", "Brings the screen back"))):
        r = runs[name][:n]; x = 14 + k * 430
        css += keys(name + "s", T, -r[:, 0], "rotate(%.2fdeg)", total, -r[pause, 0])
        css += "".join(keys(f"{name}{j}", T, r[:, j], "rotate(%.2fdeg)", total, r[pause, j]) for j in (1, 2, 3))
        body += f'<clipPath id="q{k}"><rect x="{x}" y="14" width="422" height="410" rx="9"/></clipPath><rect x="{x}" y="14" width="422" height="410" rx="9" fill="{c["panel"]}"/>'
        body += text(x + 20, 52, title, 25, c["ink"], 700) + text(x + 20, 80, sub, 19, c["soft"])
        body += (f'<g clip-path="url(#q{k})"><g transform="translate({x + 205} 382) scale(.72 -.72)"><g class="{name}s">'
                 f'<rect x="-400" y="-12" width="800" height="12" fill="{c["line"]}"/>{stand(c, name)}</g></g></g>')
        rows = "".join(f'<text x="110" y="{36 + 46 * i}" text-anchor="end" font-size="36" font-weight="700" fill="{c[name] if name == "on" else c["ink"]}">{a:.0f}°</text>' for i, a in enumerate(r[:, 4]))
        css += (f"@keyframes n{name}{{from{{transform:translateY(0)}}to{{transform:translateY({-46 * (n - 1)}px)}}}}.n{name}{{transform:translateY({-46 * pause}px);"
                f"animation:n{name} {total:g}s steps({n - 1}) infinite}}")
        body += f'<g transform="translate({x + 296} 20)" clip-path="url(#n)"><g class="n{name}">{rows}</g></g>'
    for a in (70, 78, 86):
        body += f'<path d="M{X0} {py(a):.1f}H{X1}" stroke="{c["line"]}"/>' + text(X0 - 10, round(py(a) + 6), f"{a}°", 18, c["soft"], anchor="end")
    for a, b, s in ((2, 6, "desk tips 12°"), (12, 16, "desk levels")):
        body += f'<rect x="{px(a):.0f}" y="{Y1 - 8}" width="{px(b) - px(a):.0f}" height="{Y0 - Y1 + 8}" fill="{c["line"]}" opacity=".55"/>' + text(round(px((a + b) / 2)), Y1 - 18, s, 18, c["soft"], anchor="middle")
    for name in ("off", "on"):
        r = runs[name][:n]; dash = ' stroke-dasharray="7 6"' if name == "off" else ""
        body += f'<path d="M{"L".join(f"{px(t):.1f} {py(a):.1f}" for t, a in zip(T, r[:, 4]))}" fill="none" stroke="{c[name]}" stroke-width="3.5" stroke-linejoin="round"{dash}/>'
        css += (f"@keyframes d{name}{{" + "".join(f"{100 * t / total:.2f}%{{transform:translate({px(t):.1f}px,{py(a):.1f}px)}}" for t, a in zip(T, r[:, 4]))
                + f"}}.d{name}{{transform:translate({px(T[pause]):.1f}px,{py(r[pause, 4]):.1f}px);animation:d{name} {total:g}s linear infinite}}")
        body += f'<circle class="d{name}" r="8" fill="{c[name]}" stroke="{c["bg"]}" stroke-width="2"/>'
    body += text(round(px(9)), round(py(82) + 26), "off", 19, c["ink"], 600, "middle", f'stroke="{c["bg"]}" stroke-width="8" paint-order="stroke"') + text(round(px(9)), round(py(71) - 12), "on", 19, c["on"], 600, "middle")
    body += "".join(text(round(px(t)), Y0 + 34, f"{t} s", 18, c["soft"], anchor="middle") for t in (0, 5, 10, 15, 20))
    save("replay", W, H, "Simulation replay. When the desk tips 12 degrees, the screen drifts to 82 degrees with adapting off, and comes back to about 70 degrees with adapting on", css, body)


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


def scene(name, c, rows, big, line1, line2, marks, still_at, shift=0):
    W, H = 880, 400; T = np.arange(len(rows)) * FINE; still = int(still_at / FINE)
    lo, hi = np.floor(rows[:, 6].min() / 10) * 10, np.ceil(rows[:, 6].max() / 10) * 10
    lo, hi = min(lo, 60), max(hi, 80); X0, X1, Y0, Y1 = 516, 852, 336, 206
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
    body = f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/><clipPath id="p"><rect x="14" y="14" width="430" height="{H - 28}" rx="9"/></clipPath><g clip-path="url(#p)">'
    body += (f'<rect x="14" y="14" width="430" height="{H - 28}" fill="{c["panel"]}"/><g transform="translate({216 + shift} 356) scale(.76 -.76)"><g class="sd"><rect x="-500" y="-12" width="1000" height="12" fill="{c["line"]}"/>'
             f'<g class="sp"><g class="sr">{stand(c, "s", arrows)}</g></g></g></g></g>')
    body += text(466, 74, big, 46, c["ink"], 700) + text(466, 108, line1, 20, c["ink"], 600) + "".join(text(466, 136 + 24 * i, l, 18, c["soft"]) for i, l in enumerate(line2))
    for a in np.arange(lo, hi + 1, 10 if hi - lo <= 20 else 20):
        body += f'<path d="M{X0} {py(a):.1f}H{X1}" stroke="{c["line"]}"/>' + text(X0 - 8, round(py(a) + 6), f"{a:.0f}°", 17, c["soft"], anchor="end")
    for t, s in marks:
        body += f'<path d="M{px(t):.0f} {Y1 - 24}V{Y0}" stroke="{c["soft"]}" stroke-dasharray="3 4"/>' + text(round(px(t)) + 6, Y1 - 11, s, 17, c["soft"])
    k = thin(T, pts, .5)
    body += f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts[k])}" fill="none" stroke="{c["on"]}" stroke-width="3.5" stroke-linejoin="round"/>'
    body += f'<circle class="dot" r="8" fill="{c["on"]}" stroke="{c["bg"]}" stroke-width="2"/>' + text(X1, 370, f"screen angle, {T[-1]:.0f} seconds", 17, c["soft"], anchor="end")
    save(name, W, H, f"Simulation replay. {big}. {line1}. {' '.join(line2)}", css, body)


# ---------- key figures, timeline, sheet previews ----------
def figures(c):
    items = [("64–288", "mm", "device height"), ("20–100°", "", "screen angle"), ("0", "falls", "246 simulated runs"), ("3.3", "kg", "stand, calculated")]
    body = f'<rect width="880" height="128" rx="14" fill="{c["bg"]}"/>'
    for i, (n, u, s) in enumerate(items):
        x = 30 + 215 * i
        body += (f'<path d="M{x - 18} 30V98" stroke="{c["line"]}" stroke-width="1.5"/>' if i else "")
        body += f'<text x="{x}" y="64" font-size="36" font-weight="700" letter-spacing="-1" fill="{c["ink"]}">{n}<tspan font-size="21" font-weight="400" letter-spacing="0" fill="{c["soft"]}" dx="6">{u}</tspan></text>' + text(x, 97, s, 19, c["soft"])
    save("figures", 880, 128, "64 to 288 mm device height. 20 to 100 degree screen angle. 0 falls in 246 simulated runs. 3.3 kg stand, calculated", "", body)


STEPS = ["Idea", "Drawings", "Control", "Simulation", "3D design", "Materials", "Learning", "Electronics", "Prototype"]
DONE = 4                                   # how many steps are finished. The one after them is shown as next


def timeline(c):
    x = lambda i: 56 + 96 * i
    y = 88
    css = ("@keyframes pulse{0%{transform:scale(1);opacity:.45}80%,100%{transform:scale(2.1);opacity:0}}"
           f".pulse{{transform-origin:{x(DONE)}px {y}px;opacity:0;animation:pulse 2.4s ease-out infinite}}")
    body = f'<rect width="880" height="164" rx="14" fill="{c["bg"]}"/><path d="M{x(DONE)} {y}H{x(len(STEPS) - 1)}" stroke="#B3B9C1" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
    body += f'<path d="M{x(0)} {y}H{x(DONE)}" stroke="{c["ink"]}" stroke-width="3"/>'
    body += text(x(0) - 19, 42, "Done", 19, c["soft"]) + text(x(DONE), 42, "Next", 19, c["on"], 700, "middle") + text(x(DONE + 1) - 19, 42, "Later", 19, c["soft"])
    for i, s in enumerate(STEPS):
        if i < DONE:
            body += f'<circle cx="{x(i)}" cy="{y}" r="19" fill="{c["ink"]}"/><path d="M{x(i) - 8} {y + 1}l6 6l11 -13" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            on = i == DONE
            body += (f'<circle class="pulse" cx="{x(i)}" cy="{y}" r="19" fill="{c["on"]}"/>' if on else "")
            body += f'<circle cx="{x(i)}" cy="{y}" r="19" fill="{c["on"] if on else c["bg"]}" stroke="{c["on"] if on else "#949BA5"}" stroke-width="2.5"/>' + text(x(i), y + 7, i + 1, 19, "#fff" if on else c["soft"], 700, "middle")
        body += text(x(i), y + 48, s, 17, c["ink"] if i <= DONE else c["soft"], 700 if i == DONE else 500, "middle")
    save("timeline", 880, 164, "Steps. Done: idea, drawings, control, simulation. Next: 3D design. Later: materials, learning, electronics, prototype", css, body)


def materials(c):
    """Bars for the first material comparison: mass of the two link housings, and flex at the screen."""
    import materials as M
    rows = M.compare(); y = lambda i: 112 + 50 * i
    body = f'<rect width="880" height="336" rx="14" fill="{c["bg"]}"/>' + text(250, 42, "Both arm links", 21, c["ink"], 700) + text(250, 68, "grams, lower is lighter", 18, c["soft"])
    body += text(570, 42, "Flex at the screen", 21, c["ink"], 700) + text(570, 68, "degrees, lower is steadier", 18, c["soft"])
    for i, (name, (m, f, _)) in enumerate(rows.items()):
        col = c["ink"] if i == 0 else "#949BA5"
        body += text(28, y(i) + 6, name, 19, c["ink"], 700 if i == 0 else 400)
        for x, v, k, s in ((250, m, 210 / 320, f"{m:.0f}"), (570, f, 210, f"{f:.2f}")):
            body += f'<rect x="{x}" y="{y(i) - 12}" width="{max(v * k, 3):.0f}" height="24" rx="3" fill="{col}"/>' + (text(round(x + v * k - 10), y(i) + 6, s, 19, "#17191C", 600, "end") if x > 500 and v > .5
                      else text(round(x + max(v * k, 3) + 9), y(i) + 6, s, 19, c["ink"], 600))
    body += f'<path d="M780 88V284" stroke="{c["on"]}" stroke-width="2" stroke-dasharray="5 5"/>' + text(780, 310, "1° accuracy target", 18, c["on"], 600, "middle")
    save("materials", 880, 336, "Mass of both arm links and flex at the screen. " + ". ".join(f"{n}: {m:.0f} grams, {f:.2f} degrees" for n, (m, f, _) in rows.items()), "", body)


def sheet_previews():
    for f in sorted(glob.glob(os.path.join(HERE, "..", "..", "3 Drawings", "Pictures", "Sheet *.png"))):
        img = Image.open(f).convert("RGB"); n = os.path.basename(f).split()[1]
        img.resize((680, round(680 * img.height / img.width)), Image.LANCZOS).save(os.path.join(HERE, f"sheet-{n}.webp"), quality=72, method=6)


if __name__ == "__main__":
    runs = {"on": record(True), "off": record(False)}
    tap, knock, turn, carry = tap_it(), knock_it(), turn_it(), carry_it()
    a = {k: v[:, 6] for k, v in dict(tap=tap, knock=knock, turn=turn, carry=carry).items()}
    err = lambda x: f"{abs(x[-1] - x[0]):.1f}°"
    print({k: (round(v[0], 1), round(v.min(), 1), round(v.max(), 1), round(v[-1], 1)) for k, v in a.items()})
    figures(C); timeline(C); materials(C); sheet_previews(); replay(C, runs)
    scene("tap", C, tap, f"{np.abs(a['tap'] - a['tap'][0]).max():.1f}°", "is the most the screen moves", ["Six 3 N taps. The motors stay off."], [(1, "tapping")], 2)
    scene("knock", C, knock, f"{np.abs(a['knock'] - a['knock'][0]).max():.0f}° and back", f"It returns to within {err(a['knock'])}", ["A 14 N knock slips the clutches.", "The base is held."], [(1, "knock")], 1.4)
    scene("turn", C, turn, f"{a['turn'][0]:.0f}° to {a['turn'][-1]:.0f}°", "It keeps the angle set by hand", ["A slow turn is a request, not a knock."], [(1, "turned"), (3.5, "let go")], 3.4)
    scene("carry", C, carry, f"{err(a['carry'])} off", "after being moved to a 6° slope", ["It holds still in the air and balances", "again on landing."], [(1, "lifted"), (5, "set down")], 2.4, shift=-50)

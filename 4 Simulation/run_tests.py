"""Simulated versions of the test plan. Run:  python run_tests.py   (about 2 minutes on 4 cores)
Each scenario runs for every device and several screen angles, with adapting on and off.
Writes results/sim_tests.json. Run make_figures.py afterwards to redraw results/adapting.png
"""
import json, math, os, sys
from multiprocessing import Pool
import numpy as np
import params as P
import geometry as K
from stand_sim import Stand
from controller import StandController

HERE = os.path.dirname(os.path.abspath(__file__))
TILTS = (20, 45, 70, 90, 100)


class Run:
    """One stand, one device, one controller, with a clock."""

    def __init__(self, name, tilt, adaptive=True, cg_offset=(0, 0), start=None, seed=0):
        self.dev = P.DEVICES[name]
        if start is None:
            s = K.best_pose(self.dev, 60)
            start = np.array([s["q1"], s["q2"], 60.0])
        self.s = Stand(self.dev, start, cg_offset, seed=seed)
        self.c = StandController(tilt, adaptive)
        self.now, self.trace, self.min_edge = 0.0, [], 1.0
        while self.now < 20 and self.c.mode != "WATCH":  # weigh and move into place
            self.wait(0.1)
        self.wait(1)
        self.settled = self.c.mode == "WATCH"
        self.min_edge, self.start, self.t0 = 1.0, self.s.screen(), self.now

    def wait(self, T, each=None):
        for i in range(int(round(T * 100))):
            if each:
                each(i / 100)
            v = self.c.step(self.now, self.s.foot_loads(), self.s.imu_slope(), self.s.angles())
            self.s.run(0.01, v)
            self.now += 0.01
            f = self.s.foot_loads(0); W = max(f.sum(), 1e-6)
            self.min_edge = min(self.min_edge, (f[0] + f[1]) / W, (f[2] + f[3]) / W, (f[0] + f[2]) / W, (f[1] + f[3]) / W)
            self.trace.append((self.now, self.s.screen(), self.s.base_lean(), self.s.slope))
            if self.s.fallen():
                return

    def touch(self, N, where="top", side=0.0):
        self.s.forces = [(self.s.head, self.s.edge_point(where, side), N * self.s.push_dir())] if N else []

    def result(self, **extra):
        return dict(fallen=bool(self.s.fallen()), lean=round(max(t[2] for t in self.trace), 1),
                    change=round(abs(self.s.screen() - self.start), 2), settled=self.settled,
                    min_edge=round(self.min_edge, 2), **extra)


# ---- scenarios ----
def taps(r):
    """Ten quick taps, 3 N each, at the top edge and corners (a normal tap averages about 0.5 N)."""
    peak = [0]
    for k in range(10):
        side = (-.9, 0, .9)[k % 3]
        def tap(t):
            r.touch(3 * math.sin(math.pi * t / .13) if t < .13 else 0, "top" if k % 2 else "low", side)
            peak[0] = max(peak[0], abs(r.s.screen() - r.start))
        r.wait(0.4, tap)
    moves = sum("move" in t or "put it back" in t for n, t in r.c.log if n > r.t0)
    r.wait(1)
    return r.result(peak=round(peak[0], 2), motor_moves=moves)


def press(r):
    """Firm 5 N press at the worst corner, held for 3 s."""
    for where in ("top", "low"):
        r.wait(3, lambda t: r.touch(5, where, .9)); r.touch(0)
        r.wait(6)
    return r.result()


def knock(r):
    """Something bumps the screen hard enough to slip a joint: 14 N for 0.15 s, with a hand on the base."""
    hold = [(r.s.base, (x, 0, 0), (0, 0, -25)) for x in (-.06, .06)]
    def hit(t):
        r.touch(14 if t < .15 else 0); r.s.forces += hold
    r.wait(0.5, hit); r.s.forces = []
    moved = abs(r.s.screen() - r.start)
    r.wait(6)
    return r.result(moved_by_knock=round(moved, 2))


def hand_set(r):
    """A hand slowly turns the screen about 15 degrees. That is a request, so the stand should keep it."""
    goal = r.start + (15 if r.start < 60 else -15)
    def turn(t):
        a = r.s.screen(); want = r.start + (goal - r.start) * min(1, t / 2)
        F = float(np.clip(6 * (want - a), -30, 30))
        e, c = r.s.edge_point("top"), r.s.edge_point("low")
        n = r.s.push_dir()                               # equal and opposite: a pure twist
        r.s.forces = [(r.s.head, e, -F * n), (r.s.head, c, F * n)]
    r.wait(2.5, turn); r.touch(0)
    set_to = r.s.screen()
    r.wait(6)
    return r.result(set_to=round(set_to, 1), kept_error=round(abs(r.s.screen() - set_to), 2))


def slope(r):
    """The table tips slowly to 12 degrees toward the user, then 12 away (a lap, a bed, a moving car)."""
    err = []
    for a, b in ((0, 12), (12, -12), (-12, 0)):
        T = abs(b - a) / 3
        r.wait(T, lambda t: r.s.set_slope(a + (b - a) * min(1, t / T)))
        r.wait(8); err.append(abs(r.s.screen() - r.start))
    return r.result(worst_angle_error=round(max(err), 2))


def nudge(r):
    """The base is shoved forward and back: 15 N for 0.2 s."""
    for sgn in (1, -1):
        r.wait(1.5, lambda t: r.s.forces.__setitem__(slice(None), [(r.s.base, (0, 0, .02), (sgn * 15, 0, 0))] if t < .2 else []))
    return r.result()


def carry(r):
    """Lifted 80 mm by the base, moved, and set down on a surface that slopes 6 degrees."""
    s = r.s; W = P.G * (P.M_STAND + r.dev[0]); p0 = s.d.xpos[s.base].copy()
    def hand(goal):
        x, v = s.d.xpos[s.base], s.d.cvel[s.base][3:]
        F = 400 * (goal - x) - 60 * s.d.qvel[:3] + [0, 0, W]
        R = s.d.xmat[s.base].reshape(3, 3); tilt = np.cross(R[:, 2], [0, 0, 1]); w = R @ s.d.qvel[3:6]
        T = 25 * tilt - 1.5 * w
        c = np.array([0, 0, .02])
        s.forces = [(s.base, c, F)]
        for ax in range(3):                              # turn the torque into force pairs
            arm = np.zeros(3); arm[(ax + 1) % 3] = .05; f = np.zeros(3); f[(ax + 2) % 3] = T[ax] / .1
            s.forces += [(s.base, R.T @ arm, f), (s.base, -R.T @ arm, -f)]
    up = np.array([0, 0, .08]); over = np.array([.15, 0, 0])
    r.wait(1.0, lambda t: hand(p0 + up * t))
    r.wait(1.0, lambda t: hand(p0 + up + over * t))
    r.s.set_slope(6)
    r.wait(1.2, lambda t: hand(p0 + over + up * (1 - t / 1.2)))
    s.forces = []
    r.wait(12)
    return r.result(steps=[t for _, t in r.c.log][-3:])


SCEN = dict(taps=taps, press=press, knock=knock, hand_set=hand_set, slope=slope, nudge=nudge, carry=carry)


def one(job):
    scen, name, tilt, adaptive = job
    r = Run(name, tilt, adaptive)
    return dict(test=scen, device=name, tilt=tilt, adaptive=adaptive, **SCEN[scen](r))


def limit(job):
    """How steep can the surface get before a firm 7.5 N press lifts a foot, adapting or not?"""
    name, tilt, adaptive = job
    out = {}
    for sgn in (1, -1):
        r = Run(name, tilt, adaptive); ok = 0
        for a in range(4, 29, 4):
            b = r.s.slope
            r.wait(2, lambda t: r.s.set_slope(b + (sgn * a - b) * min(1, t / 1.5)))
            while r.c.mode == "MOVE" and not r.s.fallen():
                r.wait(.2)
            r.wait(.6); m = dict(P=0)
            state = [getattr(r.s, k) for k in ("cmd",)]
            for where in ("top", "low"):
                r.s.forces = [(r.s.head, r.s.edge_point(where), 7.5 * r.s.push_dir())]
                r.s.run(.3); m["P"] = max(m["P"], r.s.base_lean()); r.s.forces = []; r.s.run(.3)
            if m["P"] > .5 or r.s.fallen():
                break
            ok = a
        out["toward" if sgn > 0 else "away"] = ok
    return dict(device=name, tilt=tilt, adaptive=adaptive, **out)


def shove(job):
    """A hard 0.15 s blow to the top of the screen, strongest clutch allowed. What force knocks the stand over?"""
    name, tilt = job
    for N in range(10, 101, 5):
        s = K.best_pose(P.DEVICES[name], tilt)
        st = Stand(P.DEVICES[name], (s["q1"], s["q2"], tilt), slip=P.SLIP * (1 + P.SLIP_TOL))
        st.forces = [(st.head, st.edge_point("top"), N * st.push_dir())]; st.run(.15); st.forces = []; st.run(1.5)
        if st.fallen():
            return dict(device=name, tilt=tilt, falls_at=N)
    return dict(device=name, tilt=tilt, falls_at=None)


def off_centre(job):
    """Device put on 25 mm off centre, and with a heavy keyboard-style load low down."""
    name, tilt, off = job
    r = Run(name, tilt, True, cg_offset=off)
    r.wait(4, lambda t: r.touch(5, "top", .9)); r.touch(0); r.wait(4)
    return dict(test="off centre", device=name, tilt=tilt, adaptive=True, offset=off, **r.result())


def careless(job):
    """What a person might do by hand: a random reachable pose, motors off, then one firm 7.5 N press."""
    name, tilt, seed = job
    rng = np.random.default_rng(seed)
    ps = list(K.poses(P.DEVICES[name], tilt)); s = ps[rng.integers(len(ps))]
    if s["cg"][0] < -P.FOOT_X or s["cg"][0] > P.FOOT_X:
        return dict(ok=False, device=name)
    st = Stand(P.DEVICES[name], (s["q1"], s["q2"], tilt))
    q = st.angles(0)
    ok = not st.fallen()
    for where in ("top", "low"):
        st.forces = [(st.head, st.edge_point(where), 7.5 * st.push_dir())]; st.run(1.0); st.forces = []; st.run(.5)
        ok &= st.base_lean() < 1 and not st.fallen() and np.max(abs(st.angles(0) - q)) < 5
    return dict(ok=bool(ok), device=name)


def chosen(job):
    name, tilt = job
    s = K.best_pose(P.DEVICES[name], tilt)
    st = Stand(P.DEVICES[name], (s["q1"], s["q2"], tilt))
    out = []
    for where in ("top", "low"):                         # slowly growing press until a foot lifts or a joint gives
        N = 0; q = st.angles(0)
        while N < 30 and st.base_lean() < .5 and np.max(abs(st.angles(0) - q)) < 5:
            N += .25; st.forces = [(st.head, st.edge_point(where), N * st.push_dir())]; st.run(.08)
        out.append((N, "foot lifts" if st.base_lean() >= .5 else "joint gives" if N < 30 else "holds"))
        st = Stand(P.DEVICES[name], (s["q1"], s["q2"], tilt))
    return dict(device=name, tilt=tilt, top=out[0], low=out[1], predicted=round(s["tip"], 1))


def main(only=None):
    """Runs everything, or just the named parts, and merges into results/sim_tests.json."""
    path = os.path.join(HERE, "results", "sim_tests.json")
    old = json.load(open(path)) if only and os.path.exists(path) else {}
    D, T = P.DEVICES, TILTS
    parts = {s: (one, [(s, d, t, a) for d in D for t in T for a in (True, False)]) for s in SCEN}
    parts["off_centre"] = (off_centre, [(d, t, o) for d in D for t in (20, 70, 100) for o in ((0, 25), (-40, 0))])
    parts["careless"] = (careless, [(d, t, 97 * i + t) for d in D for t in T for i in range(10)])
    parts["chosen"] = (chosen, [(d, t) for d in D for t in T])
    parts["shove"] = (shove, [(d, t) for d in D for t in T])
    parts["limit"] = (limit, [(d, t, a) for d in D for t in (45, 70, 90) for a in (True, False)])
    with Pool() as p:
        for k in only or parts:
            old[k] = p.map(parts[k][0], parts[k][1], 1)
            report(k, old[k])
            json.dump(old, open(path, "w"), indent=1, default=float)
    return old


def report(k, R):
    if k in SCEN:
        for a in (True, False):
            Q = [r for r in R if r["adaptive"] == a]
            keys = [x for x in Q[0] if x in ("peak", "motor_moves", "moved_by_knock", "worst_angle_error", "kept_error")]
            print(f"{k:9s} adapting={a!s:5s} fell {sum(r['fallen'] for r in Q)}/{len(Q)}  largest base lean {max(r['lean'] for r in Q)}"
                  f"  screen change {max(r['change'] for r in Q)}  least edge load {min(r['min_edge'] for r in Q)} ",
                  {x: float(max(r[x] for r in Q)) for x in keys}, flush=True)
    elif k == "careless":
        print(f"random poses that pass a firm press: {sum(r['ok'] for r in R)}/{len(R)}")
    else:
        print(k)
        for r in R:
            print("  ", {a: b for a, b in r.items() if a not in ("test", "adaptive", "settled")} | ({"adaptive": r["adaptive"]} if k == "limit" else {}))


if __name__ == "__main__":
    main(sys.argv[1:] or None)

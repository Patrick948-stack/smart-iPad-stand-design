"""Does the device need a grip at the top, or is the ledge enough?  Run:  python grip_test.py   (about a minute)
Here the device is loose in the cradle, held only by contact, friction and the jaw spring.
Compares four grips through the movements that the stand and its user cause.
Writes results/grip_tests.json
"""
import json, math, os
from multiprocessing import Pool
import mujoco
import numpy as np
import params as P

HERE = os.path.dirname(os.path.abspath(__file__))
MU = 0.4                    # silicone or rubber on glass and aluminium, assumed low (test T-13)
GRIPS = {                   # ledge lip height mm, jaw face slope deg, jaw spring N (None = no jaw)
    "Bottom ledge only": (5, None, None),
    "Bottom ledge, 12 mm lip": (12, None, None),
    "First latch, 10 deg face, 5 N": (5, 10, 5),
    "Chosen jaw": (5, P.JAW_SLOPE, P.JAW_FORCE),
}
LOADS = ["iPad Air 13 portrait", "iPad Air 13 landscape", "iPhone 13 mini landscape", "Tab S11 Ultra landscape", "Design payload 1.0 kg"]
TILTS = (20, 45, 60, 70, 75, 80, 90, 100)
DT = 0.0005


def xml(dev, grip):
    """Cradle axes: x = up the screen from the ledge, z = out of the screen from the pads.
    The cradle stays still and gravity moves instead, which is the same thing seen from the cradle."""
    m, h, w, t = dev; lip, face, force = grip; b = 0.001
    jaw = ""
    if face is not None:
        a = math.radians(face); L = 9.0       # half length of the sloped face
        cx, cz = L * -math.sin(a) + 2 * math.cos(a), L * math.cos(a) + 2 * math.sin(a)
        jaw = f"""<body name="jaw" pos="{h*b} 0 0"><joint name="slide" type="slide" axis="1 0 0" damping="4"/>
          <geom type="box" size=".002 .007 {L*b}" pos="{cx*b} .021 {cz*b}" euler="0 {-face} 0" mass=".015"/>
          <geom type="box" size=".002 .007 {L*b}" pos="{cx*b} -.021 {cz*b}" euler="0 {-face} 0" mass=".015"/></body>"""
    return f"""<mujoco><compiler angle="degree"/><option timestep="{DT}" integrator="implicitfast" cone="elliptic" impratio="10"/>
<default><geom friction="{MU} .002 .0001" solref=".003 1" condim="4"/></default><worldbody>
<body name="cradle">
 <geom type="box" size=".045 .005 .0025" pos=".055 .024 -.0025"/><geom type="box" size=".045 .005 .0025" pos=".055 -.024 -.0025"/>
 <geom type="box" size=".010 .005 .0025" pos=".123 .050 -.0025"/><geom type="box" size=".010 .005 .0025" pos=".123 -.050 -.0025"/>
 <geom type="box" size=".002 .020 .012" pos="-.002 .040 .007"/><geom type="box" size=".002 .020 .012" pos="-.002 -.040 .007"/>
 <geom type="box" size="{(lip+4)/2*b} .020 .002" pos="{(lip-4)/2*b} .040 .017"/><geom type="box" size="{(lip+4)/2*b} .020 .002" pos="{(lip-4)/2*b} -.040 .017"/>
</body>
{jaw}
<body name="dev" pos="{h/2*b} 0 {t/2*b}"><freejoint/><geom name="dev" type="box" size="{h/2*b} {w/2*b} {t/2*b}" mass="{m}"/></body>
</worldbody></mujoco>"""


def motion(case, t, tilt):
    """Base position (m) along the desk and up, and extra tilt (deg)."""
    s = lambda f: math.sin(2 * math.pi * f * t)
    if case == "jolt":                        # the stand is bumped or slid and stopped: 0.3 g each way, 0.12 s
        A = .3 * 9.81
        def dbl(u, T):                        # position after a push of +A for T, then -A for T
            u = max(u, 0)
            return .5 * A * u * u if u < T else .5 * A * T * T + A * T * (u - T) - .5 * A * (u - T)**2 if u < 2 * T else A * T * T
        return dbl(t - .3, .12) - 2 * dbl(t - 1.0, .12) + dbl(t - 1.7, .12), 0, 0
    if case == "carry":                       # walking with it: sway, bounce and a hand that tips it 15 deg
        k = min(t / .4, 1)
        return .012 * s(2) * k, .010 * s(2.3) * k, 15 * s(.6) * k
    return 0, 0, 0


def run(job):
    grip, load, tilt, case = job
    dev = P.DEVICES[load]; g = GRIPS[grip]; m, h, w, t = dev
    mj = mujoco.MjModel.from_xml_string(xml(dev, g)); d = mujoco.MjData(mj)
    did = mj.body("dev").id
    has = g[1] is not None
    if has:
        jid = mj.joint("slide").id; dof = mj.jnt_dofadr[jid]
    worst = 0.0
    def frame(tt):                            # axes of the cradle in the world, and where the device is
        x, z, da = motion(case, tt, tilt); a = math.radians(tilt + da); b = math.radians(da)
        up = np.array([-math.cos(a), 0, math.sin(a)]); out = np.array([math.sin(a), 0, math.cos(a)])
        c = np.array([x, 0, z]) + .22 * np.array([-math.sin(b), 0, math.cos(b)])     # the hand turns it about the base
        return c, np.column_stack([up, np.cross(out, up), out])
    T = dict(still=1.5, jolt=2.6, carry=4.0, pull=2.0)[case]
    for i in range(1, int(T / DT)):
        tt = i * DT; c, R = frame(tt); e = .002
        acc = (frame(tt + e)[0] - 2 * c + frame(tt - e)[0]) / e**2
        mj.opt.gravity[:] = R.T @ (np.array([0, 0, -P.G]) - acc)
        d.qfrc_applied[:] = 0
        if has:
            d.qfrc_applied[dof] = -g[2]
        if case == "pull" and tt > .3:        # a hand turns the screen by pulling its top edge: up to 10 N
            F = 10 * min((tt - .3) / .8, 1)
            Rd = d.xmat[did].reshape(3, 3); pt = d.xpos[did] + Rd @ np.array([h / 2 - 5, 0, t / 2]) / 1000
            mujoco.mj_applyFT(mj, d, [0, 0, F], np.zeros(3), pt, did, d.qfrc_applied)
        mujoco.mj_step(mj, d)
        if i % 20 == 0:
            r = d.xpos[did] * 1000
            for e in (-1, 1):                 # how far either end has left its place, mm
                c = r + d.xmat[did].reshape(3, 3)[:, 0] * e * h / 2
                worst = max(worst, abs(c[2] - t / 2), abs(c[0] - (h / 2 + e * h / 2)))
            if worst > 60:
                break
    return dict(grip=grip, load=load, tilt=tilt, case=case, moved_mm=round(float(worst), 1), out=bool(worst > 20))


def main():
    jobs = [(g, l, t, c) for g in GRIPS for l in LOADS for t in TILTS for c in ("still", "jolt", "carry", "pull")]
    with Pool() as p:
        R = p.map(run, jobs, 4)
    json.dump(R, open(os.path.join(HERE, "results", "grip_tests.json"), "w"), indent=1)
    for g in GRIPS:
        print(g)
        for c in ("still", "jolt", "carry", "pull"):
            Q = [r for r in R if r["grip"] == g and r["case"] == c]
            lost = sorted({r["tilt"] for r in Q if r["out"]})
            print(f"  {c:6s} device lost {sum(r['out'] for r in Q):2d}/{len(Q)}  at screen angles {lost}  most movement while held {max([r['moved_mm'] for r in Q if not r['out']], default=None)} mm")


if __name__ == "__main__":
    main()

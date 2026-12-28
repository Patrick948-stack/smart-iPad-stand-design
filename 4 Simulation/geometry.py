"""Side-view geometry: where everything is, and how hard it is to tip over."""
import math
import numpy as np
import params as P


def frame(tilt):
    t = math.radians(tilt)
    return (np.array([-math.cos(t), math.sin(t)]),   # up the screen
            np.array([math.sin(t), math.cos(t)]))    # out of the screen, toward the user


def fk(q1, q2):
    a, b = math.radians(q1), math.radians(q2)
    j2 = P.J1 + P.L1 * np.array([math.cos(a), math.sin(a)])
    return j2, j2 + P.L2 * np.array([math.cos(b), math.sin(b)])


def ik(j3):
    """Absolute link angles (q1, q2) that put the wrist at j3. Zero, one or two answers."""
    d = j3 - P.J1
    r = np.hypot(*d)
    if not abs(P.L1 - P.L2) + 0.5 < r < P.L1 + P.L2 - 0.5:
        return []
    a = math.atan2(d[1], d[0])
    b = math.acos((P.L1**2 + r**2 - P.L2**2) / (2 * P.L1 * r))
    out = []
    for s in (1, -1):
        q1 = math.degrees(a + s * b)
        j2, _ = fk(q1, 0)
        q2 = math.degrees(math.atan2(j3[1] - j2[1], j3[0] - j2[0]))
        rel = (q2 - q1 + 180) % 360 - 180
        if P.Q1_LIM[0] <= q1 <= P.Q1_LIM[1] and P.QREL_LIM[0] <= rel <= P.QREL_LIM[1] and j2[1] > 70:
            out.append((q1, q1 + rel))
    return out


def clear(tilt, j2, j3, h, t):
    """True if the device and cradle miss the base, the shoulder and the links."""
    up, out = frame(tilt)
    back = P.PAD + P.PLATE
    top = max(h - P.LIP, P.CRADLE_TOP)                   # a small phone ends below the top of the cradle
    ends = [j3 + up * s + out * (P.HEAD_OFF + o) for s in (-P.LIP - 6, top) for o in (-back, t + 6)]
    ends += [j3 + up * s + out * (P.HEAD_OFF - back - P.COIL[2]) for s in P.COIL[:2]]
    for e in ends:
        over = abs(e[0]) < P.BASE_D / 2 + 5
        if e[1] < (62 if -95 < e[0] < 15 else 50 if over else 12):
            return False
    if j3[1] < 62:
        return False
    q1 = math.degrees(math.atan2(*(j2 - P.J1)[::-1]))
    q2 = math.degrees(math.atan2(*(j3 - j2)[::-1]))
    if not P.QWRIST_LIM[0] <= 180 - tilt - q2 <= P.QWRIST_LIM[1]:
        return False

    def gap(p):     # distance from a point to the back of the device, + = behind it
        s = (p - j3) @ up
        if s < -P.LIP - 10 or s > top + 5:
            return 1e3
        return P.HEAD_OFF - back - (p - j3) @ out
    if gap(P.J1) < 32 or gap(j2) < 32:
        return False
    # corners of the motor bays (sheet 5), which stick out beyond the joints
    def local(p, deg, x, y):
        a = math.radians(deg)
        return p + np.array([x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)])
    if any(gap(local(P.J1, q1, x, y)) < 3 for x, y in ((166, 43), (177, 32), (100, 36))):
        return False
    corner = local(j2, q2, 146, -38)
    if corner[1] < (60 if corner[0] < 28 else 37):
        return False
    return all(gap(P.J1 + f * (j2 - P.J1)) > 26 for f in (.25, .5, .75))


def state(dev, tilt, q1, q2, slope=0.0, cg_s=None):
    """Loads and tipping margins for one pose.

    dev   = (mass, height, width, thickness)
    slope = table slope in degrees, + = front edge lower
    cg_s  = device centre of gravity above the ledge, mm (default: half its height)
    """
    m, h, _, t = dev
    cg_s = h / 2 if cg_s is None else cg_s
    up, out = frame(tilt)
    j2, j3 = fk(q1, q2)
    parts = [(P.M_BASE, P.BASE_CG), (P.M_L1, P.J1 + .55 * (j2 - P.J1)), (P.M_L2, j2 + .55 * (j3 - j2)),
             (P.M_HEAD, j3 + up * -10 + out * 18), (m, j3 + up * (cg_s - P.LIP) + out * (P.HEAD_OFF + t / 2))]
    M = sum(w for w, _ in parts)
    cg = sum(w * p for w, p in parts) / M
    top = j3 + up * (h - P.LIP) + out * (P.HEAD_OFF + t)
    low = j3 - up * (P.LIP - 5) + out * (P.HEAD_OFF + t)
    s = math.radians(slope)
    g = P.G * np.array([math.sin(s), -math.cos(s)])

    def moment(joint, items):          # + = turns toward the user
        return sum(w * ((p[1] - joint[1]) * g[0] - (p[0] - joint[0]) * g[1]) for w, p in items) / 1000
    grav = np.array([moment(P.J1, parts[1:]), moment(j2, parts[2:]), moment(j3, parts[3:])])

    F = -out
    def push(point, at):               # moment of 1 N of touch, same sign as above
        r = at - point
        return (r[1] * F[0] - r[0] * F[1]) / 1000
    touch = {k: P.TOUCH * np.array([push(j, e) for j in (P.J1, j2, j3)]) for k, e in (("top", top), ("low", low))}

    # Tipping: a foot pair lifts when touch moment about the other pair beats gravity's.
    tip = []
    for edge in (top, low):
        for fx, sign in ((-P.FOOT_X, -1), (P.FOOT_X, 1)):
            pivot = np.array([fx, 0.0])
            hold = -sign * moment(pivot, parts)          # + = gravity keeps it down
            over = sign * push(pivot, edge)
            tip.append(hold / over if over > 1e-9 else np.inf)
            if hold <= 0:
                tip[-1] = 0.0
    cop = cg[0] + cg[1] * math.tan(s)
    ang = math.degrees(math.atan2(P.FOOT_X - abs(cop), cg[1]))
    return dict(cg=cg, M=M, cop=cop, j2=j2, j3=j3, top=top, low=low, grav=grav, touch=touch, tip=min(tip),
                tip_parts=tip, slope_margin=ang, q1=q1, q2=q2, tilt=tilt, centre=j3 + up * (h / 2 - P.LIP) + out * P.HEAD_OFF)


def poses(dev, tilt, slope=0.0, cg_s=None, step=8.0, room=None):
    """Every pose the arm can take at this screen angle, on a grid of wrist positions.
    room = (height, thickness) to keep clear, if not the device's own."""
    h, t = room or (dev[1], dev[3])
    for x in np.arange(-150, 171, step):
        for z in np.arange(64, 341, step):
            j3 = np.array([x, z])
            for q1, q2 in ik(j3):
                j2, _ = fk(q1, q2)
                if clear(tilt, j2, j3, h, t):
                    yield state(dev, tilt, q1, q2, slope, cg_s)


HOLD_LIM = P.SLIP * (1 - P.SLIP_TOL) / 1.1       # weakest clutch, less 10 percent


def holds(s):
    """True if the weakest clutch we could build still holds this pose under a firm press."""
    worst = np.maximum(abs(s["grav"]), np.maximum(abs(s["grav"] + s["touch"]["top"]), abs(s["grav"] + s["touch"]["low"])))
    return bool(np.all(worst <= HOLD_LIM))


def steady(s):
    """The rule every resting pose must meet: 1.5 x a firm press, 10 degrees of slope, no clutch slip."""
    return s["tip"] >= P.TOUCH * P.TOUCH_FACTOR and s["slope_margin"] >= 10 and holds(s)


def score(s):
    """Stability score in newtons of touch. 10 degrees of slope counts the same as 7.5 N."""
    return min(s["tip"], s["slope_margin"] * 0.75) - (0 if holds(s) else 6)


def best_pose(dev, tilt, slope=0.0, cg_s=None, near=None, step=8.0, height=None, bias=0.0, room=None):
    """The stand's job. The user picks the tilt; pick the steadiest reachable pose.
    near   = current (q1, q2): prefer short moves once a pose is steady enough
    height = optional screen-centre height the user asked for
    bias   = shift of the load centre caused by something leaning on the stand, mm, to counteract
    """
    best = None
    for s in poses(dev, tilt, slope, cg_s, step, room):
        v = min(score(s), 12.0) - 0.3 * abs(s["grav"][0]) / HOLD_LIM[0]
        if bias:
            v -= 0.15 * abs(s["cop"] + bias)
        if near is not None:
            v -= 0.010 * (abs(s["q1"] - near[0]) + abs(s["q2"] - near[1]))
        if height is not None:
            v -= 0.05 * abs(s["centre"][1] - height)
        if best is None or v > best[0]:
            best = (v, s)
    return best and best[1]

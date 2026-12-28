"""The stand's control program, written as plain logic so it can be ported to the ESP32-S3.

It sees only what the real stand can measure: four foot loads, the slope of the base,
and the three joint angles. It outputs a speed for each joint motor.

Three layers keep the device safe:
  1. The pose itself. Every resting pose survives a firm press with the motors off.
  2. Watching. Small changes are ignored if harmless and undone if not.
  3. Re-planning. If the load, the slope or the wanted angle changes, a new steady pose is found.
"""
import numpy as np
import params as P
import geometry as K

EMPTY, WEIGH, MOVE, WATCH, CARRIED = "EMPTY", "WEIGH", "MOVE", "WATCH", "CARRIED"
SEAT_TILT = 60.0           # angle at which the stand waits for a device
ROOM = (P.JAW[1], 15.0)    # nobody tells the stand what it holds, so it keeps clear as if for the biggest device
THICK = 8.0                # typical thickness, mm. Being wrong by a few mm hardly moves the balance point


class StandController:
    def __init__(self, user_tilt=70.0, adaptive=True, dt=0.01):
        self.user_tilt = user_tilt                 # what the person asked for, relative to level ground
        self.adaptive, self.dt = adaptive, dt
        self.mode, self.timer = WEIGH, 0.0
        self.m, self.cg_s = None, None
        self.target = None                         # (q1, q2 absolute, tilt relative to base)
        self.route = []
        self.f = None                              # filtered foot loads
        self.slope = self.plan_slope = 0.0
        self.t_quiet = self.t_shift = self.t_slip = self.t_slope = self.t_air = 0.0
        self.braced = False
        self.t_touch = self.last_touch = 0.0       # how long the present / latest contact lasted
        self.log = []

    # ---- helpers ----
    def note(self, now, text):
        self.log.append((round(now, 2), text))

    def device(self):
        """What the stand believes it holds. Tablets and phones balance near their middle, so height = 2 x centre."""
        return (self.m, 2 * self.cg_s, 0.0, THICK)

    def model(self, q, slope):
        return K.state(self.device(), q[2], q[0], q[1], slope, self.cg_s)

    def weigh(self, W, cop, q):
        """Mass from the total load; centre of gravity along the device from the balance point."""
        self.m = max(W / P.G - P.M_STAND, 0.02)
        self.cg_s = 100.0
        a = self.model(q, self.slope)["cop"]
        self.cg_s += 10
        slope = (self.model(q, self.slope)["cop"] - a) / 10
        self.cg_s -= 10
        if abs(slope) > 0.02:
            self.cg_s = float(np.clip(100.0 + (cop - a) / slope, P.JAW[0] / 2, P.JAW[1] / 2))

    def plan(self, now, q, why, bias=0.0):
        tilt = float(np.clip(self.user_tilt - self.slope, *P.TILT_LIM))
        s = K.best_pose(self.device(), tilt, self.slope, self.cg_s, near=q[:2], bias=bias, room=ROOM)
        if s is None:
            self.note(now, f"no steady pose at {tilt:.0f} deg, staying put")
            return
        goal = np.array([s["q1"], s["q2"], tilt])
        self.route = self.safe_route(q, goal)
        self.target, self.plan_slope, self.mode = goal, self.slope, MOVE
        self.note(now, f"{why}: move to shoulder {goal[0]:.0f}, elbow {goal[1]:.0f}, screen {goal[2]:.0f}")

    def safe_route(self, a, b):
        """Straight joint move if every step on the way is safe, else through the best middle pose."""
        def worst(p, q):
            low = np.inf
            for f in np.linspace(0, 1, 9):
                g = p + f * (q - p)
                if 0 < f and not K.clear(g[2], *K.fk(g[0], g[1]), *ROOM):
                    return -1.0                              # parts would touch on the way
                low = min(low, self.model(g, self.slope)["tip"])
            return low
        if worst(a, b) >= P.TOUCH:
            return [b]
        mids = [np.array([q1, q2, .5 * (a[2] + b[2])]) for q1 in range(60, 131, 14) for q2 in range(-50, 51, 20)]
        mids = [m for m in mids if K.clear(m[2], *K.fk(m[0], m[1]), *ROOM)] or [b]
        mid = max(mids, key=lambda m: min(worst(a, m), worst(m, b)))
        return [mid, b]

    # ---- one control step, 100 times a second ----
    def step(self, now, feet, slope, q):
        dt = self.dt
        feet = np.asarray(feet, float)
        self.f = feet if self.f is None else self.f + dt / 0.15 * (feet - self.f)
        self.slope += dt / 0.25 * (slope - self.slope)
        W = max(self.f.sum(), 1e-6)
        front = (self.f[0] + self.f[1]) / W                 # share of the load on the front feet
        cop = P.FOOT_X * (2 * front - 1)
        stop = np.zeros(3)

        # picked up: hold still so nothing pinches a hand, then settle again after landing
        known = P.G * (P.M_STAND + (self.m or 0))
        if W < 0.5 * known:
            if self.mode != CARRIED:
                self.note(now, "lifted: joints hold still")
                self.mode = CARRIED
            self.t_air = 0
            return stop
        if self.mode == CARRIED:
            self.t_air = self.t_air + dt if abs(W - known) < 0.1 * known else 0
            if self.t_air > 0.6:
                self.mode = WATCH
                if self.adaptive:
                    self.plan(now, q, "set down again")
            return stop

        if self.mode == WEIGH:
            self.timer += dt
            if self.timer > 1.2:
                self.weigh(W, cop, q)
                self.note(now, f"weighed {self.m*1000:.0f} g, centre {self.cg_s:.0f} mm above the ledge")
                self.plan(now, q, "device placed")
            return stop

        if self.mode == MOVE:
            goal = self.route[0]
            err = goal - q
            if np.max(np.abs(err)) < 0.2:
                self.route.pop(0)
                if not self.route:
                    self.mode, self.t_quiet = WATCH, 0.0
                    self.note(now, "in place")
                return stop
            # all three joints arrive together; ease in over the last degrees
            T = np.max(np.abs(err[:2] - 0) / P.JOINT_SPEED[:2])
            T = max(T, abs(err[2] - err[1]) / P.JOINT_SPEED[2], 0.12)
            return self.to_joints(err / T)

        # ---- WATCH ----
        s = self.model(q, self.slope)
        shift = cop - s["cop"]                              # where the load is, against where it should be
        extra = W - known
        quiet = abs(shift) < 3.0 and abs(extra) < 0.6       # nobody is touching
        self.t_quiet = self.t_quiet + dt if quiet else 0.0
        if quiet:
            self.last_touch, self.t_touch = max(self.last_touch, self.t_touch), 0.0
        else:
            self.t_touch += dt
        if not self.adaptive:
            return stop

        # a harmless tap is ignored: no buzzing motors every time the screen is touched
        # something leans on the stand and stays: move the weight against it
        self.t_shift = self.t_shift + dt if min(front, 1 - front) < 0.18 else 0.0
        turning = np.max(np.abs(self.target - q)) > 1.5     # a hand is setting the screen: do not fight it
        if self.t_shift > 0.25 and not self.braced and not turning:
            self.braced, self.t_shift = True, 0.0
            self.plan(now, q, "steady push: lean against it", bias=shift)
            return stop

        # the table (or the lap) is no longer level
        self.t_slope = self.t_slope + dt if abs(self.slope - self.plan_slope) > 1.0 else 0.0
        if self.t_slope > 0.3:
            self.t_slope = 0.0
            self.plan(now, q, f"slope is now {self.slope:.1f} deg")
            return stop

        if self.t_quiet > 0.4:
            if self.braced and not turning:
                self.braced = False
                self.plan(now, q, "push is gone")
                return stop
            self.braced = False
            err = self.target - q
            if np.max(np.abs(err)) > 0.7:
                slow, self.last_touch = self.last_touch > 1.5, 0.0
                if slow and abs(err[2]) > 4.0:              # a slow, deliberate change is a new request
                    self.user_tilt = float(np.clip(q[2] + self.slope, *P.TILT_LIM))
                    self.plan(now, q, f"screen was set by hand to {self.user_tilt:.0f} deg")
                else:                                       # a knock: put it back
                    self.route, self.mode = [self.target], MOVE
                    self.note(now, f"knocked by {np.max(np.abs(err)):.1f} deg: put it back")
            else:
                self.last_touch = 0.0
        # the load has settled somewhere new (device slid, case added): weigh again
        elif abs(shift) >= 3.0 and not self.braced:
            self.t_slip = self.t_slip + dt
            if self.t_slip > 4.0:
                self.t_slip = 0.0
                self.weigh(W, cop, q)
                self.plan(now, q, "load has changed")
            return stop
        self.t_slip = 0.0
        return stop

    @staticmethod
    def to_joints(v):
        """Speeds of the absolute angles -> speeds of the three motors."""
        w = np.array([v[0], v[1] - v[0], (-v[2]) - v[1]])
        return np.clip(w, -P.JOINT_SPEED, P.JOINT_SPEED)

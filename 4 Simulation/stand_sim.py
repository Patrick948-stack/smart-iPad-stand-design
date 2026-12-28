"""MuJoCo model of the stand on a table, with worm drives that hold and clutches that slip."""
import math
import mujoco
import numpy as np
import params as P
import geometry as K

DT = 0.001
STIFF = np.array([350.0, 300.0, 150.0])   # N*m/rad, assumed drive stiffness
DAMP = np.array([2.0, 1.5, 0.35])


def xml(dev, cg_offset=(0.0, 0.0)):
    m, h, w, t = dev
    b = lambda v: v / 1000
    i1 = P.M_L1 * b(P.L1)**2 / 12; i2 = P.M_L2 * b(P.L2)**2 / 12
    feet = "".join(f'<geom name="foot{i}" type="sphere" size=".006" pos="{sx*b(P.FOOT_X)} {sy*b(P.FOOT_Y)} .006" mass="0" rgba=".1 .1 .1 1"/>'
                   for i, (sx, sy) in enumerate([(1, 1), (1, -1), (-1, 1), (-1, -1)]))
    dz = b(P.HEAD_OFF + t / 2)
    return f"""
<mujoco><compiler angle="radian" autolimits="true"/>
<option timestep="{DT}" gravity="0 0 -{P.G}" integrator="implicitfast" cone="elliptic" impratio="10"/>
<visual><global offwidth="1280" offheight="960"/><headlight ambient=".45 .45 .45" diffuse=".5 .5 .5"/></visual>
<default><geom solref=".004 1" friction="{P.MU_FOOT} .005 .0001" condim="3"/></default>
<worldbody><light pos=".5 -1 2" dir="-.2 .5 -1"/>
<geom name="table" type="plane" size="1 1 .1" rgba=".80 .74 .66 1"/>
<body name="base"><freejoint/>
 <inertial mass="{P.M_BASE}" pos="{b(P.BASE_CG[0])} 0 {b(P.BASE_CG[1])}" diaginertia=".0065 .0080 .0140"/>
 {feet}
 <geom name="basebox" type="box" size="{b(P.BASE_D/2)} {b(P.BASE_W/2)} .014" pos="0 0 .020" mass="0" rgba=".20 .22 .25 1"/>
 <geom type="cylinder" size=".026 .022" pos="{b(P.J1[0])} 0 {b(P.J1[1])}" euler="1.5708 0 0" mass="0" contype="0" conaffinity="0" rgba=".8 .45 .2 1"/>
 <body name="link1" pos="{b(P.J1[0])} 0 {b(P.J1[1])}"><joint name="j1" type="hinge" axis="0 -1 0"/>
  <inertial mass="{P.M_L1}" pos="{.55*b(P.L1)} 0 0" diaginertia="2e-4 {i1} {i1}"/>
  <geom type="capsule" size=".017" fromto="0 0 0 {b(P.L1)} 0 0" mass="0" contype="0" conaffinity="0" rgba=".85 .86 .88 1"/>
  <body name="link2" pos="{b(P.L1)} 0 0"><joint name="j2" type="hinge" axis="0 -1 0"/>
   <inertial mass="{P.M_L2}" pos="{.55*b(P.L2)} 0 0" diaginertia="1.5e-4 {i2} {i2}"/>
   <geom type="cylinder" size=".026 .022" euler="1.5708 0 0" mass="0" contype="0" conaffinity="0" rgba=".8 .45 .2 1"/>
   <geom type="capsule" size=".015" fromto="0 0 0 {b(P.L2)} 0 0" mass="0" contype="0" conaffinity="0" rgba=".85 .86 .88 1"/>
   <body name="head" pos="{b(P.L2)} 0 0"><joint name="j3" type="hinge" axis="0 -1 0"/>
    <inertial mass="{P.M_HEAD}" pos="-.010 0 -.018" diaginertia="4e-4 6e-4 4e-4"/>
    <geom type="cylinder" size=".021 .022" euler="1.5708 0 0" mass="0" contype="0" conaffinity="0" rgba=".8 .45 .2 1"/>
    <geom type="box" size=".070 .030 .003" pos="{b((P.CRADLE_TOP-P.LIP)/2)} 0 -{b(P.HEAD_OFF-5)}" mass="0" contype="0" conaffinity="0" rgba=".25 .27 .30 1"/>
    <geom type="box" size=".003 .060 .010" pos="-{b(P.LIP+3)} 0 -{dz}" mass="0" contype="0" conaffinity="0" rgba=".25 .27 .30 1"/>
    <geom name="device" type="box" size="{b(h/2)} {b(w/2)} {b(t/2)}" pos="{b(h/2-P.LIP)} 0 -{dz}" mass="0" rgba=".12 .30 .55 1"/>
    <body name="devmass" pos="{b(h/2-P.LIP+cg_offset[0])} {b(cg_offset[1])} -{dz}">
     <inertial mass="{m}" pos="0 0 0" diaginertia="{m*(b(w)**2+b(t)**2)/12} {m*(b(h)**2+b(t)**2)/12} {m*(b(h)**2+b(w)**2)/12}"/></body>
</body></body></body></body></worldbody>
<contact><exclude body1="base" body2="head"/></contact></mujoco>"""


class Stand:
    """Physics plus what the sensors would report."""

    def __init__(self, dev, q0, cg_offset=(0, 0), slip=None, seed=0):
        self.dev = dev
        self.mj = mujoco.MjModel.from_xml_string(xml(dev, cg_offset))
        self.d = mujoco.MjData(self.mj)
        self.rng = np.random.default_rng(seed)
        self.slip = P.SLIP * (1 - P.SLIP_TOL) if slip is None else slip     # weakest clutch allowed
        self.cmd = self.rel(q0)
        self.d.qpos[7:10] = self.cmd
        self.feet = [self.mj.geom(f"foot{i}").id for i in range(4)]
        self.base, self.head = self.mj.body("base").id, self.mj.body("head").id
        self.table = self.mj.geom("table").id
        self.slope = 0.0
        self.forces = []          # (body, point in body frame, force in world frame)
        self.hit = False
        self.run(0.6)

    @staticmethod
    def rel(q):                   # (shoulder, elbow absolute, tilt) in degrees -> joint radians
        return np.radians([q[0], q[1] - q[0], (180 - q[2]) - q[1]])

    def angles(self, noise=0.03):
        a = np.degrees(self.d.qpos[7:10]) + (self.rng.normal(0, noise, 3) if noise else 0)
        return np.array([a[0], a[0] + a[1], 180 - (a[0] + a[1] + a[2])])

    def set_slope(self, deg):     # tilting gravity is the same as tilting the table
        self.slope = deg
        s = math.radians(deg)
        self.mj.opt.gravity[:] = [P.G * math.sin(s), 0, -P.G * math.cos(s)]

    def run(self, T, speed=(0, 0, 0)):
        speed = np.radians(speed)
        for _ in range(int(round(T / DT))):
            self.cmd = self.cmd + speed * DT
            tau = STIFF * (self.cmd - self.d.qpos[7:10])
            over = np.abs(tau) > self.slip
            if over.any():        # the clutch slips: the drive ends up in a new place
                lim = np.sign(tau) * self.slip
                self.cmd = np.where(over, self.d.qpos[7:10] + lim / STIFF, self.cmd)
                tau = np.where(over, lim, tau)
            tau = tau - DAMP * (self.d.qvel[6:9] - speed)
            self.d.qfrc_applied[:] = 0
            self.d.qfrc_applied[6:9] = tau
            for body, pt, F in self.forces:
                pos = self.d.xpos[body] + self.d.xmat[body].reshape(3, 3) @ np.asarray(pt, float)
                mujoco.mj_applyFT(self.mj, self.d, np.asarray(F, float), np.zeros(3), pos, body, self.d.qfrc_applied)
            mujoco.mj_step(self.mj, self.d)
        for c in self.d.contact[:self.d.ncon]:
            g = {int(c.geom1), int(c.geom2)}
            if self.table in g and not g & set(self.feet) and c.dist < 0:
                self.hit = True   # something other than a foot touched the table

    def foot_loads(self, noise=0.02):
        F, f6 = np.zeros(4), np.zeros(6)
        for i in range(self.d.ncon):
            c = self.d.contact[i]
            for k, g in enumerate(self.feet):
                if g in (c.geom1, c.geom2):
                    mujoco.mj_contactForce(self.mj, self.d, i, f6)
                    F[k] += f6[0]
        return F + (self.rng.normal(0, noise, 4) if noise else 0)

    def base_pitch(self):         # + = front edge down, relative to the table
        x = self.d.xmat[self.base].reshape(3, 3)[:, 0]
        return math.degrees(math.asin(np.clip(-x[2], -1, 1)))

    def base_lean(self):
        return math.degrees(math.acos(np.clip(self.d.xmat[self.base][8], -1, 1)))

    def imu_slope(self, noise=0.1):
        return self.slope + self.base_pitch() + (self.rng.normal(0, noise) if noise else 0)

    def screen(self):             # screen angle above true level ground
        return self.angles(0)[2] + self.slope + self.base_pitch()

    def edge_point(self, where="top", side=0.0):
        m, h, w, t = self.dev
        s = h - P.LIP if where == "top" else -P.LIP + 5
        return np.array([s, side * w / 2, -(P.HEAD_OFF + t)]) / 1000

    def push_dir(self):           # into the screen
        return self.d.xmat[self.head].reshape(3, 3)[:, 2].copy()

    def fallen(self):
        return self.base_lean() > 15 or self.hit

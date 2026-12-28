"""Every number the calculations, drawings and simulation share (design rev B).

Side-view axes: x = forward, toward the user, 0 at the centre of the base.
z = up, 0 at the table top. y = sideways. Units: mm, kg, N, N*m, degrees.
Tilt: angle of the screen above the table. 90 = upright, 20 = nearly flat,
more than 90 = leaning forward over the user.
"""
import numpy as np

G = 9.81

# ---- geometry ----
BASE_D, BASE_W, BASE_H = 200.0, 180.0, 34.0
FOOT_X, FOOT_Y = 85.0, 75.0            # one load cell above each foot
J1 = np.array([-60.0, 70.0])           # shoulder axis
L1, L2 = 150.0, 130.0                  # axis to axis
HEAD_OFF = 36.0                        # wrist axis to the back of the device
LIP = 95.0                             # wrist axis to the ledge, along the cradle
CRADLE_TOP = 45.0                      # wrist axis to the top of the cradle
PAD, PLATE = 5.0, 5.0                  # pads stand this proud of the cradle plate, and its thickness
COIL = (-97.0, -55.0, 20.0)            # two jaw springs: from, to (along the cradle) and depth behind the plate
JAW = (64.0, 288.0)                    # device heights the sprung top jaw can grip
JAW_SLOPE, JAW_FORCE = 30.0, 13.0      # slope of the jaw's gripping face, deg, and pull of its springs, N
Q1_LIM = (30.0, 150.0)
QREL_LIM = (-150.0, 30.0)               # the elbow's motor bay blocks the other way
QWRIST_LIM = (95.0, 178.0)             # cradle against upper link; outside this they touch
TILT_LIM = (20.0, 100.0)

# ---- masses, estimated from the materials list ----
M_BASE, BASE_CG = 2.20, np.array([-12.0, 18.0])
M_L1, M_L2, M_HEAD = 0.47, 0.34, 0.31
M_STAND = M_BASE + M_L1 + M_L2 + M_HEAD

# ---- devices: mass kg, height above ledge mm, width mm, thickness mm ----
DEVICES = {
    "iPad Air 13 portrait": (0.617, 280.6, 214.9, 6.1),
    "iPad Air 13 landscape": (0.617, 214.9, 280.6, 6.1),
    "iPhone 18 Pro Max portrait": (0.249, 163.4, 78.0, 8.75),
    "iPhone 13 mini landscape": (0.140, 64.2, 131.5, 7.65),
    "Tab S11 Ultra landscape": (0.692, 208.5, 326.3, 5.1),
    "Design payload 1.0 kg": (1.000, 280.6, 214.9, 15.0),
}

# ---- loads ----
TOUCH = 5.0            # N, firm press at a screen edge (a normal tap averages about 0.5 N)
TOUCH_FACTOR = 1.5     # required margin, so 7.5 N before a foot lifts
MU_FOOT = 0.6          # assumed rubber foot on a desk, checked by test T-03

# ---- drives ----
SLIP = np.array([5.0, 4.5, 1.8])          # N*m, clutch torque per joint, nominal
SLIP_TOL = 0.15
JOINT_SPEED = np.array([9.5, 10.0, 28.0]) # deg/s, limit used by the controller

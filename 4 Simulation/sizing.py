"""Sizing calculations: stability over the whole range, joint torques, drives, battery.
Run:  python sizing.py      Writes results/sizing.json
"""
import json, math, os
import numpy as np
import params as P
import geometry as K

HERE = os.path.dirname(os.path.abspath(__file__))
TILTS = list(range(20, 101, 10))


# clutch: two faces, lining friction 0.35 assumed (test T-04)
def drive(name, hold, grav, m, z, d1, slip, r_mean, kt_allow, stall, noload):
    """One worm stage, clutch and motor."""
    d2 = m * z
    lead = math.atan(m / d1)
    mu = 0.10                                            # running friction, assumed (test T-02)
    phi = math.atan(mu / math.cos(math.radians(20)))
    eta = math.tan(lead) / math.tan(lead + phi)
    T_in = grav / (z * eta)
    rpm = noload * (1 - T_in / stall)
    return dict(joint=name, worst_hold_Nm=hold, worst_gravity_Nm=grav, ratio=z, centre_mm=(d1 + d2) / 2,
                lead_deg=math.degrees(lead), friction_needed_to_lock=math.tan(lead) * math.cos(math.radians(20)),
                efficiency=eta, clutch_Nm=slip, clutch_min_margin=slip * (1 - P.SLIP_TOL) / hold,
                gear_allow_Nm=kt_allow, gear_margin=kt_allow / (slip * (1 + P.SLIP_TOL)),
                clutch_spring_N=slip * 1000 / (0.35 * 2 * r_mean), motor_Nm=T_in, motor_share_of_stall=T_in / stall,
                joint_deg_s=rpm / z * 6)


def main():
    res, table = {}, {}
    hold, grav = np.zeros(3), np.zeros(3)
    for name, d in P.DEVICES.items():
        table[name] = {}
        for t in TILTS:
            allp = list(K.poses(d, t))
            good = [s for s in allp if K.steady(s)]
            b = K.best_pose(d, t)
            for s in good:                               # the controller never parks in a pose outside "good"
                grav = np.maximum(grav, abs(s["grav"]))
                for tt in s["touch"].values():
                    hold = np.maximum(hold, np.maximum(abs(s["grav"]), abs(s["grav"] + tt)))
            z = [s["centre"][1] for s in good]
            assert b is None or K.steady(b), (name, t)
            table[name][t] = dict(reachable=len(allp), steady=len(good), best_tip_N=round(b["tip"], 1) if b else None,
                                  slope_deg=round(b["slope_margin"], 1) if b else None,
                                  heights=[round(min(z)), round(max(z))] if z else None,
                                  centre=[round(float(v)) for v in b["centre"]], q1=round(b["q1"], 1), q2=round(b["q2"], 1))
        print("\n" + name)
        for t, r in table[name].items():
            print(f"  tilt {t:3d}: steady {r['steady']:4d}/{r['reachable']:4d} poses, best tip force {r['best_tip_N']} N,"
                  f" slope {r['slope_deg']} deg, steady heights {r['heights']} mm")
    J = [drive("Shoulder", hold[0], grav[0], 1.0, 40, 16, P.SLIP[0], 14, 5.79, .775, 91),
         drive("Elbow", hold[1], grav[1], 1.0, 40, 16, P.SLIP[1], 14, 5.79, .775, 91),
         drive("Wrist", hold[2], grav[2], 0.8, 40, 14, P.SLIP[2], 11, 2.67, .392, 230)]
    print("\nDRIVES")
    for k in J[0]:
        print(f"  {k:26s}", *[f"{j[k]:>9.3f}" if not isinstance(j[k], str) else f"{j[k]:>9s}" for j in J])

    # sideways: firm press on the outer edge of a 14.6-inch tablet in landscape, screen nearly flat
    M = P.M_STAND + .692
    F = P.TOUCH * math.cos(math.radians(20)); arm = 326.3 / 2 - P.FOOT_Y
    side = dict(applied=F * arm / 1000, available=M * P.G * P.FOOT_Y / 1000)
    # energy: 2 x 3.35 Ah cells, 3.6 V nominal, 80 % usable
    pack = 2 * 3.6 * 3.35
    move_Wh = 8.0 * 8 / 3600           # 8 W for 8 s
    watch_W, sleep_W = 0.25, 0.008     # sensors at 100 Hz; asleep, waiting for a knock
    day = 40 * move_Wh + 4 * watch_W + 20 * sleep_W
    energy = dict(pack_Wh=pack, day_Wh=day, days=pack * .8 / day, watch_hours=pack * .8 / watch_W)
    # top jaw: pull on the top edge that slides it out from under the sloped face, for low and likely friction
    lean = 1.0 * P.G * (math.sin(math.radians(10)) + .3) / 2     # 1.0 kg leaning 10 deg forward in a 0.3 g jolt
    jaw = dict(needed_leaning_N=lean, needed_hand_N=10.0, spring_N=P.JAW_FORCE,
               **{f"holds_N_friction_{mu}": P.JAW_FORCE * math.tan(math.radians(P.JAW_SLOPE) + math.atan(mu)) for mu in (.2, .4)})
    print("\nside press", side, "\nenergy", energy, "\njaw", jaw, "\nstand mass", round(P.M_STAND, 2))
    json.dump(dict(table=table, drives=J, side=side, energy=energy, jaw=jaw, stand_mass=P.M_STAND),
              open(os.path.join(HERE, "results", "sizing.json"), "w"), indent=1, default=float)
    return table


if __name__ == "__main__":
    main()

"""First comparison of materials for the two arm links: mass against flex.
Each link is treated as a closed box, 46 x 27 mm outside with a 3 mm wall, bent by the worst load the design allows.
Real links have openings, bearing seats and screws, so this ranks materials. It does not prove a part.
Run:  python materials.py
"""
import math

#                  density g/cm3, stiffness GPa.  Sources are listed in Docs/Material choices.md
MATERIALS = {
    "6061 aluminium": (2.70, 68.9),
    "AZ91D magnesium": (1.81, 45.0),
    "PA12 nylon, printed": (0.93, 1.65),
    "PETG, printed": (1.27, 1.5),
}
W, H, T = 46.0, 27.0, 3.0                       # mm, box section
LINKS = ((150.0, 3.86), (130.0, 2.98))          # length mm, worst moment N*m (Design specifications, Drives)


def compare():
    """name -> (mass of both housings in g, flex at the screen in degrees, peak bending stress in MPa)"""
    w, h = W - 2 * T, H - 2 * T
    area, inertia = W * H - w * h, (W * H**3 - w * h**3) / 12
    out = {}
    for name, (rho, E) in MATERIALS.items():
        mass = sum(area * L * rho / 1000 for L, _ in LINKS)
        flex = sum(math.degrees(M * 1000 * L / (E * 1000 * inertia)) for L, M in LINKS)
        out[name] = (mass, flex, max(M for _, M in LINKS) * 1000 * (H / 2) / inertia)
    return out


if __name__ == "__main__":
    for name, (m, f, s) in compare().items():
        print(f"{name:22} {m:5.0f} g   {f:6.3f} deg   {s:.1f} MPa")

"""Films hero.html into hero.webp: the block model, moved by the real controller in the physics simulation.
Someone asks for 35, then 95, then 70 degrees. Playback is twice real speed.
Run:  python make_hero.py     (needs playwright with Chromium, pillow, and what make_art.py needs)
"""
import io, json, os, sys
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
from block_model import P, parts
from run_tests import Run

FPS, SPEED, QUALITY = 20, 2, 75


def film():
    r = Run("iPad Air 13 portrait", 70); rows, t0 = [], None

    def keep(_=None):
        if t0 is not None and r.now - t0 >= len(rows) * SPEED / FPS - 1e-6:
            q1, q2, tilt = r.s.angles(0); rows.append((q1, q2 - q1, 180 - tilt - q2, r.s.screen()))
    for lap in range(2):                                   # the first lap only finds the pose where the loop closes
        if lap:
            t0 = r.now
        for want in (35, 95, 70):
            r.wait(1.6, keep)
            r.c.user_tilt = want; r.c.plan(r.now, r.s.angles(), "dial turned"); r.wait(.1, keep)
            for _ in range(200):
                if r.c.mode == "WATCH":
                    break
                r.wait(.1, keep)
    print("loop closes within", [round(abs(x - y), 2) for x, y in zip(rows[0], rows[-1])], "degrees")
    print("screen angles", [round(x[3]) for x in rows[::10]], len(rows), "frames")
    return rows


def main(route=None):
    rows = film(); ps = []
    for level, kind, g, start, depth, mat in parts():
        for p in getattr(g, "geoms", [g]):
            ps.append(dict(l=level, k=kind, o=[[round(a, 2), round(b, 2)] for a, b in list(p.simplify(.03).exterior.coords)[:-1]], s=start, d=depth, m=mat))
    data = dict(parts=ps, at=[[P.J1[0], 0, P.J1[1]], [P.L1, 0, 0], [P.L2, 0, 0]], first=rows[0])
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); page = b.new_page(viewport=dict(width=1280, height=600))
        page.on("pageerror", lambda e: print("page error:", e))
        if route:
            route(page)
        page.add_init_script("window.DATA=" + json.dumps(data))
        page.goto("file://" + os.path.join(HERE, "hero.html")); page.wait_for_function("window.ready", timeout=120000)
        pics = rows[:1] if "--still" in sys.argv else rows
        frames = []
        for q in pics:
            page.evaluate("a=>show(...a)", list(q)); frames.append(Image.open(io.BytesIO(page.screenshot())).convert("RGB"))
        b.close()
    big = Image.new("L", (5120, 2400)); ImageDraw.Draw(big).rounded_rectangle((0, 0, 5119, 2399), 80, fill=255)
    corners = big.resize((1280, 600), Image.LANCZOS)
    for f in frames:
        f.putalpha(corners)
    frames[0].save(os.path.join(HERE, "hero-still.webp"), quality=86, method=6)
    if len(frames) > 1:
        frames[0].save(os.path.join(HERE, "hero.webp"), save_all=True, append_images=frames[1:], duration=1000 // FPS, loop=0, quality=QUALITY, method=4, kmin=3, kmax=5)


if __name__ == "__main__":
    main()

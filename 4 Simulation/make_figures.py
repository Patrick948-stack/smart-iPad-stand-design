"""Draws results/adapting.png, and a dark version, from results/sim_tests.json and one fresh simulated run.
Run:  python make_figures.py
"""
import json, os
import matplotlib, matplotlib.font_manager
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from run_tests import Run, HERE

traces = {}
for adaptive in (False, True):
    r = Run("iPad Air 13 portrait", 70, adaptive); r.trace.clear(); t0 = r.now
    r.wait(2)
    for p, q in ((0, 12), (12, 0)):
        r.wait(4, lambda t: r.s.set_slope(p + (q - p) * min(1, t / 4))); r.wait(6)
    traces[adaptive] = np.array(r.trace) - [t0, 0, 0, 0]
L = json.load(open(os.path.join(HERE, "results", "sim_tests.json")))["limit"]


def draw(name, ON, OFF, INK, SOFT, GRID, BAND, BACK):
    plt.rcParams.update({"font.family": ["DejaVu Sans"] if not any("Liberation Sans" == f.name for f in matplotlib.font_manager.fontManager.ttflist) else ["Liberation Sans"], "font.size": 9, "text.color": INK, "figure.facecolor": BACK, "axes.facecolor": BACK, "axes.labelcolor": SOFT,
                         "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False})
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 4.2), gridspec_kw=dict(width_ratios=[1.15, 1], wspace=.62))

    for adaptive, c in ((False, OFF), (True, ON)):
        a.plot(traces[adaptive][:, 0], traces[adaptive][:, 1], color=c, lw=2)
    a.axvspan(2, 6, color=BAND, lw=0); a.axvspan(12, 16, color=BAND, lw=0)
    a.text(4, 84.6, "tipping", ha="center", color=SOFT, fontsize=8); a.text(14, 84.6, "levelling", ha="center", color=SOFT, fontsize=8)
    a.text(9, 82.6, "Adapting off", ha="center", fontsize=9); a.text(9, 71.7, "Adapting on", ha="center", fontsize=9)
    a.set_yticks(range(66, 87, 4)); a.set(xlabel="Seconds", ylabel="Screen angle above level (deg)", ylim=(66, 86), xlim=(0, 22)); a.grid(axis="y", color=GRID, lw=.7); a.set_axisbelow(True)
    a.set_title("Desk tips 12 deg toward the user:\nthe screen returns to the angle you chose", loc="left", fontsize=9.5, fontweight="bold")

    names = ["iPad Air 13 portrait", "iPad Air 13 landscape", "Tab S11 Ultra landscape", "iPhone 18 Pro Max portrait", "iPhone 13 mini landscape", "Design payload 1.0 kg"]
    for i, n in enumerate(names):
        for adaptive, c, dy in ((True, ON, -.19), (False, OFF, .19)):
            v = min(min(r["toward"], r["away"]) for r in L if r["device"] == n and r["adaptive"] == adaptive)
            b.barh(i + dy, v, .33, color=c, label=("Adapting on" if adaptive else "Adapting off") if i == 0 else None)
            b.text(v + .5, i + dy, f"{v}+" if v == 28 else f"{v}", va="center", fontsize=9)
    b.set_yticks(range(6), ["iPad 13,\nupright", "iPad 13,\nsideways", "14.6-inch tablet,\nsideways", "Large iPhone,\nupright", "Small iPhone,\nsideways", "1.0 kg\ntest load"]); b.invert_yaxis(); b.tick_params(length=0); b.spines["left"].set_visible(False)
    b.set(xlabel="Slope (deg), tested in steps of 4 up to 28", xlim=(0, 32)); b.xaxis.set_ticks(range(0, 29, 7)); b.xaxis.grid(True, color=GRID, lw=.7); b.set_axisbelow(True)
    b.set_title("Steepest slope that still\nsurvives a firm 7.5 N press", loc="left", fontsize=9.5, fontweight="bold")
    b.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(.45, -.15), ncol=2, handlelength=1)
    fig.savefig(os.path.join(HERE, "results", name), dpi=220, bbox_inches="tight", facecolor=BACK)
    plt.close(fig)


draw("adapting.png", "#257de0", "#f47230", "#191919", "#666666", "#e3e3e3", "#f3f3f3", "white")
draw("adapting-dark.png", "#3b82f6", "#ea6100", "#f3f4f6", "#9ca3af", "#343b46", "#1e2229", "#121417")

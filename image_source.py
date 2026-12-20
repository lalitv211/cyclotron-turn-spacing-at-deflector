# Plan of a two-dee cyclotron, drawn as a labelled sketch. The spiral is schematic: only a few turns are drawn.
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, FancyArrowPatch

fig, ax = plt.subplots(figsize=(9.8, 7.3), dpi=130)
ax.set_xlim(-1.3, 12.3); ax.set_ylim(-0.95, 8.2); ax.set_aspect("equal"); ax.axis("off")

# schematic path: half-circles that grow at each crossing of the gap (clockwise, field towards the reader)
N = 13
r = 0.62 * np.sqrt(np.arange(1, N + 1))
gx, y0 = 4.3, 4.35                       # the gap lies on the line x = gx; the source is at (gx, y0)
arcs = []; y = y0
for k in range(1, N + 1):
    rk = r[k - 1]
    if k % 2:                              # right dee, from the upper crossing down to the lower crossing
        yc = y - rk; th = np.linspace(np.pi / 2, -np.pi / 2, 200); y_next = y - 2 * rk
    else:                                  # left dee, from the lower crossing up to the upper crossing
        yc = y + rk; th = np.linspace(3 * np.pi / 2, np.pi / 2, 200); y_next = y + 2 * rk
    arcs.append((rk, yc, th)); y = y_next
cy = 0.5 * (arcs[-1][1] + arcs[-2][1])   # middle of the outer turns
Rc, Rd, gap = 3.05, 2.8, 0.10
ax.add_patch(Circle((gx, cy), Rc, fc="#f3f3f3", ec="k", lw=1.6))
ax.add_patch(Wedge((gx + gap, cy), Rd, -90, 90, fc="#fbe7c6", ec="#8a5a00", lw=1.4))
ax.add_patch(Wedge((gx - gap, cy), Rd, 90, 270, fc="#d9e8f7", ec="#1f4e79", lw=1.4))
ax.text(gx - 1.78, cy + 1.78, "dee", fontsize=12.5, color="#1f4e79", ha="center", va="center")
ax.text(gx + 1.78, cy + 1.78, "dee", fontsize=12.5, color="#8a5a00", ha="center", va="center")
EXIT = -0.62                             # the last turn is cut where the protons leave along the deflector
for i, (rk, yc, th) in enumerate(arcs):
    if i == len(arcs) - 1:
        th = np.linspace(np.pi / 2, EXIT, 200)
    ax.plot(gx + rk * np.cos(th), yc + rk * np.sin(th), color="#c0392b", lw=1.2, zorder=4)
r_last, yc_last, _ = arcs[-1]; r_prev, yc_prev, _ = arcs[-3]
ax.add_patch(Circle((gx, y0), 0.07, fc="k", ec="k", zorder=6))
ax.annotate("proton source", xy=(gx - 0.06, y0 + 0.03), xytext=(-0.15, 7.55), fontsize=12, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color="k", lw=0.8), zorder=7)
ax.annotate("path of the protons\n(only a few of the turns are drawn)", xy=(gx - r[-2] * np.cos(0.75), arcs[-2][1] - r[-2] * np.sin(0.75)),
            xytext=(0.9, -0.45), fontsize=12, color="#8e1b10", ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color="#8e1b10", lw=0.8), zorder=7)

# deflector: a plate just outside the last turn, from the rightmost point of that turn onward (the protons go clockwise)
th = np.linspace(0.03, -0.62, 60)
rd = r_last + 0.09
ax.plot(gx + rd * np.cos(th), yc_last + rd * np.sin(th), color="k", lw=3.4, zorder=6, solid_capstyle="butt")
xe, ye = gx + r_last * np.cos(-0.62), yc_last + r_last * np.sin(-0.62)
ax.add_patch(FancyArrowPatch((xe, ye), (xe + 0.62, ye - 1.05), arrowstyle="-|>", mutation_scale=16, color="#c0392b", lw=1.6, zorder=5))
ax.text(xe + 0.95, ye - 0.72, "protons\ntaken out", fontsize=12, color="#8e1b10", va="center")
ax.annotate("deflector: it takes the protons out\nwhen their path has a radius\nof 0.240 m",
            xy=(gx + rd * np.cos(-0.3) + 0.05, yc_last + rd * np.sin(-0.3)), xytext=(8.3, 2.55), fontsize=12.5, va="center", ha="left",
            arrowprops=dict(arrowstyle="-", color="k", lw=0.8))

# the distance asked for: between the last two turns, where the last turn comes to the deflector
ym = yc_last + 0.16
xi = gx + np.sqrt(r_prev**2 - (ym - yc_prev)**2); xo = gx + np.sqrt(r_last**2 - (ym - yc_last)**2)
ax.annotate("", xy=(xi, ym), xytext=(xi - 0.5, ym), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.2), zorder=8)
ax.annotate("", xy=(xo, ym), xytext=(xo + 0.5, ym), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.2), zorder=8)
ax.plot([xo + 0.5, 8.2], [ym, 5.0], color="k", lw=0.8)
ax.text(8.3, 5.0, "distance between the last two turns\n(the distance to find)", fontsize=12.5, va="center", ha="left")

# field
ax.add_patch(Circle((8.55, 7.45), 0.2, fc="w", ec="k", lw=1.3)); ax.add_patch(Circle((8.55, 7.45), 0.05, fc="k", ec="k"))
ax.text(8.9, 7.45, "uniform magnetic field, 1.00 T,\nat right angles to the page", fontsize=12.5, va="center", ha="left")

# oscillator
ox, oy = gx, cy - Rc - 0.6
ax.add_patch(Circle((ox, oy), 0.34, fc="w", ec="k", lw=1.4, zorder=5))
t = np.linspace(-0.2, 0.2, 60)
ax.plot(ox + t, oy + 0.11 * np.sin(2 * np.pi * t / 0.4), color="k", lw=1.2, zorder=6)
ax.plot([ox - 0.34, gx - 1.6, gx - 1.6], [oy, oy, cy - 2.3], color="#1f4e79", lw=1.4)
ax.plot([ox + 0.34, gx + 1.6, gx + 1.6], [oy, oy, cy - 2.3], color="#8a5a00", lw=1.4)
ax.text(ox + 2.05, oy - 0.12, "oscillator;\nvoltage between the dees:\namplitude 18.0 kV", fontsize=12.5, va="center", ha="left")
ax.annotate("narrow gap\nbetween the dees", xy=(gx, cy + 2.55), xytext=(gx, cy + 3.75), fontsize=12, ha="center", va="center",
            arrowprops=dict(arrowstyle="-|>", color="k", lw=0.9))
fig.savefig("image.png", bbox_inches="tight", pad_inches=0.12)

"""Render a MINIMALIST 3D view of the building facade (matplotlib -> PNG).

Minimalist concept: monolithic light facade, deep-set glazed openings with
slim dark frames; openings exactly per the architectural floor plans.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

W, D, H = 12.5, 30.0, 17.10
Y_GLZ0, Y_GLZ1 = 18.0, 21.4
FLOOR_H = [3.40, 3.20, 3.20, 3.20, 3.20]
Z = np.concatenate([[0.0], np.cumsum(FLOOR_H)])

RENDER = "#e9e6e0"   # light warm white
GLASS = "#c3d4dd"   # double glazing
FRAME = "#3c3c42"   # graphite frames
BASE = "#d5d1cb"    # subtle base

fig = plt.figure(figsize=(12, 9), dpi=200)
ax = fig.add_subplot(111, projection="3d")

def add_box(x0, y0, z0, x1, y1, z1, color, alpha=1.0):
    verts = [
        [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
        [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
        [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
    ]
    ax.add_collection3d(Poly3DCollection(verts, facecolors=color, edgecolors="#b8b4ae", alpha=alpha, linewidths=0.3))

# subtle base band
add_box(0, 0, 0, W, D, 0.4, BASE)
# monolithic wall body
add_box(0, 0, 0.4, W, D, H - 0.6, RENDER)
# roof slab + minimal parapet
add_box(-0.2, -0.2, H - 0.6, W + 0.2, D + 0.2, H, "#d2cec7")

# glazed band on the long (east) facade, every floor, deep-set
for k in range(5):
    z0, z1 = Z[k] + 0.10, Z[k + 1] - 0.10
    # frame (dark) as a thin box, glass inset
    add_box(W - 0.18, Y_GLZ0 - 0.10, z0, W, Y_GLZ1 + 0.10, z1, FRAME)
    add_box(W - 0.10, Y_GLZ0, z0 + 0.05, W - 0.02, Y_GLZ1, z1 - 0.05, GLASS, alpha=0.9)

# windows on the short (north) facade: ground 2.4/10.4, upper 2.3/6.3/10.3
def win(x, z_base, w=1.8, h=1.5):
    add_box(x - w/2 - 0.06, D - 0.15, z_base + 0.9 - 0.06, x + w/2 + 0.06, D, z_base + 0.9 + h + 0.06, FRAME)
    add_box(x - w/2, D - 0.10, z_base + 0.9, x + w/2, D - 0.02, z_base + 0.9 + h, GLASS, alpha=0.9)

win(2.4, 0.0); win(10.4, 0.0)
for k in range(1, 5):
    for xw in (2.3, 6.3, 10.3):
        win(xw, Z[k])

# entrance door on the south wall at x 8.5 (deep-set, minimal canopy)
add_box(8.5 - 0.66, -0.2, 0, 8.5 + 0.66, 0.05, 2.4, FRAME)
add_box(8.5 - 0.6, -0.15, 0.05, 8.5 + 0.6, 0.0, 2.35, GLASS, alpha=0.85)
add_box(8.5 - 0.9, -0.35, 2.45, 8.5 + 0.9, 0.0, 2.65, RENDER)

ax.set_xlim(-9, 44)
ax.set_ylim(-12, 40)
ax.set_zlim(-2, 22)
ax.set_box_aspect((53, 52, 24))
ax.view_init(elev=24, azim=-58)
ax.set_axis_off()
fig.tight_layout(pad=0.2)
fig.savefig("/home/user/-/FACADE/FACADE_3D_VIEW.png", dpi=200, bbox_inches="tight", facecolor="white")
print("saved FACADE_3D_VIEW.png")

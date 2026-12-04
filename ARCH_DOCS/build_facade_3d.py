"""Render a 3D view of the building with the designed facade (matplotlib -> PNG).

Correct orientation from the project file:
- Building 12.50 m (X) x 30.00 m (Y), 5 floors above ground + parapet
- LONG facade (30 m, x=12.5 east wall): glazed band at y 18-21.4 m, every floor
- SHORT facade (12.5 m, y=30 north wall): 3 windows per upper floor at x 2.3/6.3/10.3
- ENTRANCE (12.5 m, y=0 south wall): door at x 8.5 on ground floor
- Floor heights ASSUMED: ground 3.40 m, upper 3.20 m, parapet 0.90 m
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

W, D, H = 12.5, 30.0, 17.10
Y_GLZ0, Y_GLZ1 = 18.0, 21.4       # glazing Y range on the long (east) wall
FLOOR_H = [3.40, 3.20, 3.20, 3.20, 3.20]
Z = np.concatenate([[0.0], np.cumsum(FLOOR_H)])  # floor levels

fig = plt.figure(figsize=(12, 9), dpi=200)
ax = fig.add_subplot(111, projection="3d")

def add_box(x0, y0, z0, x1, y1, z1, color, alpha=1.0, ec="none"):
    verts = [
        [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
        [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
        [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
    ]
    ax.add_collection3d(Poly3DCollection(verts, facecolors=color, edgecolors=ec, alpha=alpha, linewidths=0.4))

# stone plinth
add_box(0, 0, 0, W, D, 1.2, "#3b3b40")
# main wall body
add_box(0, 0, 1.2, W, D, H - 0.9, "#e8e2d8")
# roof slab + parapet
add_box(-0.25, -0.25, H - 0.9, W + 0.25, D + 0.25, H, "#d8d2c8")

# timber pilasters on the long (east) facade at grid 1-6 (y = 0,6,12,24,30)
for gy in [0, 6, 12, 24, 30]:
    add_box(W - 0.2, gy - 0.15, 1.2, W, gy + 0.15, H - 0.9, "#b98a5a")
# timber pilasters on the short (north) facade at grid A-D (x = 0,4,8)
for gx in [0, 4, 8]:
    add_box(gx - 0.15, D - 0.2, 1.2, gx + 0.15, D, H - 0.9, "#b98a5a")

# glazed band on the long (east) wall, every floor, with vertical metal fins
for k in range(5):
    z0, z1 = Z[k] + 0.05, Z[k + 1] - 0.05
    add_box(W - 0.1, Y_GLZ0, z0, W, Y_GLZ1, z1, "#a8c8d8", alpha=0.85)
    for gy in np.arange(Y_GLZ0 + 0.15, Y_GLZ1 - 0.1, 0.45):
        add_box(W, gy - 0.06, z0, W + 0.25, gy + 0.06, z1, "#5a5a60")

# windows on the short (north) wall: ground 2.4/10.4, upper 2.3/6.3/10.3
def win(x, z_base, w=1.8, h=1.5):
    add_box(x - w/2, D - 0.3, z_base + 0.9, x + w/2, D, z_base + 0.9 + h, "#2f2f33")
    add_box(x - w/2 + 0.08, D - 0.28, z_base + 0.92, x + w/2 - 0.08, D - 0.05, z_base + 0.9 + h - 0.08, "#bfe0ef", alpha=0.9)

win(2.4, 0.0); win(10.4, 0.0)
for k in range(1, 5):
    for xw in (2.3, 6.3, 10.3):
        win(xw, Z[k])
    # sun-breaker fins above windows
    for xw in (2.3, 6.3, 10.3):
        add_box(xw - 1.1, D - 0.35, Z[k] + 2.40, xw + 1.1, D - 0.02, Z[k] + 2.62, "#c9c2b4")

# entrance door on the south wall (y=0) at x 8.5
add_box(8.5 - 0.6, -0.2, 0, 8.5 + 0.6, 0.05, 2.4, "#2f2f33")
add_box(8.5 - 0.9, -0.35, 2.5, 8.5 + 0.9, 0.0, 2.7, "#c9c2b4")  # canopy

ax.set_xlim(-9, 44)
ax.set_ylim(-12, 40)
ax.set_zlim(-2, 22)
ax.set_box_aspect((53, 52, 24))
ax.view_init(elev=24, azim=-58)
ax.set_axis_off()
fig.tight_layout(pad=0.2)
fig.savefig("/home/user/-/FACADE_3D_VIEW.png", dpi=200, bbox_inches="tight", facecolor="white")
print("saved FACADE_3D_VIEW.png")

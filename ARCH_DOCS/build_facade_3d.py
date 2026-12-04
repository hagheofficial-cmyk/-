"""Render a 3D view of the building with the designed facade (matplotlib -> PNG).

Building data from the project file:
- footprint 12.50 m (X) x 30.00 m (Y)
- 5 floors above ground + parapet (floor heights ASSUMED: ground 3.40 m, upper 3.20 m)
- corner glazed band on the east side at y 18-21.4 m on every floor
- window rhythm on the north side per floor
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

W, D, H = 12.5, 30.0, 17.10      # width(X), depth(Y), height
X_BASE = 8.45                     # glazing box X (west edge)
X_GLZ = 12.15                     # east wall face
Y_GLZ0, Y_GLZ1 = 18.0, 21.4       # glazing Y range
FLOOR_H = [3.40, 3.20, 3.20, 3.20, 3.20]  # ground..4th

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
    pc = Poly3DCollection(verts, facecolors=color, edgecolors=ec, alpha=alpha, linewidths=0.4)
    ax.add_collection3d(pc)

# stone plinth
add_box(0, 0, 0, W, D, 1.2, "#3b3b40")
# main wall body (light warm plaster)
add_box(0, 0, 1.2, W, D, H - 0.9, "#e8e2d8")
# roof slab + parapet
add_box(-0.25, -0.25, H - 0.9, W + 0.25, D + 0.25, H, "#d8d2c8")
# timber pilasters on north side at grid 1-6
for gx in [0, 6, 12, 18, 24, 30]:
    add_box(gx - 0.15, -0.25, 1.2, gx + 0.15, 0.1, H - 0.9, "#b98a5a")
# vertical metal fins on east face of glazing band
xz = 12.16
for gy in np.arange(18.15, 21.35, 0.45):
    add_box(xz, gy - 0.06, 1.2, W + 0.25, gy + 0.06, H - 0.9, "#5a5a60")
# corner glazed band (east side, full height of each floor)
z = 1.2
for f in FLOOR_H:
    z2 = z + f
    add_box(X_BASE, Y_GLZ0, z, X_GLZ, Y_GLZ1, z2, "#a8c8d8", alpha=0.85)
    z = z2

# windows on north face (y = 0 side) per plan rhythm
def win_north(x, z_base, w=1.8, h=1.5):
    add_box(x - w/2, -0.3, z_base + 0.9, x + w/2, 0.05, z_base + 0.9 + h, "#2f2f33")
    add_box(x - w/2 + 0.08, -0.28, z_base + 0.92, x + w/2 - 0.08, -0.05, z_base + 0.9 + h - 0.08, "#bfe0ef", alpha=0.9)

z = 0.0
zs = [0.0]
for f in FLOOR_H:
    zs.append(z + f)
    z += f
# ground floor windows at 2.4 and 10.4 ; upper floors at 2.3, 6.3, 10.3
win_north(2.4, zs[0]); win_north(10.4, zs[0])
for xw in (2.4, 10.4):
    add_box(xw - 1.1, -0.35, zs[0] + 2.40, xw + 1.1, 0.02, zs[0] + 2.62, "#c9c2b4")
for k in range(1, 5):
    for xw in (2.3, 6.3, 10.3):
        win_north(xw, zs[k])
    # sun-breaker fins above windows
    for xw in (2.3, 6.3, 10.3):
        add_box(xw - 1.1, -0.35, zs[k] + 2.40, xw + 1.1, 0.02, zs[k] + 2.62, "#c9c2b4")

# entrance door on south face (y = D side) at x 8.5
add_box(8.5 - 0.6, D, 0, 8.5 + 0.6, D + 0.15, 2.4, "#2f2f33")

ax.set_xlim(-8, 48)
ax.set_ylim(-10, 38)
ax.set_zlim(-2, 22)
ax.set_box_aspect((56, 48, 24))
ax.view_init(elev=22, azim=-58)
ax.set_axis_off()
fig.tight_layout(pad=0.2)
fig.savefig("/home/user/-/FACADE_3D_VIEW.png", dpi=200, bbox_inches="tight", facecolor="white")
print("saved FACADE_3D_VIEW.png")

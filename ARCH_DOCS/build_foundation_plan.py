"""Build A-02 FOUNDATION PLAN sheet (DXF, A3, mm).

Coordinates taken EXACTLY from the source drawing:
- Grid lines A-D at x = 0.25 / 4.25 / 8.25 / 12.25 m (column centres)
- Grid lines 1-6 at y = 0.25 / 6.00 / 12.00 / 18.00 / 24.00 / 29.75 m
- Columns 400x400 mm at every grid intersection (A1-D6, 24 columns)
- Exterior wall 200 mm: outer face 0.15-12.35 x 0.15-29.85 m, inner 0.35-12.15 x 0.35-29.65 m
- Building outer size 12.50 x 30.00 m; bays: 4.00 m (x) and 5.75/6/6/6/5.75 m (y)

NOTE: No structural calculations / soil report are available in the source file.
All footing sizes are drawn as PROVISIONAL (typical values) and must be
confirmed by the structural engineer.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arch_helpers import *

doc = new_doc()
msp = doc.modelspace()
SCALE = 150
fb = sheet_frame(doc, "FOUNDATION PLAN", "PROVISIONAL TYPE FOUNDATION PLAN - BASEMENT LEVEL", "A-02", f"1:{SCALE}", "A-02 / 02")

S = 1000.0 / SCALE   # mm on sheet per real meter
def m(v):            # meters -> mm on sheet
    return v * S

OX, OY = 150.0, 78.0
def P(x, y):
    return (OX + m(x), OY + m(y))

# grid lines (real meters)
GX = [0.25, 4.25, 8.25, 12.25]
GY = [0.25, 6.00, 12.00, 18.00, 24.00, 29.75]

# ---------------- grid lines ----------------
for gx in GX:
    x0, x1 = P(gx - 2.5, 0)[0], P(gx + 2.5, 0)[0]
    line(msp, x0, OY, x1, OY + m(30), layer="GRID", lt="CENTER")
for gy in GY:
    y0, y1 = P(0, gy - 2.5)[1], P(0, gy + 2.5)[1]
    line(msp, OX, y0, OX + m(12.5), y1, layer="GRID", lt="CENTER")

# grid bubbles
for i, gx in enumerate(GX):
    bx, _ = P(gx, 0)
    circle(msp, bx, OY + m(30) + 8, 4.0, layer="GRID")
    text(msp, "ABCD"[i], bx, OY + m(30) + 8, height=3.0, layer="GRID", align="c")
for i, gy in enumerate(GY):
    _, by = P(0, gy)
    circle(msp, OX - m(1.0), by, 4.0, layer="GRID")
    text(msp, str(i + 1), OX - m(1.0), by, height=3.0, layer="GRID", align="c")

# ---------------- exterior wall outline ----------------
wx0, wx1 = P(0.15, 0)[0], P(12.35, 0)[0]
wy0, wy1 = P(0, 0.15)[1], P(0, 29.85)[1]
wxi0, wxi1 = P(0.35, 0)[0], P(12.15, 0)[0]
wyi0, wyi1 = P(0, 0.35)[1], P(0, 29.65)[1]

poly(msp, [(wx0, wy0), (wx1, wy0), (wx1, wy1), (wx0, wy1)], layer="WALL_EXT")
poly(msp, [(wxi0, wyi0), (wxi1, wyi0), (wxi1, wyi1), (wxi0, wyi1)], layer="WALL_EXT")
for x_a, x_b in [(wx0, wxi0), (wx1, wxi1)]:
    hatch(msp, [(x_a, wy0), (x_b, wy0), (x_b, wy1), (x_a, wy1)], pattern="AR-CONC", scale=1.0, layer="HATCH")
for y_a, y_b in [(wy0, wyi0), (wy1, wyi1)]:
    hatch(msp, [(wx0, y_a), (wx1, y_a), (wx1, y_b), (wx0, y_b)], pattern="AR-CONC", scale=1.0, layer="HATCH")

# ---------------- columns 400x400 at grid intersections ----------------
for i, gx in enumerate(GX):
    for j, gy in enumerate(GY):
        cx, cy = P(gx, gy)
        half = m(0.40) / 2
        rect(msp, cx - half, cy - half, cx + half, cy + half, layer="COLUMN")
        solid_hatch(msp, [(cx - half, cy - half), (cx + half, cy - half), (cx + half, cy + half), (cx - half, cy + half)], color=6, layer="COLUMN")
        if i > 0 and j > 0:
            text(msp, f"{'ABCD'[i]}{j+1}", cx, cy, height=1.6, layer="COLUMN", align="c")

# ---------------- provisional isolated footings ----------------
FOOT = 1.5
for gx in GX:
    for gy in GY:
        cx, cy = P(gx, gy)
        half = m(FOOT) / 2
        rect(msp, cx - half, cy - half, cx + half, cy + half, layer="WALL_INT", lt="DASHDOT")

# ---------------- perimeter strip footing 600 mm ----------------
b = m(0.6) / 2
poly(msp, [(wx0 - b, wy0 - b), (wx1 + b, wy0 - b), (wx1 + b, wy0), (wx0 - b, wy0)], layer="WALL_INT", lt="DASHDOT")
poly(msp, [(wx0 - b, wy1), (wx1 + b, wy1), (wx1 + b, wy1 + b), (wx0 - b, wy1 + b)], layer="WALL_INT", lt="DASHDOT")
poly(msp, [(wx0 - b, wy0 - b), (wx0, wy0 - b), (wx0, wy1 + b), (wx0 - b, wy1 + b)], layer="WALL_INT", lt="DASHDOT")
poly(msp, [(wx1 + b, wy0 - b), (wx1, wy0 - b), (wx1, wy1 + b), (wx1 + b, wy1 + b)], layer="WALL_INT", lt="DASHDOT")

# ---------------- stair core (informational) ----------------
sx0, sx1 = P(4.45, 0)[0], P(7.05, 0)[0]
sy0, sy1 = P(0, 18.0)[1], P(0, 24.0)[1]
rect(msp, sx0, sy0, sx1, sy1, layer="WALL_INT", lt="DASHED")
text(msp, "STAIR CORE", (sx0 + sx1) / 2, (sy0 + sy1) / 2, height=2.2, layer="WALL_INT", align="c")

# ---------------- basement parking area (informational, dashed) ----------------
px0, px1 = P(0.35, 0)[0], P(3.85, 0)[0]
py0, py1 = P(0, 1.0)[1], P(0, 21.0)[1]
poly(msp, [(px0, py0), (px1, py0), (px1, py1), (px0, py1)], layer="WALL_INT", lt="DOTTED")
text(msp, "BASEMENT PARKING", (px0 + px1) / 2, py0 + (py1 - py0) / 2, height=1.8, layer="WALL_INT", align="c")

# ---------------- dimensions ----------------
x_dim = OX - m(4.0)
for k in range(1, len(GY)):
    dim_v(msp, OY + m(GY[k-1]), OY + m(GY[k]), x_dim, f"{GY[k]-GY[k-1]:.2f}", height=1.8, layer="DIM", ext_to=x_dim - 8)
dim_v(msp, OY, OY + m(30), x_dim - m(1.5), "30.00", height=2.2, layer="DIM", ext_to=x_dim - m(1.5) - 8)

y_dim = OY - m(3.0)
for k in range(1, len(GX)):
    dim_h(msp, P(GX[k-1], 0)[0], P(GX[k], 0)[0], y_dim, "4.00", height=1.8, layer="DIM", ext_to=y_dim - 8)
dim_h(msp, OX, OX + m(12.5), y_dim - m(1.8), "12.50", height=2.2, layer="DIM", ext_to=y_dim - m(1.8) - 8)

# ---------------- notes (left strip) ----------------
nx, ny = 22.0, 272.0
text(msp, "GENERAL NOTES", nx, ny, height=3.2, layer="ACCENT", align="l")
ny -= 8
notes = [
    "1. Prepared from the architectural plans. Grid lines",
    "   A-D at x = 0.25 / 4.25 / 8.25 / 12.25 m; grid lines",
    "   1-6 at y = 0.25 / 6.00 / 12.00 / 18.00 / 24.00 /",
    "   29.75 m (column centres). Bays: 4.00 m (X) and",
    "   5.75 / 6.00 / 6.00 / 6.00 / 5.75 m (Y).",
    "2. Columns 400x400 mm on all grid intersections",
    "   A1-D6 (24 columns); column code = grid line +",
    "   grid number.",
    "3. Footings are drawn as TYPICAL PROVISIONAL isolated",
    "   spread footings 1.50 x 1.50 m under each column and",
    "   a continuous strip footing 600 mm under all exterior",
    "   walls. Sizes and depths MUST be verified by the",
    "   structural engineer against soil bearing capacity",
    "   and superstructure loads before execution.",
    "4. Building outer size 12.50 x 30.00 m; wall 200 mm.",
    "5. Basement parking (grid A-B / 1-3 area) is shown",
    "   for reference; foundations there follow the same",
    "   grid and are not detailed on this sheet.",
]
for n in notes:
    text(msp, n, nx, ny, height=2.0, layer="TEXT", align="l")
    ny -= 3.1

ny -= 6
text(msp, "INFORMATION REQUIRED FOR FINAL DESIGN", nx, ny, height=3.0, layer="ACCENT", align="l")
ny -= 8
req = [
    "- Soil investigation report / bearing capacity",
    "- Structural loading calcs (dead, live, wind, seismic)",
    "- Confirmed foundation type, footing sizes and depths",
    "- Basement depth and ground water table level",
    "- Raft/mat foundation requirement (if any)",
]
for r in req:
    text(msp, r, nx, ny, height=2.0, layer="TEXT", align="l")
    ny -= 3.2

# ---------------- legend + scale (right strip) ----------------
lx, ly = 250.0, 240.0
text(msp, "LEGEND", lx, ly, height=3.2, layer="ACCENT", align="l")
ly -= 8
rect(msp, lx, ly - 3, lx + 7, ly + 3, layer="COLUMN")
solid_hatch(msp, [(lx, ly - 3), (lx + 7, ly - 3), (lx + 7, ly + 3), (lx, ly + 3)], color=6, layer="COLUMN")
text(msp, "COLUMN 400x400 MM", lx + 11, ly, height=2.2, layer="TEXT", align="l")
ly -= 10
rect(msp, lx, ly - 3, lx + 7, ly + 3, layer="WALL_INT", lt="DASHDOT")
text(msp, "FOUNDATION (PROVISIONAL)", lx + 11, ly, height=2.2, layer="TEXT", align="l")
ly -= 10
line(msp, lx, ly - 3, lx + 7, ly - 3, layer="WALL_INT", lt="DASHDOT")
line(msp, lx, ly + 3, lx + 7, ly + 3, layer="WALL_INT", lt="DASHDOT")
text(msp, "STRIP FOUNDATION 600 MM (PROV.)", lx + 11, ly, height=2.2, layer="TEXT", align="l")
ly -= 10
line(msp, lx, ly, lx + 7, ly, layer="WALL_EXT")
text(msp, "EXTERIOR WALL 200 MM", lx + 11, ly, height=2.2, layer="TEXT", align="l")
ly -= 10
line(msp, lx, ly, lx + 7, ly, layer="GRID", lt="CENTER")
text(msp, "GRID LINE", lx + 11, ly, height=2.2, layer="TEXT", align="l")
ly -= 10
line(msp, lx, ly, lx + 7, ly, layer="WALL_INT", lt="DASHED")
text(msp, "STAIR CORE (INFO)", lx + 11, ly, height=2.2, layer="TEXT", align="l")
ly -= 10
line(msp, lx, ly, lx + 7, ly, layer="WALL_INT", lt="DOTTED")
text(msp, "BASEMENT PARKING (INFO)", lx + 11, ly, height=2.2, layer="TEXT", align="l")
ly -= 12
text(msp, "SCALE 1:150", lx, ly, height=2.6, layer="ACCENT", align="l")

doc.saveas("/home/user/-/FOUNDATION_PLAN/FOUNDATION_PLAN.dxf")
print("saved FOUNDATION_PLAN/FOUNDATION_PLAN.dxf")

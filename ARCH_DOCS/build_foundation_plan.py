"""Build A-02 FOUNDATION PLAN sheet (DXF, A3, mm).

Based on the architectural/structural data extracted from the project DWG/DXF:
- Building footprint: 12.50 m (X, 3 bays @ 4.00 m) x 30.00 m (Y, 5 bays @ 6.00 m)
- Grid lines A-D (X) and 1-6 (Y); columns 400x400 mm at every grid intersection
- External walls 200 mm; basement parking ramp (informational)

NOTE: No structural calculations / soil report are available in the source file.
All footing sizes are therefore drawn as PROVISIONAL (typical values) and are
clearly marked to be confirmed by the structural engineer.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arch_helpers import *

doc = new_doc()
msp = doc.modelspace()
SCALE = 150  # 1:150
fb = sheet_frame(doc, "FOUNDATION PLAN", "PROVISIONAL TYPE FOUNDATION PLAN - BASEMENT LEVEL", "A-02", f"1:{SCALE}", "A-02 / 01")

# ---------------- geometry ----------------
GX = [0, 4000, 8000, 12000]        # grid A B C D (mm)
GY = [0, 6000, 12000, 18000, 24000, 30000]  # grid 1-6 (mm)
COLSZ = 400
FOOT = 1500
SPW = 600
EXT_W = 200

S = 1000.0 / SCALE   # mm on sheet per real meter
def s(v):            # v in real mm -> mm on sheet
    return v / 1000.0 * S

OX, OY = 145.0, 73.0
def P(x, y):
    return (OX + s(x), OY + s(y))

# ---------------- grid lines ----------------
for gx in GX:
    x0, x1 = P(gx - 2000, 0)[0], P(gx + 2000, 0)[0]
    line(msp, x0, OY, x1, OY + s(30000), layer="GRID", lt="CENTER")
for gy in GY:
    y0, y1 = P(0, gy - 2000)[1], P(0, gy + 2000)[1]
    line(msp, OX, y0, OX + s(12000), y1, layer="GRID", lt="CENTER")

# grid bubbles
for i, gx in enumerate(GX):
    bx, _ = P(gx, 0)
    circle(msp, bx, OY + s(30000) + 9, 4.0, layer="GRID")
    text(msp, "ABCD"[i], bx, OY + s(30000) + 9, height=3.0, layer="GRID", align="c")
for i, gy in enumerate(GY):
    _, by = P(0, gy)
    circle(msp, OX - s(1000), by, 4.0, layer="GRID")
    text(msp, str(i + 1), OX - s(1000), by, height=3.0, layer="GRID", align="c")

# ---------------- exterior wall outline (source: outer 150-12350, inner 350-12150) ----------------
wx0, wx1 = P(150, 0)[0], P(12350, 0)[0]
wy0, wy1 = P(0, 150)[1], P(0, 29850)[1]
wxi0, wxi1 = P(350, 0)[0], P(12150, 0)[0]
wyi0, wyi1 = P(0, 350)[1], P(0, 29650)[1]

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
        half = s(COLSZ) / 2
        rect(msp, cx - half, cy - half, cx + half, cy + half, layer="COLUMN")
        solid_hatch(msp, [(cx - half, cy - half), (cx + half, cy - half), (cx + half, cy + half), (cx - half, cy + half)], color=6, layer="COLUMN")
        if i > 0 and j > 0:
            text(msp, f"{'ABCD'[i]}{j+1}", cx, cy, height=1.6, layer="COLUMN", align="c")

# ---------------- provisional isolated footings ----------------
for i, gx in enumerate(GX):
    for j, gy in enumerate(GY):
        cx, cy = P(gx, gy)
        half = s(FOOT) / 2
        rect(msp, cx - half, cy - half, cx + half, cy + half, layer="WALL_INT", lt="DASHDOT")

# ---------------- perimeter strip footing 600 mm ----------------
b = s(SPW) / 2
poly(msp, [(wx0 - b, wy0 - b), (wx1 + b, wy0 - b), (wx1 + b, wy0), (wx0 - b, wy0)], layer="WALL_INT", lt="DASHDOT")
poly(msp, [(wx0 - b, wy1), (wx1 + b, wy1), (wx1 + b, wy1 + b), (wx0 - b, wy1 + b)], layer="WALL_INT", lt="DASHDOT")
poly(msp, [(wx0 - b, wy0 - b), (wx0, wy0 - b), (wx0, wy1 + b), (wx0 - b, wy1 + b)], layer="WALL_INT", lt="DASHDOT")
poly(msp, [(wx1 + b, wy0 - b), (wx1, wy0 - b), (wx1, wy1 + b), (wx1 + b, wy1 + b)], layer="WALL_INT", lt="DASHDOT")

# ---------------- stair core (informational) ----------------
sx0, sx1 = P(4450, 0)[0], P(7050, 0)[0]
sy0, sy1 = P(0, 18000)[1], P(0, 24000)[1]
rect(msp, sx0, sy0, sx1, sy1, layer="WALL_INT", lt="DASHED")
text(msp, "STAIR CORE", (sx0 + sx1) / 2, (sy0 + sy1) / 2, height=2.2, layer="WALL_INT", align="c")

# ---------------- dimensions ----------------
x_dim = OX - s(4000)
for k in range(1, len(GY)):
    dim_v(msp, OY + s(GY[k-1]), OY + s(GY[k]), x_dim, "6000", height=1.8, layer="DIM", ext_to=x_dim - 8)
dim_v(msp, OY, OY + s(30000), x_dim - s(1500), "30000", height=2.2, layer="DIM", ext_to=x_dim - s(1500) - 8)

y_dim = OY - s(3000)
for k in range(1, len(GX)):
    dim_h(msp, P(GX[k-1], 0)[0], P(GX[k], 0)[0], y_dim, "4000", height=1.8, layer="DIM", ext_to=y_dim - 8)
dim_h(msp, OX, OX + s(12000), y_dim - s(1800), "12000", height=2.2, layer="DIM", ext_to=y_dim - s(1800) - 8)

# ---------------- notes (left strip) ----------------
nx, ny = 22.0, 272.0
text(msp, "GENERAL NOTES", nx, ny, height=3.2, layer="ACCENT", align="l")
ny -= 8
notes = [
    "1. Prepared from the architectural plans: grid A-D x 1-6,",
    "    columns 400x400 mm, exterior wall 200 mm.",
    "2. Footings are drawn as TYPICAL provisional isolated spread",
    "    footings 1.50 x 1.50 m under each column and continuous",
    "    strip footing 600 mm under all exterior walls. Sizes and",
    "    depths MUST be verified by the structural engineer against",
    "    soil bearing capacity and superstructure loads before",
    "    execution.",
    "3. Columns are located on all grid intersections A1-D6",
    "    (24 columns); column code = grid line + grid number.",
    "4. Grid: A at x=0, D at x=12.00 m; lines 1-6 at 0/6/12/18/",
    "    24/30 m. Building outer size 12.50 x 30.00 m.",
    "5. Basement parking ramp (grid A-B / 1-3 area) follows the",
    "    same grid; foundations there are not detailed on this sheet.",
]
for n in notes:
    text(msp, n, nx, ny, height=2.0, layer="TEXT", align="l")
    ny -= 3.1

# ---------------- required information panel ----------------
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
ly -= 12
text(msp, "SCALE 1:150", lx, ly, height=2.6, layer="ACCENT", align="l")

doc.saveas("/home/user/-/A-02_FOUNDATION_PLAN.dxf")
print("saved A-02_FOUNDATION_PLAN.dxf")

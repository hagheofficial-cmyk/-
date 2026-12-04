"""Build A-03 FACADE ELEVATION sheet (DXF, A3, mm) - 2D elevations + embedded 3D view.

Facade design (new, from scratch) for the building from the project file:
- footprint 12.50 x 30.00 m, 5 floors above ground (LEVEL 00..04) + parapet
- openings taken from the architectural floor plans (window rhythm, corner glazing)
- floor heights ASSUMED (ground 3.40 m, floors 1-4 3.20 m, parapet 0.90 m) - flagged
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arch_helpers import *

doc = new_doc()
msp = doc.modelspace()
SCALE = 160
fb = sheet_frame(doc, "FACADE DESIGN - ELEVATIONS", "MAIN ELEVATION (NORTH) + SIDE ELEVATION (EAST) + 3D VIEW", "A-03", f"1:{SCALE}", "A-03 / 01")

S = 1000.0 / SCALE          # mm on sheet per real meter
def m(v):                   # meters -> mm on sheet
    return v * S

# ---------------- materials ----------------
def swatch(x, y, w, h, kind):
    if kind == "stone":
        hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], pattern="ANSI31", scale=2.5, layer="HATCH", color=8)
    elif kind == "plaster":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=234, layer="HATCH")
    elif kind == "timber":
        hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], pattern="ANSI32", scale=1.2, layer="HATCH", color=130)
    elif kind == "glass":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=190, layer="HATCH")
        line(msp, x, y, x + w, y, layer="HATCH")
        line(msp, x, y + h, x + w, y + h, layer="HATCH")
    elif kind == "metal":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=60, layer="HATCH")
    elif kind == "roof":
        hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], pattern="ANSI31", scale=1.5, layer="HATCH", color=120)

def draw_window(ox, oy, x_m, y_base_m, w_m, h_m):
    """Window on elevation: dark frame + glass + mullions."""
    x0, y0 = ox + m(x_m), oy + m(y_base_m)
    x1, y1 = ox + m(x_m + w_m), oy + m(y_base_m + h_m)
    solid_hatch(msp, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=190, layer="HATCH")
    rect(msp, x0, y0, x1, y1, layer="WALL_INT")
    line(msp, (x0 + x1) / 2, y0, (x0 + x1) / 2, y1, layer="WALL_INT")
    line(msp, x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, layer="WALL_INT")

def draw_glazing(ox, oy, x0_m, y0_m, x1_m, y1_m, mull=0.45):
    x0, y0 = ox + m(x0_m), oy + m(y0_m)
    x1, y1 = ox + m(x1_m), oy + m(y1_m)
    solid_hatch(msp, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=190, layer="HATCH")
    rect(msp, x0, y0, x1, y1, layer="WALL_INT")
    xx = x0 + m(mull)
    while xx < x1 - 1:
        line(msp, xx, y0, xx, y1, layer="WALL_INT")
        xx += m(mull)

def level_tags(x_tag, levels, y0_sheet):
    for lv in levels:
        y = y0_sheet + m(lv)
        circle(msp, x_tag, y, 3.2, layer="NOTES")
        text(msp, f"+{lv:.2f}", x_tag, y, height=1.9, layer="NOTES", align="c")

LEVELS = [0.0, 3.40, 6.60, 9.80, 13.00, 16.20, 17.10]  # floor lines + roof slab + parapet top

# ============================================================
# ELEVATION A - NORTH (30.00 m side), base at (30, 130)
# ============================================================
OX, OY = 30.0, 130.0

# stone plinth
hatch(msp, [(OX, OY), (OX + m(30), OY), (OX + m(30), OY + m(1.2)), (OX, OY + m(1.2))], pattern="ANSI31", scale=3.0, layer="HATCH", color=8)
rect(msp, OX, OY, OX + m(30), OY + m(1.2), layer="WALL_EXT")
# plaster wall body
solid_hatch(msp, [(OX, OY + m(1.2)), (OX + m(30), OY + m(1.2)), (OX + m(30), OY + m(16.2)), (OX, OY + m(16.2))], color=234, layer="HATCH")
rect(msp, OX, OY + m(1.2), OX + m(30), OY + m(16.2), layer="WALL_EXT")
# timber pilasters at grid 1-6 (x = 0,6,12,18,24,30 m)
for gx in [0, 6, 12, 18, 24, 30]:
    px = OX + m(gx - 0.15)
    pw = m(0.30)
    hatch(msp, [(px, OY + m(1.2)), (px + pw, OY + m(1.2)), (px + pw, OY + m(16.2)), (px, OY + m(16.2))], pattern="ANSI32", scale=1.2, layer="HATCH", color=130)
    rect(msp, px, OY + m(1.2), px + pw, OY + m(16.2), layer="WALL_EXT")

# windows: ground floor 2.4 / 10.4 ; floors 1-4: 2.3 / 6.3 / 10.3
def fin(ox, oy, x_m, y_top_m):
    fx0, fx1 = ox + m(x_m - 1.1), ox + m(x_m + 1.1)
    fy0, fy1 = oy + m(y_top_m), oy + m(y_top_m + 0.22)
    solid_hatch(msp, [(fx0, fy0), (fx1, fy0), (fx1, fy1), (fx0, fy1)], color=150, layer="HATCH")
    rect(msp, fx0, fy0, fx1, fy1, layer="WALL_INT")

draw_window(OX, OY, 2.4, 0.9, 1.8, 1.5); fin(OX, OY, 2.4, 2.40)
draw_window(OX, OY, 10.4, 0.9, 1.8, 1.5); fin(OX, OY, 10.4, 2.40)
for k, lev in enumerate(LEVELS[1:5], start=1):
    for xw in (2.3, 6.3, 10.3):
        draw_window(OX, OY, xw, lev + 0.9, 1.8, 1.5)
        fin(OX, OY, xw, lev + 2.40)

# floor slab lines
for lev in LEVELS[:6]:
    line(msp, OX, OY + m(lev), OX + m(30), OY + m(lev), layer="WALL_INT")
# parapet
solid_hatch(msp, [(OX, OY + m(16.2)), (OX + m(30), OY + m(16.2)), (OX + m(30), OY + m(17.1)), (OX, OY + m(17.1))], color=120, layer="HATCH")
rect(msp, OX, OY + m(16.2), OX + m(30), OY + m(17.1), layer="WALL_EXT")
line(msp, OX, OY + m(17.1), OX + m(30), OY + m(17.1), layer="WALL_EXT")

level_tags(OX + 4, LEVELS, OY)
for gx in [0, 6, 12, 18, 24, 30]:
    circle(msp, OX + m(gx), OY, 3.6, layer="GRID")
    text(msp, str([0, 6, 12, 18, 24, 30].index(gx) + 1), OX + m(gx), OY, height=1.8, layer="GRID", align="c")

# dimensions
for k in range(1, len(LEVELS)):
    dim_v(msp, OY + m(LEVELS[k-1]), OY + m(LEVELS[k]), 20, f"{LEVELS[k]-LEVELS[k-1]:.2f}", height=1.8, layer="DIM", ext_to=13)
dim_v(msp, OY, OY + m(17.10), 12, "17.10", height=2.2, layer="DIM", ext_to=8)
for k in range(1, 6):
    dim_h(msp, OX + m((k-1)*6), OX + m(k*6), OY - m(1.4), "6.00", height=1.8, layer="DIM", ext_to=OY - m(1.4) - 7)
dim_h(msp, OX, OX + m(30), OY - m(2.6), "30.00", height=2.2, layer="DIM", ext_to=OY - m(2.6) - 7)

text(msp, "ELEVATION A - NORTH FACING (30.00 M SIDE)", OX + m(15), OY + m(18.2), height=3.2, layer="ACCENT", align="c")

# ============================================================
# ELEVATION B - EAST (12.50 m side), base at (240, 130)
# ============================================================
OX2, OY2 = 240.0, 130.0
hatch(msp, [(OX2, OY2), (OX2 + m(12.5), OY2), (OX2 + m(12.5), OY2 + m(1.2)), (OX2, OY2 + m(1.2))], pattern="ANSI31", scale=3.0, layer="HATCH", color=8)
rect(msp, OX2, OY2, OX2 + m(12.5), OY2 + m(1.2), layer="WALL_EXT")
solid_hatch(msp, [(OX2, OY2 + m(1.2)), (OX2 + m(12.5), OY2 + m(1.2)), (OX2 + m(12.5), OY2 + m(16.2)), (OX2, OY2 + m(16.2))], color=234, layer="HATCH")
rect(msp, OX2, OY2 + m(1.2), OX2 + m(12.5), OY2 + m(16.2), layer="WALL_EXT")

# pilasters at grid A-C (x = 0,4,8 m); grid D zone is glazed corner
for gx in [0, 4, 8]:
    px = OX2 + m(gx - 0.15)
    pw = m(0.30)
    hatch(msp, [(px, OY2 + m(1.2)), (px + pw, OY2 + m(1.2)), (px + pw, OY2 + m(16.2)), (px, OY2 + m(16.2))], pattern="ANSI32", scale=1.2, layer="HATCH", color=130)
    rect(msp, px, OY2 + m(1.2), px + pw, OY2 + m(16.2), layer="WALL_EXT")

# corner glazing on all 5 floors, projecting beyond wall
for k, lev in enumerate(LEVELS[0:5]):
    top = lev + (3.40 if k == 0 else 3.20)
    draw_glazing(OX2, OY2, 8.45, lev + 0.05, 12.55, top - 0.05, mull=0.45)
# metal fins at glazing edge (x 12.55-12.75)
for k, lev in enumerate(LEVELS[0:5]):
    top = lev + (3.40 if k == 0 else 3.20)
    fx0, fx1 = OX2 + m(12.55), OX2 + m(12.75)
    solid_hatch(msp, [(fx0, OY2 + m(lev + 0.05)), (fx1, OY2 + m(lev + 0.05)), (fx1, OY2 + m(top - 0.05)), (fx0, OY2 + m(top - 0.05))], color=60, layer="HATCH")

for lev in LEVELS[:6]:
    line(msp, OX2, OY2 + m(lev), OX2 + m(12.5), OY2 + m(lev), layer="WALL_INT")
solid_hatch(msp, [(OX2, OY2 + m(16.2)), (OX2 + m(12.5), OY2 + m(16.2)), (OX2 + m(12.5), OY2 + m(17.1)), (OX2, OY2 + m(17.1))], color=120, layer="HATCH")
rect(msp, OX2, OY2 + m(16.2), OX2 + m(12.5), OY2 + m(17.1), layer="WALL_EXT")
line(msp, OX2, OY2 + m(17.1), OX2 + m(12.5), OY2 + m(17.1), layer="WALL_EXT")

level_tags(OX2 + 4, LEVELS, OY2)
for gx in [0, 4, 8, 12]:
    circle(msp, OX2 + m(gx), OY2, 3.6, layer="GRID")
    text(msp, "ABCD"[[0, 4, 8, 12].index(gx)], OX2 + m(gx), OY2, height=1.8, layer="GRID", align="c")

for k in range(1, len(LEVELS)):
    dim_v(msp, OY2 + m(LEVELS[k-1]), OY2 + m(LEVELS[k]), 230, f"{LEVELS[k]-LEVELS[k-1]:.2f}", height=1.8, layer="DIM", ext_to=223)
dim_v(msp, OY2, OY2 + m(17.10), 224, "17.10", height=2.2, layer="DIM", ext_to=218)
dim_h(msp, OX2, OX2 + m(12.5), OY2 - m(1.4), "12.50", height=1.8, layer="DIM", ext_to=OY2 - m(1.4) - 7)
for gx in [0, 4, 8]:
    dim_h(msp, OX2 + m(gx), OX2 + m(gx + 4), OY2 - m(2.6), "4.00", height=1.8, layer="DIM", ext_to=OY2 - m(2.6) - 7)

text(msp, "ELEVATION B - EAST FACING (12.50 M SIDE)", OX2 + m(6.25), OY2 + m(18.2), height=3.2, layer="ACCENT", align="c")

# ============================================================
# 3D view image
# ============================================================
add_image(doc, "/home/user/-/FACADE_3D_VIEW.png", (26, 20), (100, 100))
rect(msp, 25.5, 19.5, 127, 121, layer="FRAME", lt="DASHED")
text(msp, "3D VIEW - PERSPECTIVE (NOT TO SCALE)", 76, 124, height=2.8, layer="ACCENT", align="c")

# ============================================================
# Material legend (panel 135..235, y 20..120)
# ============================================================
lx, ly = 140.0, 105.0
text(msp, "MATERIAL LEGEND", lx, ly, height=3.2, layer="ACCENT", align="l")
ly -= 10
items = [
    ("stone", "STONE BASE - NATURAL STONE, DARK"),
    ("plaster", "WALL - MINERAL RENDER, WARM OFF-WHITE"),
    ("timber", "PILASTERS - VERTICAL TIMBER CLADDING"),
    ("glass", "GLAZING - DOUBLE GLAZING LOW-E"),
    ("metal", "METAL - DARK ANODIZED ALUMINUM FINS"),
    ("roof", "ROOF - PARAPET WITH METALLIC COPING"),
]
for kind, name in items:
    swatch(lx, ly, 9, 7, kind)
    text(msp, name, lx + 13, ly + 3.2, height=2.2, layer="TEXT", align="l")
    ly -= 13

# ============================================================
# Notes (panel right of elevation B: x 322..412, y 130..283)
# ============================================================
nx, ny = 324.0, 276.0
text(msp, "DESIGN CONCEPT & NOTES", nx, ny, height=3.0, layer="ACCENT", align="l")
ny -= 9
notes = [
    "CONCEPT: A contemporary facade combining a",
    "solid stone base, warm timber vertical rhythm",
    "and a modern glazed corner. Horizontal sun-breaker",
    "fins above upper-floor openings control solar gain",
    "and give the long elevation a calm cadence aligned",
    "with the structural grid (1-6 north, A-D east).",
    "The corner glazed band (east side) connects the",
    "living areas with the view and brings light deep",
    "into the plan.",
    "",
    "1. Openings follow the architectural floor plans;",
    "   window widths follow plan dimensions.",
    "2. FLOOR HEIGHTS ASSUMED: ground 3.40 m, floors",
    "   1-4 3.20 m, parapet 0.90 m - TO BE CONFIRMED.",
    "3. Window heights assumed 1.50 m, sill 0.90 m.",
    "4. Materials/colours are design proposals for",
    "   coordination with client and authorities.",
]
for n in notes:
    text(msp, n, nx, ny, height=1.9, layer="TEXT", align="l")
    ny -= 2.95

doc.saveas("/home/user/-/A-03_FACADE_ELEVATION.dxf")
print("saved A-03_FACADE_ELEVATION.dxf")

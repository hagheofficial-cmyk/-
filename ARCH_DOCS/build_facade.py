"""Build A-03 FACADE ELEVATION sheet (DXF, A3, mm) - 2D elevations + 3D view.

CORRECTED orientation, exactly per the architectural floor plans:
- ELEVATION A: 30.00 m side (long facade, x=12.5 wall) -> glazed band at Y 18-21.4 m
- ELEVATION B: 12.50 m side (y=30 wall)          -> 3 windows per upper floor
- ELEVATION C: 12.50 m side (y=0 wall, entrance) -> entrance door at X 8.5 m
Floor heights ASSUMED (ground 3.40 m, upper 3.20 m, parapet 0.90 m) - flagged.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arch_helpers import *

doc = new_doc()
msp = doc.modelspace()
SCALE = 150
fb = sheet_frame(doc, "FACADE DESIGN - ELEVATIONS", "LONG FACADE (30 M) + TWO SHORT FACADES (12.5 M) + 3D VIEW", "A-03", f"1:{SCALE}", "A-03 / 02")

S = 1000.0 / SCALE
def m(v):
    return v * S

LEVELS = [0.0, 3.40, 6.60, 9.80, 13.00, 16.20, 17.10]

# ---------------- shared elevation builder ----------------
def draw_elevation(ox, oy, width_m, kind):
    """kind: 'long' (30m, glazing band), 'windows' (12.5m, window rhythm),
    'entrance' (12.5m, door)."""
    # stone plinth
    hatch(msp, [(ox, oy), (ox + m(width_m), oy), (ox + m(width_m), oy + m(1.2)), (ox, oy + m(1.2))], pattern="ANSI31", scale=3.0, layer="HATCH", color=8)
    rect(msp, ox, oy, ox + m(width_m), oy + m(1.2), layer="WALL_EXT")
    # plaster wall body
    solid_hatch(msp, [(ox, oy + m(1.2)), (ox + m(width_m), oy + m(1.2)), (ox + m(width_m), oy + m(16.2)), (ox, oy + m(16.2))], color=234, layer="HATCH")
    rect(msp, ox, oy + m(1.2), ox + m(width_m), oy + m(16.2), layer="WALL_EXT")
    # slab lines
    for lev in LEVELS[:6]:
        line(msp, ox, oy + m(lev), ox + m(width_m), oy + m(lev), layer="WALL_INT")
    # parapet
    solid_hatch(msp, [(ox, oy + m(16.2)), (ox + m(width_m), oy + m(16.2)), (ox + m(width_m), oy + m(17.1)), (ox, oy + m(17.1))], color=120, layer="HATCH")
    rect(msp, ox, oy + m(16.2), ox + m(width_m), oy + m(17.1), layer="WALL_EXT")
    line(msp, ox, oy + m(17.1), ox + m(width_m), oy + m(17.1), layer="WALL_EXT")
    # level tags (left end, inside elevation)
    for lv in LEVELS:
        y = oy + m(lv)
        circle(msp, ox + 4, y, 3.0, layer="NOTES")
        text(msp, f"+{lv:.2f}", ox + 4, y, height=1.8, layer="NOTES", align="c")

    if kind == "long":
        # pilasters at grid 1,2,3,5,6 (skip 4 - glazed zone)
        for gy in [0, 6, 12, 24, 30]:
            px = ox + m(gy - 0.15)
            pw = m(0.30)
            hatch(msp, [(px, oy + m(1.2)), (px + pw, oy + m(1.2)), (px + pw, oy + m(16.2)), (px, oy + m(16.2))], pattern="ANSI32", scale=1.2, layer="HATCH", color=130)
            rect(msp, px, oy + m(1.2), px + pw, oy + m(16.2), layer="WALL_EXT")
        # glazed band Y 18-21.4 on every floor
        for k in range(5):
            top = LEVELS[k] + (3.40 if k == 0 else 3.20)
            x0, x1 = ox + m(18.0), ox + m(21.4)
            y0, y1 = oy + m(LEVELS[k] + 0.05), oy + m(top - 0.05)
            solid_hatch(msp, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=190, layer="HATCH")
            rect(msp, x0, y0, x1, y1, layer="WALL_INT")
            # vertical mullions
            xx = x0 + m(0.45)
            while xx < x1 - 1:
                line(msp, xx, y0, xx, y1, layer="WALL_INT")
                xx += m(0.45)
            # metal fins on outer edge (projecting)
            fx0, fx1 = ox + m(21.4), ox + m(21.7)
            solid_hatch(msp, [(fx0, y0), (fx1, y0), (fx1, y1), (fx0, y1)], color=60, layer="HATCH")
        # grid bubbles at grid lines 1-6
        for i, gy in enumerate([0, 6, 12, 18, 24, 30]):
            circle(msp, ox + m(gy), oy, 3.4, layer="GRID")
            text(msp, str(i + 1), ox + m(gy), oy, height=1.7, layer="GRID", align="c")
    elif kind == "windows":
        # pilasters at grid A-D (x = 0,4,8,12)
        for gx in [0, 4, 8, 12]:
            px = ox + m(gx - 0.15)
            pw = m(0.30)
            hatch(msp, [(px, oy + m(1.2)), (px + pw, oy + m(1.2)), (px + pw, oy + m(16.2)), (px, oy + m(16.2))], pattern="ANSI32", scale=1.2, layer="HATCH", color=130)
            rect(msp, px, oy + m(1.2), px + pw, oy + m(16.2), layer="WALL_EXT")
        def win(x_m, y_base_m):
            x0, y0 = ox + m(x_m), oy + m(y_base_m)
            x1, y1 = ox + m(x_m + 1.8), oy + m(y_base_m + 1.5)
            solid_hatch(msp, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=190, layer="HATCH")
            rect(msp, x0, y0, x1, y1, layer="WALL_INT")
            line(msp, (x0 + x1) / 2, y0, (x0 + x1) / 2, y1, layer="WALL_INT")
            line(msp, x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, layer="WALL_INT")
        def fin(x_m, y_top_m):
            fx0, fx1 = ox + m(x_m - 1.1), ox + m(x_m + 1.1)
            fy0, fy1 = oy + m(y_top_m), oy + m(y_top_m + 0.22)
            solid_hatch(msp, [(fx0, fy0), (fx1, fy0), (fx1, fy1), (fx0, fy1)], color=150, layer="HATCH")
            rect(msp, fx0, fy0, fx1, fy1, layer="WALL_INT")
        win(2.4, 0.9); fin(2.4, 2.40)
        win(10.4, 0.9); fin(10.4, 2.40)
        for k, lev in enumerate(LEVELS[1:5], start=1):
            for xw in (2.3, 6.3, 10.3):
                win(xw, lev + 0.9)
                fin(xw, lev + 2.40)
        for i, gx in enumerate([0, 4, 8, 12]):
            circle(msp, ox + m(gx), oy, 3.4, layer="GRID")
            text(msp, "ABCD"[i], ox + m(gx), oy, height=1.7, layer="GRID", align="c")
    elif kind == "entrance":
        # pilasters at grid A-D
        for gx in [0, 4, 8, 12]:
            px = ox + m(gx - 0.15)
            pw = m(0.30)
            hatch(msp, [(px, oy + m(1.2)), (px + pw, oy + m(1.2)), (px + pw, oy + m(16.2)), (px, oy + m(16.2))], pattern="ANSI32", scale=1.2, layer="HATCH", color=130)
            rect(msp, px, oy + m(1.2), px + pw, oy + m(16.2), layer="WALL_EXT")
        # entrance door at x 8.5, ground floor
        x0, x1 = ox + m(8.5 - 0.6), ox + m(8.5 + 0.6)
        y0, y1 = oy, oy + m(2.4)
        solid_hatch(msp, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=60, layer="HATCH")
        rect(msp, x0, y0, x1, y1, layer="WALL_EXT")
        # canopy
        cx0, cx1 = ox + m(8.5 - 0.9), ox + m(8.5 + 0.9)
        solid_hatch(msp, [(cx0, y1), (cx1, y1), (cx1, y1 + m(0.25)), (cx0, y1 + m(0.25))], color=150, layer="HATCH")
        rect(msp, cx0, y1, cx1, y1 + m(0.25), layer="WALL_INT")
        text(msp, "ENTRY", (x0 + x1) / 2, y0 - m(0.5), height=2.0, layer="ACCENT", align="c")
        for i, gx in enumerate([0, 4, 8, 12]):
            circle(msp, ox + m(gx), oy, 3.4, layer="GRID")
            text(msp, "ABCD"[i], ox + m(gx), oy, height=1.7, layer="GRID", align="c")

# ---------------- ELEVATION A: long facade, 30.00 m ----------------
OXA, OYA = 20.0, 135.0
draw_elevation(OXA, OYA, 30.0, "long")
text(msp, "ELEVATION A - LONG FACADE (30.00 M SIDE)", OXA + m(15), OYA + m(18.2), height=3.0, layer="ACCENT", align="c")
# dims: horizontal bays (5.75/6/6/6/5.75)
for k, (g0, g1) in enumerate([(0, 5.75), (5.75, 11.75), (11.75, 17.75), (17.75, 23.75), (23.75, 29.5)]):
    dim_h(msp, OXA + m(g0), OXA + m(g1), OYA - m(1.4), f"{g1-g0:.2f}", height=1.7, layer="DIM", ext_to=OYA - m(1.4) - 7)
dim_h(msp, OXA, OXA + m(30), OYA - m(2.6), "30.00", height=2.1, layer="DIM", ext_to=OYA - m(2.6) - 7)
# vertical dims (floor heights) on the left
dxA = OXA - m(1.0)
for k in range(1, len(LEVELS)):
    dim_v(msp, OYA + m(LEVELS[k-1]), OYA + m(LEVELS[k]), dxA, f"{LEVELS[k]-LEVELS[k-1]:.2f}", height=1.7, layer="DIM", ext_to=dxA - 6)
dim_v(msp, OYA, OYA + m(17.10), dxA - m(1.5), "17.10", height=2.1, layer="DIM", ext_to=dxA - m(1.5) - 6)

# ---------------- ELEVATION B: short facade, 12.50 m (windows) ----------------
OXB, OYB = 232.0, 135.0
draw_elevation(OXB, OYB, 12.5, "windows")
text(msp, "ELEVATION B - SHORT FACADE (12.50 M SIDE)", OXB + m(6.25), OYB + m(18.2), height=2.8, layer="ACCENT", align="c")
dim_h(msp, OXB, OXB + m(12.5), OYB - m(1.4), "12.50", height=1.7, layer="DIM", ext_to=OYB - m(1.4) - 7)
dxB = OXB - m(1.0)
for k in range(1, len(LEVELS)):
    dim_v(msp, OYB + m(LEVELS[k-1]), OYB + m(LEVELS[k]), dxB, f"{LEVELS[k]-LEVELS[k-1]:.2f}", height=1.7, layer="DIM", ext_to=dxB - 6)

# ---------------- ELEVATION C: short facade, 12.50 m (entrance) ----------------
OXC, OYC = 322.7, 135.0
draw_elevation(OXC, OYC, 12.5, "entrance")
text(msp, "ELEVATION C - ENTRANCE FACADE (12.50 M SIDE)", OXC + m(6.25), OYC + m(18.2), height=2.6, layer="ACCENT", align="c")
dim_h(msp, OXC, OXC + m(12.5), OYC - m(1.4), "12.50", height=1.7, layer="DIM", ext_to=OYC - m(1.4) - 7)

# ---------------- 3D view image ----------------
add_image(doc, "/home/user/-/FACADE_3D_VIEW.png", (28, 20), (100, 100))
rect(msp, 27.5, 19.5, 129, 121, layer="FRAME", lt="DASHED")
text(msp, "3D VIEW - PERSPECTIVE (NOT TO SCALE)", 78, 124, height=2.8, layer="ACCENT", align="c")

# ---------------- material legend ----------------
lx, ly = 140.0, 108.0
text(msp, "MATERIAL LEGEND", lx, ly, height=3.0, layer="ACCENT", align="l")
ly -= 9
items = [
    ("stone", "STONE BASE - NATURAL STONE, DARK"),
    ("plaster", "WALL - MINERAL RENDER, WARM OFF-WHITE"),
    ("timber", "PILASTERS - VERTICAL TIMBER CLADDING"),
    ("glass", "GLAZING - DOUBLE GLAZING LOW-E"),
    ("metal", "METAL - DARK ANODIZED ALUMINUM FINS"),
    ("roof", "ROOF - PARAPET WITH METALLIC COPING"),
]
def swatch(x, y, w, h, kind):
    if kind == "stone":
        hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], pattern="ANSI31", scale=2.5, layer="HATCH", color=8)
    elif kind == "plaster":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=234, layer="HATCH")
    elif kind == "timber":
        hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], pattern="ANSI32", scale=1.2, layer="HATCH", color=130)
    elif kind == "glass":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=190, layer="HATCH")
    elif kind == "metal":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=60, layer="HATCH")
    elif kind == "roof":
        hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], pattern="ANSI31", scale=1.5, layer="HATCH", color=120)
for kind, name in items:
    swatch(lx, ly, 9, 7, kind)
    text(msp, name, lx + 13, ly + 3.0, height=2.1, layer="TEXT", align="l")
    ly -= 12

# ---------------- concept (above title block) ----------------
nx, ny = 250.0, 118.0
text(msp, "DESIGN CONCEPT", nx, ny, height=2.9, layer="ACCENT", align="l")
ny -= 7
concept = [
    "Contemporary facade: dark stone base, warm timber",
    "vertical rhythm and a modern glazed corner on the long",
    "30 m facade. Horizontal sun-breaker fins above openings",
    "control solar gain; rhythm aligns with the structural grid.",
]
for c in concept:
    text(msp, c, nx, ny, height=1.9, layer="TEXT", align="l")
    ny -= 2.9

# ---------------- notes (bottom right, above inner frame) ----------------
nx, ny = 250.0, 50.0
text(msp, "NOTES", nx, ny, height=2.8, layer="ACCENT", align="l")
ny -= 6
notes = [
    "1. Openings (glazing / windows / door) are located per",
    "   the architectural floor plans; widths follow plan dims.",
    "2. FLOOR HEIGHTS ASSUMED: ground 3.40 m, floors 1-4",
    "   3.20 m, parapet 0.90 m - TO BE CONFIRMED.",
    "3. Window heights assumed 1.50 m, sill 0.90 m.",
    "4. Materials/colours are design proposals for coordination",
    "   with client and authorities.",
]
for n in notes:
    text(msp, n, nx, ny, height=1.9, layer="TEXT", align="l")
    ny -= 2.9

doc.saveas("/home/user/-/A-03_FACADE_ELEVATION.dxf")
print("saved A-03_FACADE_ELEVATION.dxf")

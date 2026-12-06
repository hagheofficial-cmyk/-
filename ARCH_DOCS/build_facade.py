"""Build A-03 MINIMALIST FACADE ELEVATION sheet (DXF, A3, mm) + embedded 3D.

Minimalist concept: monolithic light facade, deep-set glazed openings with
slim dark frames; openings EXACTLY per the architectural floor plans.
- ELEVATION A: 30.00 m side (long facade, x=12.5 wall) -> glazed band Y 18-21.4 m
- ELEVATION B: 12.50 m side (y=30 wall)          -> 3 windows per upper floor
- ELEVATION C: 12.50 m side (y=0 wall, entrance) -> entrance door at X 8.5 m
Floor heights ASSUMED (ground 3.40 m, upper 3.20 m, parapet 0.90 m).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arch_helpers import *

doc = new_doc()
msp = doc.modelspace()
SCALE = 150
fb = sheet_frame(doc, "FACADE DESIGN - MINIMALIST", "LONG FACADE (30 M) + TWO SHORT FACADES (12.5 M) + 3D VIEW", "A-03", f"1:{SCALE}", "A-03 / 03")

S = 1000.0 / SCALE
def m(v):
    return v * S

LEVELS = [0.0, 3.40, 6.60, 9.80, 13.00, 16.20, 17.10]

# minimalist material colours
RENDER = 235   # light warm white
GLASS = 185    # double glazing
FRAME = 40     # graphite frame
BASE = 225     # subtle base
ROOF = 222     # parapet / roof

def swatch(x, y, w, h, kind):
    if kind == "render":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=RENDER, layer="HATCH")
    elif kind == "glass":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=GLASS, layer="HATCH")
        line(msp, x, y, x + w, y, layer="HATCH")
        line(msp, x, y + h, x + w, y + h, layer="HATCH")
    elif kind == "frame":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=FRAME, layer="HATCH")
    elif kind == "base":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=BASE, layer="HATCH")
    elif kind == "roof":
        solid_hatch(msp, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=ROOF, layer="HATCH")

def draw_elevation(ox, oy, width_m):
    """Base band, wall, slabs, parapet, level tags."""
    # subtle base band 0 - 0.4 m
    solid_hatch(msp, [(ox, oy), (ox + m(width_m), oy), (ox + m(width_m), oy + m(0.4)), (ox, oy + m(0.4))], color=BASE, layer="HATCH")
    rect(msp, ox, oy, ox + m(width_m), oy + m(0.4), layer="WALL_EXT")
    # monolithic wall body
    solid_hatch(msp, [(ox, oy + m(0.4)), (ox + m(width_m), oy + m(0.4)), (ox + m(width_m), oy + m(16.2)), (ox, oy + m(16.2))], color=RENDER, layer="HATCH")
    rect(msp, ox, oy + m(0.4), ox + m(width_m), oy + m(16.2), layer="WALL_EXT")
    # slab lines (thin)
    for lev in LEVELS[:6]:
        line(msp, ox, oy + m(lev), ox + m(width_m), oy + m(lev), layer="WALL_INT")
    # parapet + cap
    solid_hatch(msp, [(ox, oy + m(16.2)), (ox + m(width_m), oy + m(16.2)), (ox + m(width_m), oy + m(17.1)), (ox, oy + m(17.1))], color=ROOF, layer="HATCH")
    rect(msp, ox, oy + m(16.2), ox + m(width_m), oy + m(17.1), layer="WALL_EXT")
    line(msp, ox, oy + m(17.1), ox + m(width_m), oy + m(17.1), layer="WALL_EXT")
    # level tags
    for lv in LEVELS:
        y = oy + m(lv)
        circle(msp, ox + 4, y, 3.0, layer="NOTES")
        text(msp, f"+{lv:.2f}", ox + 4, y, height=1.8, layer="NOTES", align="c")

def draw_window(ox, oy, x_m, y_base_m, w_m=1.8, h_m=1.5):
    """Deep-set window: graphite frame + glass + mullions."""
    fx = 0.06
    x0, y0 = ox + m(x_m - fx), oy + m(y_base_m - fx)
    x1, y1 = ox + m(x_m + w_m + fx), oy + m(y_base_m + h_m + fx)
    # frame
    rect(msp, x0, y0, x1, y1, layer="WALL_INT")
    solid_hatch(msp, [(x0, y0), (x1, y0), (x1, y0 + m(fx)), (x0, y0 + m(fx))], color=FRAME, layer="HATCH")
    solid_hatch(msp, [(x0, y1 - m(fx)), (x1, y1 - m(fx)), (x1, y1), (x0, y1)], color=FRAME, layer="HATCH")
    solid_hatch(msp, [(x0, y0), (x0 + m(fx), y0), (x0 + m(fx), y1), (x0, y1)], color=FRAME, layer="HATCH")
    solid_hatch(msp, [(x1 - m(fx), y0), (x1, y0), (x1, y1), (x1 - m(fx), y1)], color=FRAME, layer="HATCH")
    # glass
    gx0, gy0 = ox + m(x_m), oy + m(y_base_m)
    gx1, gy1 = ox + m(x_m + w_m), oy + m(y_base_m + h_m)
    solid_hatch(msp, [(gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1)], color=GLASS, layer="HATCH")
    # mullions
    line(msp, (gx0 + gx1) / 2, gy0, (gx0 + gx1) / 2, gy1, layer="WALL_INT")
    line(msp, gx0, (gy0 + gy1) / 2, gx1, (gy0 + gy1) / 2, layer="WALL_INT")

def draw_glazing_band(ox, oy, y0_m, y1_m, lev_m, top_m):
    """Deep-set glazed band on the long facade."""
    fx = 0.12
    x0, x1 = ox + m(y0_m - fx), ox + m(y1_m + fx)
    y0, y1 = oy + m(lev_m - fx), oy + m(top_m + fx)
    # frame outline
    rect(msp, x0, y0, x1, y1, layer="WALL_INT")
    solid_hatch(msp, [(x0, y0), (x1, y0), (x1, y0 + m(fx)), (x0, y0 + m(fx))], color=FRAME, layer="HATCH")
    solid_hatch(msp, [(x0, y1 - m(fx)), (x1, y1 - m(fx)), (x1, y1), (x0, y1)], color=FRAME, layer="HATCH")
    solid_hatch(msp, [(x0, y0), (x0 + m(fx), y0), (x0 + m(fx), y1), (x0, y1)], color=FRAME, layer="HATCH")
    solid_hatch(msp, [(x1 - m(fx), y0), (x1, y0), (x1, y1), (x1 - m(fx), y1)], color=FRAME, layer="HATCH")
    # glass
    gx0, gx1 = ox + m(y0_m), ox + m(y1_m)
    gy0, gy1 = oy + m(lev_m), oy + m(top_m)
    solid_hatch(msp, [(gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1)], color=GLASS, layer="HATCH")
    # vertical mullions (0.9 m)
    xx = gx0 + m(0.9)
    while xx < gx1 - 1:
        line(msp, xx, gy0, xx, gy1, layer="WALL_INT")
        xx += m(0.9)
    # thin projecting edge (depth)
    px0, px1 = ox + m(y1_m), ox + m(y1_m + 0.12)
    solid_hatch(msp, [(px0, gy0), (px1, gy0), (px1, gy1), (px0, gy1)], color=FRAME, layer="HATCH")

# ============================================================
# ELEVATION A - long facade, 30.00 m
# ============================================================
OXA, OYA = 20.0, 135.0
draw_elevation(OXA, OYA, 30.0)
for k in range(5):
    top = LEVELS[k] + (3.40 if k == 0 else 3.20)
    draw_glazing_band(OXA, OYA, 18.0, 21.4, LEVELS[k], top)
for i, gy in enumerate([0, 6, 12, 18, 24, 30]):
    circle(msp, OXA + m(gy), OYA, 3.4, layer="GRID")
    text(msp, str(i + 1), OXA + m(gy), OYA, height=1.7, layer="GRID", align="c")
text(msp, "ELEVATION A - LONG FACADE (30.00 M SIDE)", OXA + m(15), OYA + m(18.2), height=3.0, layer="ACCENT", align="c")
for g0, g1 in [(0, 5.75), (5.75, 11.75), (11.75, 17.75), (17.75, 23.75), (23.75, 29.5)]:
    dim_h(msp, OXA + m(g0), OXA + m(g1), OYA - m(1.4), f"{g1-g0:.2f}", height=1.7, layer="DIM", ext_to=OYA - m(1.4) - 7)
dim_h(msp, OXA, OXA + m(30), OYA - m(2.6), "30.00", height=2.1, layer="DIM", ext_to=OYA - m(2.6) - 7)
# glazing band Y dimension
dim_h(msp, OXA + m(18), OXA + m(21.4), OYA + m(16.6), "3.40", height=1.7, layer="DIM", ext_to=OYA + m(16.6) + 6)
dxA = OXA - m(0.8)
for k in range(1, len(LEVELS)):
    dim_v(msp, OYA + m(LEVELS[k-1]), OYA + m(LEVELS[k]), dxA, f"{LEVELS[k]-LEVELS[k-1]:.2f}", height=1.7, layer="DIM", ext_to=dxA - 6)
# overall height on the RIGHT side of Elevation A (clean, within gap to Elevation B)
hx = OXA + m(30) + m(0.8)
hx_ext = hx + 4.5
for yy in (OYA, OYA + m(17.10)):
    line(msp, hx_ext, yy, hx, yy, layer="DIM")
line(msp, hx, OYA, hx, OYA + m(17.10), layer="DIM", lt="DASHED")
arrow(msp, hx, OYA, 90, layer="DIM")
arrow(msp, hx, OYA + m(17.10), 270, layer="DIM")
text(msp, "17.10", hx - 2.2, OYA + m(8.5), height=2.1, layer="DIM", align="r", rotation=90)

# ============================================================
# ELEVATION B - short facade, 12.50 m (windows)
# ============================================================
OXB, OYB = 232.0, 135.0
draw_elevation(OXB, OYB, 12.5)
draw_window(OXB, OYB, 2.4, 0.9)
draw_window(OXB, OYB, 10.4, 0.9)
for k, lev in enumerate(LEVELS[1:5], start=1):
    for xw in (2.3, 6.3, 10.3):
        draw_window(OXB, OYB, xw, lev + 0.9)
for i, gx in enumerate([0, 4, 8, 12]):
    circle(msp, OXB + m(gx), OYB, 3.4, layer="GRID")
    text(msp, "ABCD"[i], OXB + m(gx), OYB, height=1.7, layer="GRID", align="c")
text(msp, "ELEVATION B - SHORT FACADE (12.50 M SIDE)", OXB + m(6.25), OYB + m(18.2), height=2.8, layer="ACCENT", align="c")
dim_h(msp, OXB, OXB + m(12.5), OYB - m(1.4), "12.50", height=1.7, layer="DIM", ext_to=OYB - m(1.4) - 7)
# window width dim
dim_h(msp, OXB + m(2.3 - 0.9), OXB + m(2.3 + 0.9), OYB + m(0.9) - m(1.2), "1.80", height=1.6, layer="DIM", ext_to=OYB + m(0.9) - m(1.2) - 7)
dxB = OXB - m(1.0)
for k in range(1, len(LEVELS)):
    dim_v(msp, OYB + m(LEVELS[k-1]), OYB + m(LEVELS[k]), dxB, f"{LEVELS[k]-LEVELS[k-1]:.2f}", height=1.7, layer="DIM", ext_to=dxB - 6)

# ============================================================
# ELEVATION C - short facade, 12.50 m (entrance)
# ============================================================
OXC, OYC = 322.7, 135.0
draw_elevation(OXC, OYC, 12.5)
# entrance door at x 8.5 (deep-set frame + glass + slim canopy)
fx = 0.06
dx0, dx1 = OXC + m(8.5 - 0.6 - fx), OXC + m(8.5 + 0.6 + fx)
dy0, dy1 = OYC - m(fx), OYC + m(2.4 + fx)
rect(msp, dx0, dy0, dx1, dy1, layer="WALL_INT")
solid_hatch(msp, [(dx0, dy0), (dx1, dy0), (dx1, dy0 + m(fx)), (dx0, dy0 + m(fx))], color=FRAME, layer="HATCH")
solid_hatch(msp, [(dx0, dy1 - m(fx)), (dx1, dy1 - m(fx)), (dx1, dy1), (dx0, dy1)], color=FRAME, layer="HATCH")
solid_hatch(msp, [(dx0, dy0), (dx0 + m(fx), dy0), (dx0 + m(fx), dy1), (dx0, dy1)], color=FRAME, layer="HATCH")
solid_hatch(msp, [(dx1 - m(fx), dy0), (dx1, dy0), (dx1, dy1), (dx1 - m(fx), dy1)], color=FRAME, layer="HATCH")
solid_hatch(msp, [(OXC + m(8.5 - 0.6), OYC), (OXC + m(8.5 + 0.6), OYC), (OXC + m(8.5 + 0.6), OYC + m(2.4)), (OXC + m(8.5 - 0.6), OYC + m(2.4))], color=GLASS, layer="HATCH")
# slim canopy
cx0, cx1 = OXC + m(8.5 - 0.9), OXC + m(8.5 + 0.9)
cy0, cy1 = OYC + m(2.4), OYC + m(2.65)
solid_hatch(msp, [(cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1)], color=RENDER, layer="HATCH")
rect(msp, cx0, cy0, cx1, cy1, layer="WALL_INT")
text(msp, "ENTRY", (dx0 + dx1) / 2, OYC - m(0.55), height=2.0, layer="ACCENT", align="c")
for i, gx in enumerate([0, 4, 8, 12]):
    circle(msp, OXC + m(gx), OYC, 3.4, layer="GRID")
    text(msp, "ABCD"[i], OXC + m(gx), OYC, height=1.7, layer="GRID", align="c")
text(msp, "ELEVATION C - ENTRANCE FACADE (12.50 M SIDE)", OXC + m(6.25), OYC + m(18.2), height=2.6, layer="ACCENT", align="c")
dim_h(msp, OXC, OXC + m(12.5), OYC - m(1.4), "12.50", height=1.7, layer="DIM", ext_to=OYC - m(1.4) - 7)
dim_h(msp, OXC + m(8.5 - 0.6), OXC + m(8.5 + 0.6), OYC - m(2.6), "1.20", height=1.6, layer="DIM", ext_to=OYC - m(2.6) - 7)

# ============================================================
# 3D view image
# ============================================================
add_image(doc, "/home/user/-/FACADE/FACADE_3D_VIEW.png", (28, 20), (100, 100))
rect(msp, 27.5, 19.5, 129, 121, layer="FRAME", lt="DASHED")
text(msp, "3D VIEW - PERSPECTIVE (NOT TO SCALE)", 78, 124, height=2.8, layer="ACCENT", align="c")

# ============================================================
# Material legend
# ============================================================
lx, ly = 140.0, 108.0
text(msp, "MATERIAL LEGEND", lx, ly, height=3.0, layer="ACCENT", align="l")
ly -= 9
items = [
    ("render", "WALL - SMOOTH LIGHT RENDER (MONOLITHIC)"),
    ("glass", "GLAZING - DOUBLE GLAZING, LOW-E"),
    ("frame", "FRAME - GRAPHITE ALUMINUM, SLIM PROFILE"),
    ("base", "BASE - SUBTLE GREY BAND"),
    ("roof", "PARAPET - MINIMAL, METALLIC CAP"),
]
for kind, name in items:
    swatch(lx, ly, 9, 7, kind)
    text(msp, name, lx + 13, ly + 3.0, height=2.1, layer="TEXT", align="l")
    ly -= 12

# ============================================================
# Concept + notes
# ============================================================
nx, ny = 250.0, 118.0
text(msp, "DESIGN CONCEPT - MINIMALIST", nx, ny, height=2.9, layer="ACCENT", align="l")
ny -= 7
concept = [
    "Monolithic light facade with deep-set glazed",
    "openings and slim graphite frames. No ornament;",
    "clean planes, thin slab lines and a large glazed",
    "band on the long 30 m facade. Openings per plans.",
]
for c in concept:
    text(msp, c, nx, ny, height=1.9, layer="TEXT", align="l")
    ny -= 2.9

nx, ny = 250.0, 50.0
text(msp, "NOTES", nx, ny, height=2.8, layer="ACCENT", align="l")
ny -= 6
notes = [
    "1. Openings (glazing / windows / door) are located",
    "   per the architectural floor plans; widths/sizes",
    "   follow plan dimensions.",
    "2. FLOOR HEIGHTS ASSUMED: ground 3.40 m, floors",
    "   1-4 3.20 m, parapet 0.90 m - TO BE CONFIRMED.",
    "3. Window heights assumed 1.50 m, sill 0.90 m;",
    "   glazing band is full floor height.",
    "4. Frame profile 60 mm; mullions 900 mm on glazing.",
]
for n in notes:
    text(msp, n, nx, ny, height=1.9, layer="TEXT", align="l")
    ny -= 2.9

doc.saveas("/home/user/-/FACADE/FACADE_ELEVATION.dxf")
print("saved FACADE/FACADE_ELEVATION.dxf")

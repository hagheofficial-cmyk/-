"""Build A-01 FINISHING SCHEDULE sheet (DXF, A3, mm).

Room inventory is taken EXACTLY from the room labels on the architectural
floor plans (LEVEL -1, 00, 01, 02, 03, 04), verified against the source DXF.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arch_helpers import *

doc = new_doc()
msp = doc.modelspace()
fb = sheet_frame(doc, "FINISHING SCHEDULE", "TABLE OF FINISHES - ALL SPACES OF THE BUILDING", "A-01", "NTS", "A-01 / 02")

# ---------------- Room inventory (names exactly as on architectural plans) ----------------
# (code, room name, floor, floor finish, wall finish, ceiling finish)
F_PARKE = "PARKE - OAK 12 MM + UNDERLAY"
F_PT60 = "PORCELAIN TILE 60X60 CM"
F_PT80 = "PORCELAIN TILE 80X80 CM"
F_CER = "CERAMIC TILE 30X30 ANTI-SLIP"
F_CONC = "POLISHED CONCRETE + SEAL"
W_PAINT = "GYPSUM PLASTER - EMULSION PAINT"
W_PAINT_W = "PAINT + WALL TIMBER PANEL (FEATURE)"
W_TILE = "CERAMIC TILE 30X45 TO 2.40 M + PAINT"
W_TILE_B = "CERAMIC TILE TO 2.40 M + MOSAIC STRIP"
W_CONC = "PAINT - EXPOSED CONCRETE"
C_GYP = "GYPSUM PLASTER - PAINT"
C_GYP_MR = "GYPSUM BOARD MR - PAINT"
C_CONC = "EXPOSED CONCRETE"
C_PAINT = "PAINT - EXPOSED CONCRETE"

rooms = []
# Basement: storage S1-S8, parking P1-P4, staircase
for i in range(1, 9):
    rooms.append((f"B1-S{i}", "STORAGE", "LEVEL -1 (BASEMENT)", F_PT60, W_PAINT, C_PAINT))
for i in range(1, 5):
    rooms.append((f"B1-P{i}", "PARKING", "LEVEL -1 (BASEMENT)", F_CONC, W_CONC, C_CONC))
rooms.append(("B1-ST", "STAIRCASE", "LEVEL -1 (BASEMENT)", F_PT60, W_PAINT, C_PAINT))
# Ground floor: parking P5, P8, lobby, bed room, bathroom, wc, staircase
rooms.append(("G-P5", "PARKING", "LEVEL 00 (GROUND)", F_CONC, W_CONC, C_CONC))
rooms.append(("G-P8", "PARKING", "LEVEL 00 (GROUND)", F_CONC, W_CONC, C_CONC))
rooms.append(("G-01", "LOBBY", "LEVEL 00 (GROUND)", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("G-02", "BED ROOM", "LEVEL 00 (GROUND)", F_PARKE, W_PAINT, C_GYP))
rooms.append(("G-03", "BATHROOM", "LEVEL 00 (GROUND)", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("G-04", "WC", "LEVEL 00 (GROUND)", F_CER, W_TILE, C_GYP_MR))
rooms.append(("G-ST", "STAIRCASE", "LEVEL 00 (GROUND)", F_PT60, W_PAINT, C_PAINT))
# 1st floor: 3 bed rooms, 2 living rooms, 2 wc, 2 bathrooms, staircase
rooms.append(("1F-01", "BED ROOM", "LEVEL 01", F_PARKE, W_PAINT, C_GYP))
rooms.append(("1F-02", "BED ROOM", "LEVEL 01", F_PARKE, W_PAINT, C_GYP))
rooms.append(("1F-03", "BED ROOM", "LEVEL 01", F_PARKE, W_PAINT, C_GYP))
rooms.append(("1F-04", "LIVING ROOM", "LEVEL 01", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("1F-05", "LIVING ROOM", "LEVEL 01", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("1F-06", "WC", "LEVEL 01", F_CER, W_TILE, C_GYP_MR))
rooms.append(("1F-07", "WC", "LEVEL 01", F_CER, W_TILE, C_GYP_MR))
rooms.append(("1F-08", "BATHROOM", "LEVEL 01", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("1F-09", "BATHROOM", "LEVEL 01", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("1F-ST", "STAIRCASE", "LEVEL 01", F_PT60, W_PAINT, C_PAINT))
# 2nd floor: 3 bed rooms, master room, living room, wc, bathroom, staircase
rooms.append(("2F-01", "BED ROOM", "LEVEL 02", F_PARKE, W_PAINT, C_GYP))
rooms.append(("2F-02", "BED ROOM", "LEVEL 02", F_PARKE, W_PAINT, C_GYP))
rooms.append(("2F-03", "BED ROOM", "LEVEL 02", F_PARKE, W_PAINT, C_GYP))
rooms.append(("2F-04", "MASTER ROOM", "LEVEL 02", F_PARKE, W_PAINT_W, C_GYP))
rooms.append(("2F-05", "LIVING ROOM", "LEVEL 02", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("2F-06", "WC", "LEVEL 02", F_CER, W_TILE, C_GYP_MR))
rooms.append(("2F-07", "BATHROOM", "LEVEL 02", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("2F-ST", "STAIRCASE", "LEVEL 02", F_PT60, W_PAINT, C_PAINT))
# 3rd floor: 3 bed rooms, 2 living rooms, 2 wc, 2 bathrooms, staircase
rooms.append(("3F-01", "BED ROOM", "LEVEL 03", F_PARKE, W_PAINT, C_GYP))
rooms.append(("3F-02", "BED ROOM", "LEVEL 03", F_PARKE, W_PAINT, C_GYP))
rooms.append(("3F-03", "BED ROOM", "LEVEL 03", F_PARKE, W_PAINT, C_GYP))
rooms.append(("3F-04", "LIVING ROOM", "LEVEL 03", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("3F-05", "LIVING ROOM", "LEVEL 03", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("3F-06", "WC", "LEVEL 03", F_CER, W_TILE, C_GYP_MR))
rooms.append(("3F-07", "WC", "LEVEL 03", F_CER, W_TILE, C_GYP_MR))
rooms.append(("3F-08", "BATHROOM", "LEVEL 03", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("3F-09", "BATHROOM", "LEVEL 03", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("3F-ST", "STAIRCASE", "LEVEL 03", F_PT60, W_PAINT, C_PAINT))
# 4th floor: same as 3rd
rooms.append(("4F-01", "BED ROOM", "LEVEL 04", F_PARKE, W_PAINT, C_GYP))
rooms.append(("4F-02", "BED ROOM", "LEVEL 04", F_PARKE, W_PAINT, C_GYP))
rooms.append(("4F-03", "BED ROOM", "LEVEL 04", F_PARKE, W_PAINT, C_GYP))
rooms.append(("4F-04", "LIVING ROOM", "LEVEL 04", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("4F-05", "LIVING ROOM", "LEVEL 04", F_PT80, W_PAINT_W, C_GYP))
rooms.append(("4F-06", "WC", "LEVEL 04", F_CER, W_TILE, C_GYP_MR))
rooms.append(("4F-07", "WC", "LEVEL 04", F_CER, W_TILE, C_GYP_MR))
rooms.append(("4F-08", "BATHROOM", "LEVEL 04", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("4F-09", "BATHROOM", "LEVEL 04", F_CER, W_TILE_B, C_GYP_MR))
rooms.append(("4F-ST", "STAIRCASE", "LEVEL 04", F_PT60, W_PAINT, C_PAINT))

# ---------------- Table geometry ----------------
tx0, tw = 18.0, 222.0
ty_top = 280.0
cols = [
    ("NO.", 9.0, "c"),
    ("CODE", 22.0, "c"),
    ("ROOM NAME", 36.0, "c"),
    ("FLOOR / LEVEL", 24.0, "c"),
    ("FLOOR FINISH", 55.0, "l"),
    ("WALL FINISH", 55.0, "l"),
    ("CEILING FINISH", 41.0, "l"),
]
header_h = 10.0
row_h = 3.8

x = tx0
rect(msp, tx0, ty_top - header_h, tx0 + tw, ty_top, layer="FRAME")
for hname, cw, al in cols:
    text(msp, hname, x + cw / 2, ty_top - header_h + 2.9, height=2.5, layer="ACCENT", align="c")
    x += cw

for i, (code, name, floor, ff, wf, cf) in enumerate(rooms):
    y_top = ty_top - header_h - i * row_h
    y_bot = y_top - row_h
    if i % 2 == 1:
        solid_hatch(msp, [(tx0, y_bot), (tx0 + tw, y_bot), (tx0 + tw, y_top), (tx0, y_top)], color=240, layer="HATCH")
    x = tx0
    cells = [str(i + 1), code, name, floor, ff, wf, cf]
    for (hname, cw, al), val in zip(cols, cells):
        if al == "c":
            text(msp, val, x + cw / 2, y_top - row_h / 2 - 0.6, height=2.0, layer="TEXT", align="c")
        else:
            text(msp, val, x + 1.2, y_top - row_h / 2 - 0.6, height=2.0, layer="TEXT", align="l")
        x += cw
    line(msp, tx0, y_bot, tx0 + tw, y_bot, layer="FRAME")

rect(msp, tx0, ty_top - header_h - len(rooms) * row_h, tx0 + tw, ty_top, layer="FRAME")
x = tx0
for hname, cw, al in cols[:-1]:
    x += cw
    line(msp, x, ty_top - header_h - len(rooms) * row_h, x, ty_top, layer="FRAME")

# ---------------- Legend + notes (right strip) ----------------
nx0, nx1 = 250.0, 412.0
ly = 280.0
text(msp, "LEGEND / ABBREVIATIONS", nx0, ly, height=3.0, layer="ACCENT", align="l")
ly -= 5
legend = [
    ("PARKE", "Engineered/solid oak wood flooring, 12 mm"),
    ("P.T", "Porcelain tile (large format)"),
    ("CERAMIC", "Ceramic tile, wall/floor"),
    ("MR", "Moisture resistant (gypsum board / paint)"),
    ("GYPSUM", "Gypsum plaster / board, painted"),
    ("FEATURE WALL", "Timber panel wall accent"),
    ("CONCRETE", "Exposed/polished concrete"),
]
for k, v in legend:
    text(msp, k, nx0, ly, height=2.1, layer="ACCENT", align="l")
    text(msp, v, nx0, ly - 2.5, height=2.0, layer="TEXT", align="l")
    ly -= 7.2

ly -= 4
text(msp, "NOTES", nx0, ly, height=3.0, layer="ACCENT", align="l")
ly -= 5
notes = [
    "1. Room names and codes are taken directly from the",
    "    architectural floor plans (LEVEL -1, 00, 01, 02,",
    "    03, 04); each space is listed individually.",
    "2. Finishes are selected per room function; interior",
    "    wall paint is emulsion on gypsum plaster, colour",
    "    per interior design palette (to be confirmed).",
    "3. Wet areas (WC / BATHROOM): wall tiles to 2.40 m",
    "    above floor finish; moisture-resistant ceilings.",
    "4. PARKING areas: sealed painted concrete with",
    "    anti-slip sealer and parking line marking.",
    "5. Dimensions of finishes follow the interior design",
    "    drawings; thresholds and door finishes per door",
    "    schedule.",
]
for n in notes:
    text(msp, n, nx0, ly, height=1.95, layer="TEXT", align="l")
    ly -= 3.0

doc.saveas("/home/user/-/FINISHING_SCHEDULE/FINISHING_SCHEDULE.dxf")
print("saved FINISHING_SCHEDULE/FINISHING_SCHEDULE.dxf, rows:", len(rooms))

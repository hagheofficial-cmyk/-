"""Build FINISHING_SCHEDULE.xlsx - finishing schedule as a table (no DXF)."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

wb = Workbook()
ws = wb.active
ws.title = "Finishing Schedule"

# ---- styles ----
thin = Side(style="thin", color="999999")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
hdr_fill = PatternFill("solid", fgColor="2F4F5F")
hdr_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
title_font = Font(name="Calibri", size=16, bold=True, color="1F3A44")
sub_font = Font(name="Calibri", size=10, italic=True, color="555555")
cell_font = Font(name="Calibri", size=10)
alt_fill = PatternFill("solid", fgColor="EEF3F6")
wrap = Alignment(horizontal="left", vertical="center", wrap_text=True)
center = Alignment(horizontal="center", vertical="center", wrap_text=True)

# ---- room data (exactly per architectural plans) ----
rooms = []
for i in range(1, 9):
    rooms.append((f"B1-S{i}", "STORAGE", "LEVEL -1 (BASEMENT)", "Porcelain tile 60x60 cm", "Gypsum plaster - emulsion paint", "Paint - exposed concrete"))
for i in range(1, 5):
    rooms.append((f"B1-P{i}", "PARKING", "LEVEL -1 (BASEMENT)", "Polished concrete + seal", "Paint - exposed concrete", "Exposed concrete"))
rooms.append(("B1-ST", "STAIRCASE", "LEVEL -1 (BASEMENT)", "Porcelain tile 60x60 cm", "Gypsum plaster - emulsion paint", "Paint - exposed concrete"))
rooms.append(("G-P5", "PARKING", "LEVEL 00 (GROUND)", "Polished concrete + seal", "Paint - exposed concrete", "Exposed concrete"))
rooms.append(("G-P8", "PARKING", "LEVEL 00 (GROUND)", "Polished concrete + seal", "Paint - exposed concrete", "Exposed concrete"))
rooms.append(("G-01", "LOBBY", "LEVEL 00 (GROUND)", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("G-02", "BED ROOM", "LEVEL 00 (GROUND)", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("G-03", "BATHROOM", "LEVEL 00 (GROUND)", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("G-04", "WC", "LEVEL 00 (GROUND)", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("G-ST", "STAIRCASE", "LEVEL 00 (GROUND)", "Porcelain tile 60x60 cm", "Gypsum plaster - emulsion paint", "Paint - exposed concrete"))
rooms.append(("1F-01", "BED ROOM", "LEVEL 01", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("1F-02", "BED ROOM", "LEVEL 01", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("1F-03", "BED ROOM", "LEVEL 01", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("1F-04", "LIVING ROOM", "LEVEL 01", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("1F-05", "LIVING ROOM", "LEVEL 01", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("1F-06", "WC", "LEVEL 01", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("1F-07", "WC", "LEVEL 01", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("1F-08", "BATHROOM", "LEVEL 01", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("1F-09", "BATHROOM", "LEVEL 01", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("1F-ST", "STAIRCASE", "LEVEL 01", "Porcelain tile 60x60 cm", "Gypsum plaster - emulsion paint", "Paint - exposed concrete"))
rooms.append(("2F-01", "BED ROOM", "LEVEL 02", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("2F-02", "BED ROOM", "LEVEL 02", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("2F-03", "BED ROOM", "LEVEL 02", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("2F-04", "MASTER ROOM", "LEVEL 02", "Engineered oak wood 12 mm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("2F-05", "LIVING ROOM", "LEVEL 02", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("2F-06", "WC", "LEVEL 02", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("2F-07", "BATHROOM", "LEVEL 02", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("2F-ST", "STAIRCASE", "LEVEL 02", "Porcelain tile 60x60 cm", "Gypsum plaster - emulsion paint", "Paint - exposed concrete"))
rooms.append(("3F-01", "BED ROOM", "LEVEL 03", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("3F-02", "BED ROOM", "LEVEL 03", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("3F-03", "BED ROOM", "LEVEL 03", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("3F-04", "LIVING ROOM", "LEVEL 03", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("3F-05", "LIVING ROOM", "LEVEL 03", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("3F-06", "WC", "LEVEL 03", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("3F-07", "WC", "LEVEL 03", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("3F-08", "BATHROOM", "LEVEL 03", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("3F-09", "BATHROOM", "LEVEL 03", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("3F-ST", "STAIRCASE", "LEVEL 03", "Porcelain tile 60x60 cm", "Gypsum plaster - emulsion paint", "Paint - exposed concrete"))
rooms.append(("4F-01", "BED ROOM", "LEVEL 04", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("4F-02", "BED ROOM", "LEVEL 04", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("4F-03", "BED ROOM", "LEVEL 04", "Engineered oak wood 12 mm", "Gypsum plaster - emulsion paint", "Gypsum plaster - paint"))
rooms.append(("4F-04", "LIVING ROOM", "LEVEL 04", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("4F-05", "LIVING ROOM", "LEVEL 04", "Porcelain tile 80x80 cm", "Paint + wall timber panel (feature)", "Gypsum plaster - paint"))
rooms.append(("4F-06", "WC", "LEVEL 04", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("4F-07", "WC", "LEVEL 04", "Ceramic tile 30x30 anti-slip", "Ceramic tile 30x45 to 2.40 m", "Gypsum board MR - paint"))
rooms.append(("4F-08", "BATHROOM", "LEVEL 04", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("4F-09", "BATHROOM", "LEVEL 04", "Ceramic tile 30x30 anti-slip", "Ceramic tile to 2.40 m + mosaic", "Gypsum board MR - paint"))
rooms.append(("4F-ST", "STAIRCASE", "LEVEL 04", "Porcelain tile 60x60 cm", "Gypsum plaster - emulsion paint", "Paint - exposed concrete"))

# ---- header rows ----
ws.merge_cells("A1:G1")
ws["A1"] = "FINISHING SCHEDULE - RESIDENTIAL BUILDING"
ws["A1"].font = title_font
ws["A1"].alignment = Alignment(horizontal="left", vertical="center")
ws.merge_cells("A2:G2")
ws["A2"] = "Table of finishes - all spaces, per architectural floor plans (LEVEL -1, 00, 01, 02, 03, 04)"
ws["A2"].font = sub_font
ws.merge_cells("A3:G3")
ws["A3"] = "Date: 2026-12-04   |   Units: mm / m   |   Finish levels per interior design drawings"
ws["A3"].font = sub_font

headers = ["NO.", "CODE", "ROOM NAME", "FLOOR / LEVEL", "FLOOR FINISH", "WALL FINISH", "CEILING FINISH"]
hdr_row = 5
for c, h in enumerate(headers, start=1):
    cell = ws.cell(row=hdr_row, column=c, value=h)
    cell.font = hdr_font
    cell.fill = hdr_fill
    cell.alignment = center
    cell.border = border

# ---- data rows ----
for i, (code, name, floor, ff, wf, cf) in enumerate(rooms):
    r = hdr_row + 1 + i
    vals = [i + 1, code, name, floor, ff, wf, cf]
    for c, v in enumerate(vals, start=1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.font = cell_font
        cell.border = border
        cell.alignment = center if c in (1, 2, 3, 4) else wrap
        if i % 2 == 1:
            cell.fill = alt_fill

# ---- column widths ----
widths = [6, 10, 15, 20, 30, 34, 26]
for c, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(c)].width = w

# ---- notes section ----
nr = hdr_row + len(rooms) + 3
notes = [
    "NOTES:",
    "1. Room names and codes are taken directly from the architectural floor plans; each space is listed individually.",
    "2. Finishes are selected per room function; interior wall paint is emulsion paint on gypsum plaster (colour per palette, to be confirmed).",
    "3. Wet areas (WC / BATHROOM): wall tiles to 2.40 m above floor finish; moisture-resistant ceilings.",
    "4. PARKING areas: sealed painted concrete with anti-slip sealer and parking line marking.",
    "5. Finish dimensions follow the interior design drawings; thresholds and door finishes per door schedule.",
    "ABBREVIATIONS: PARKE = oak wood flooring; P.T = porcelain tile; MR = moisture resistant; GYPSUM = gypsum plaster/board, painted.",
]
for j, n in enumerate(notes):
    cell = ws.cell(row=nr + j, column=1, value=n)
    cell.font = Font(name="Calibri", size=10, bold=(j == 0))
    ws.merge_cells(start_row=nr + j, start_column=1, end_row=nr + j, end_column=7)
    cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

ws.freeze_panes = "A6"
out = "/home/user/-/FINISHING_SCHEDULE/FINISHING_SCHEDULE.xlsx"
os.makedirs(os.path.dirname(out), exist_ok=True)
wb.save(out)
print("saved FINISHING_SCHEDULE/FINISHING_SCHEDULE.xlsx, rows:", len(rooms))

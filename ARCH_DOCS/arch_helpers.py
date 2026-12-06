"""Shared AutoCAD (DXF) drawing helpers for architectural documentation.

All sheets are A3 (420 x 297 mm). 1 DXF unit = 1 mm.
"""
import ezdxf
from ezdxf.math import Vec2
from ezdxf.entities.text import TextEntityAlignment

# ---------- colours (ACI) ----------
C_WALL = 7      # white/black walls
C_TEXT = 8      # white (on coloured bg)
C_DIM = 3       # green dims
C_GRID = 1      # red grid
C_COLUMN = 6    # magenta columns
C_WIN = 4       # cyan windows
C_DOOR = 5      # blue doors
C_NEUTRAL = 7
C_ACCENT = 6
C_FRAME = 8
C_FILL = 8


def new_doc():
    doc = ezdxf.new("R2010", setup=True)
    doc.units = 4  # millimeters
    for name, color in [
        ("WALL", C_WALL), ("WALL_EXT", C_WALL), ("WALL_INT", C_WALL),
        ("GRID", C_GRID), ("COLUMN", C_COLUMN), ("WIN", C_WIN),
        ("DOOR", C_DOOR), ("DIM", C_DIM), ("TEXT", C_TEXT),
        ("HATCH", C_FILL), ("NOTES", C_TEXT), ("IMAGE", C_TEXT),
        ("FRAME", C_FRAME), ("ACCENT", C_ACCENT),
    ]:
        if name not in doc.layers:
            doc.layers.add(name, color=color)
    return doc


def line(msp, x1, y1, x2, y2, layer="WALL", lt=None, width=None):
    attribs = {"layer": layer}
    if lt:
        attribs["linetype"] = lt
    e = msp.add_line(Vec2(x1, y1), Vec2(x2, y2), dxfattribs=attribs)
    if width:
        e.dxf.linewidth = width
    return e


def poly(msp, pts, layer="WALL", closed=True, lt=None):
    p = msp.add_lwpolyline(pts, close=closed, dxfattribs={"layer": layer})
    if lt:
        p.dxf.linetype = lt
    return p


def rect(msp, x1, y1, x2, y2, layer="WALL", lt=None, closed=True):
    return poly(msp, [(x1, y1), (x2, y1), (x2, y2), (x1, y2)], layer=layer, closed=closed, lt=lt)


def circle(msp, cx, cy, r, layer="WALL", lt=None):
    c = msp.add_circle(Vec2(cx, cy), r, dxfattribs={"layer": layer})
    if lt:
        c.dxf.linetype = lt
    return c


def text(msp, txt, x, y, height=2.5, layer="TEXT", align="l", rotation=0, color=None):
    """align: 'l' left, 'c' center, 'r' right."""
    e = msp.add_text(txt, dxfattribs={"height": height, "layer": layer, "rotation": rotation})
    if color is not None:
        e.dxf.color = color
    if align == "c":
        e.set_align_enum(TextEntityAlignment.CENTER)
        e.dxf.align_point = Vec2(x, y)
        e.dxf.insert = Vec2(x, y)
    elif align == "r":
        e.set_align_enum(TextEntityAlignment.RIGHT)
        e.dxf.align_point = Vec2(x, y)
        e.dxf.insert = Vec2(x, y)
    else:
        e.dxf.insert = Vec2(x, y)
    return e


def hatch(msp, pts, pattern="AR-CONC", scale=2.0, layer="HATCH", color=None):
    h = msp.add_hatch(color=color if color else 8, dxfattribs={"layer": layer})
    h.set_pattern_fill(pattern, scale=scale)
    h.paths.add_polyline_path(pts, is_closed=True)
    return h


def solid_hatch(msp, pts, color=8, layer="HATCH"):
    h = msp.add_hatch(dxfattribs={"layer": layer})
    h.set_pattern_fill("SOLID")
    # set color AFTER set_pattern_fill (it resets the color to 7)
    h.dxf.color = color
    h.paths.add_polyline_path(pts, is_closed=True)
    return h


def arrow(msp, x, y, direction, size=1.6, layer="DIM"):
    """Arrow head: direction in degrees (0=+x, 90=+y)."""
    import math
    a = math.radians(direction)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    pts = [
        Vec2(x, y),
        Vec2(x - size * dx + size * 0.42 * px, y - size * dy + size * 0.42 * py),
        Vec2(x - size * dx - size * 0.42 * px, y - size * dy - size * 0.42 * py),
    ]
    p = msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": layer})
    return p


def dim_h(msp, x1, x2, y, text_str, height=2.2, layer="DIM", ext_to=None):
    """Horizontal dimension with arrows and text centered on the line."""
    y_line = y
    y_ext = ext_to if ext_to is not None else y + 3.5
    line(msp, x1, y_line, x2, y_line, layer=layer, lt="DASHED")
    # extension lines
    line(msp, x1, y_ext, x1, y_line, layer=layer)
    line(msp, x2, y_ext, x2, y_line, layer=layer)
    arrow(msp, x1, y_line, 0, layer=layer)
    arrow(msp, x2, y_line, 180, layer=layer)
    text(msp, text_str, (x1 + x2) / 2, y_line + 1.6, height=height, layer=layer, align="c")


def dim_v(msp, y1, y2, x, text_str, height=2.2, layer="DIM", ext_to=None):
    """Vertical dimension with arrows and text."""
    x_line = x
    x_ext = ext_to if ext_to is not None else x + 5.0
    line(msp, x_line, y1, x_line, y2, layer=layer, lt="DASHED")
    line(msp, x_ext, y1, x_line, y1, layer=layer)
    line(msp, x_ext, y2, x_line, y2, layer=layer)
    arrow(msp, x_line, y1, 90, layer=layer)
    arrow(msp, x_line, y2, 270, layer=layer)
    text(msp, text_str, x_line + 2.2, (y1 + y2) / 2, height=height, layer=layer, align="l", rotation=90)


def sheet_frame(doc, title, subtitle, draw_no, scale_txt, sheet_no):
    """A3 frame + title block. Returns dict of key coords."""
    msp = doc.modelspace()
    W, H = 420.0, 297.0
    rect(msp, 8, 8, W - 8, H - 8, layer="FRAME")
    rect(msp, 14, 14, W - 14, H - 14, layer="FRAME", lt="DASHED")
    # title block bottom-right
    TB_W, TB_H = 168.0, 46.0
    tx0, ty0 = W - 8 - TB_W, 8 + 46
    rect(msp, tx0, ty0, tx0 + TB_W, ty0 + TB_H, layer="FRAME")
    rows = [
        ("PROJECT", "RESIDENTIAL BUILDING - ARCHITECTURAL PROJECT"),
        ("DRAWING TITLE", title),
        (subtitle, "SCALE: " + scale_txt + "     SHEET: " + sheet_no),
        ("DRAWN", "ARCHITECTURAL DOCUMENTATION    DATE: 2026-12-04"),
        ("DRAWING NO.", draw_no),
    ]
    ry = ty0 + TB_H
    for i, (k, v) in enumerate(rows):
        ry -= TB_H / 5.0
        line(msp, tx0, ry, tx0 + TB_W, ry, layer="FRAME")
        text(msp, k, tx0 + 2.5, ry + 2.0, height=2.6, layer="NOTES", align="l")
        text(msp, v, tx0 + TB_W - 2.5, ry + 2.0, height=2.6, layer="NOTES", align="r")
    # big title on top-left
    text(msp, title, 20, H - 30, height=8.0, layer="ACCENT", align="l")
    text(msp, subtitle, 20, H - 38, height=3.6, layer="TEXT", align="l")
    return {"msp": msp, "W": W, "H": H, "titleblock": (tx0, ty0, tx0 + TB_W, ty0 + TB_H)}


def add_image(doc, path, insert, size, layer="IMAGE", pixel_size=None):
    msp = doc.modelspace()
    if pixel_size is None:
        try:
            from PIL import Image
            pixel_size = Image.open(path).size
        except Exception:
            pixel_size = (100, 100)
    img_def = doc.add_image_def(path, pixel_size)
    e = msp.add_image(
        img_def,
        insert=Vec2(insert[0], insert[1]),
        size_in_units=(size[0], size[1]),
        dxfattribs={"layer": layer},
    )
    return e

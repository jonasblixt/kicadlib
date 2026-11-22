#!/usr/bin/env python3
# Generates Panasonic_PAN9019 into footprints/Jonas.pretty: the land pattern
# shared by the Panasonic PAN9019 (IW611, ENWF9501C1KF) and PAN9019A (IW612,
# ENWF9511C1KF) Wi-Fi 6 / Bluetooth (/ 802.15.4) modules. No stock KiCad
# match. Added 2026-11-21 for the Branka brain board.
#
# Sources:
#   - PAN9019A Product Specification Rev. 1.3 (2025-07-29), 3.1 Dimensions
#     (15.30 x 12.00 +-0.35, 2.50 +-0.20 high with case) and 3.2 Footprint
#     (p.29, top view).
#   - PAN9019/PAN9019A Module Integration Guide Rev. 1.0 (2024-05-22), 3.3
#     Footprint (same drawing, p.12) and 3.4 Solder Resist Mask and Solder
#     Paste Stencil (p.13).
#
# Land pattern (3.2), origin at the module centre, top view as drawn by
# Panasonic (pin A1 bottom left, row H at the top, column 11 on the right):
#   - 68 round pads, diameter 0.8, on a 1.4 x 1.4 grid: 11 columns (first
#     column 0.65 from the left edge, 0.65 + 10 x 1.4 + 0.65 = 15.3) and 8
#     rows A-H (row A 1.1 from the bottom edge, 1.1 + 7 x 1.4 + 1.1 = 12).
#     Rows C-F have only columns 1-3 and 9-11. A1 is drawn square (0.8 x
#     0.8, small corner radius): kept as the pin-1 pad.
#     -> pad (column c, row index r = 0 for A .. 7 for H) at
#        x = -7.0 + 1.4 (c - 1), y = 4.9 - 1.4 r.
#   - Thermal pads Th1 / Th2: 2.8 x 4.2, centres 5.95 and 9.35 from the left
#     edge and 6 from the bottom (x -1.7 / +1.7, y 0), drawn with rounded
#     corners (radius not dimensioned; 0.1 used).
#   - Solder mask (3.4): non-solder-mask-defined, opening 50 um bigger all
#     round -> solder_mask_margin 0.05 on every pad.
#   - Stencil (3.4): apertures the size of the copper pad, split into two
#     semicircles 300 um apart and shifted about 150 um outwards (left half
#     -0.15, right half +0.15 in x; A1 the same with two half-squares). The
#     thermal pads get diagonal stripes in the drawing, which is not
#     dimensioned: APPROXIMATED here as 45-degree stripes 0.35 wide on a 0.8
#     pitch (measured perpendicular), 0.1 inside the pad edge (about 40 %
#     coverage). Check against Panasonic's drawing / with the assembler.
#     Paste is drawn as unnumbered F.Paste custom pads; the numbered pads
#     carry only F.Cu + F.Mask.
#   - No thermal vias and no RF keep-out in the footprint: the integration
#     guide's section 5 (50 ohm trace, via fence, chip-antenna layout) is a
#     board-level job.
#
# Run, then let KiCad serialize the file:
#   python scripting/gen_panasonic_pan9019.py
#   kicad-cli fp upgrade --force footprints/Jonas.pretty
# 3D model: scripting/gen_package_models.py (panasonic_pan9019).
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_texas_bms_footprints import (LIB, f, uid, fp_line, fp_poly, rect_lines,  # noqa: E402
                                      fab_ref, pad, footprint)
from gen_texas_ref0038a import custom_pad  # noqa: E402

NAME = "Panasonic_PAN9019"
W, H = 15.3, 12.0            # body
P, D = 1.4, 0.8              # pitch, pad diameter
MASK = "\n\t\t(solder_mask_margin 0.05)"
ROWS = "ABCDEFGH"


def pad_xy(row, col):
    return -7.0 + P * (col - 1), 4.9 - P * ROWS.index(row)


def pad_names():
    for r in ROWS:
        cols = range(1, 12) if r in "ABGH" else (1, 2, 3, 9, 10, 11)
        for c in cols:
            yield r, c


def semicircle(cx, cy, side, n=12):
    """Half of the D circle on `side` (-1 left, +1 right), flat side vertical."""
    r = D / 2
    pts = [(cx, cy - r)]
    for k in range(1, n):
        a = math.pi * k / n                     # 0..pi from top to bottom
        pts.append((cx + side * r * math.sin(a), cy - r * math.cos(a)))
    pts.append((cx, cy + r))
    return pts


def clip(poly, nx, ny, c):
    """Sutherland-Hodgman: keep the part of poly with nx*x + ny*y <= c."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        dp, dq = nx * p[0] + ny * p[1] - c, nx * q[0] + ny * q[1] - c
        if dp <= 0:
            out.append(p)
        if (dp < 0) != (dq < 0) and dp != dq:
            t = dp / (dp - dq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def stripes(cx, cy, sx, sy, width=0.35, pitch=0.8, inset=0.1):
    """45-degree paste stripes ("/" in the top view) inside a sx x sy pad."""
    hx, hy = sx / 2 - inset, sy / 2 - inset
    rect = [(cx - hx, cy - hy), (cx + hx, cy - hy), (cx + hx, cy + hy), (cx - hx, cy + hy)]
    s = 1 / math.sqrt(2)
    nx, ny = s, s                               # normal of "/" (KiCad y points down)
    c0 = nx * cx + ny * cy
    reach = (hx + hy) * s
    out = []
    k = math.floor(-reach / pitch)
    while k * pitch <= reach:
        c = c0 + k * pitch
        poly = clip(rect, nx, ny, c + width / 2)
        poly = clip(poly, -nx, -ny, -(c - width / 2))
        if len(poly) >= 3:
            xs = [p[0] for p in poly]
            ys = [p[1] for p in poly]
            area = 0.5 * abs(sum(xs[i] * ys[(i + 1) % len(xs)] - xs[(i + 1) % len(xs)] * ys[i]
                                 for i in range(len(xs))))
            if area > 0.02:                     # drop slivers in the corners
                out.append(poly)
        k += 1
    return out


def centroid(poly):
    return (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))


def pan9019():
    descr = ("Panasonic PAN9019 / PAN9019A Wi-Fi 6 + Bluetooth (+ 802.15.4) module, "
             "15.3x12x2.5mm, 68 round pads D0.8 on a 1.4mm grid, two 2.8x4.2mm thermal pads "
             "(PAN9019A Product Specification Rev. 1.3 sec. 3.2 p.29; Module Integration Guide "
             "Rev. 1.0 sec. 3.3-3.4 pp.12-13: NSMD mask +0.05, paste split into two semicircles "
             "0.3 apart shifted 0.15 outwards; thermal-pad paste stripes approximated, not "
             "dimensioned). ENWF9511C1KF, ENWF9501C1KF. Generated by "
             "scripting/gen_panasonic_pan9019.py")
    b = ""
    hx, hy = W / 2, H / 2
    # silkscreen: body + 0.11, pin-1 triangle left of A1
    s = 0.11
    b += rect_lines(-hx - s, -hy - s, hx + s, hy + s, "F.SilkS", 0.12)
    ax, ay = pad_xy("A", 1)
    b += fp_poly([(-hx - 0.3, ay), (-hx - 0.6, ay - 0.18), (-hx - 0.6, ay + 0.18)],
                 "F.SilkS", 0.12, True)
    b += rect_lines(-hx - 0.25, -hy - 0.25, hx + 0.25, hy + 0.25, "F.CrtYd", 0.05)
    # F.Fab body, pin-1 corner (bottom left) chamfered 1.0
    ch = 1.0
    b += fp_poly([(-hx, -hy), (hx, -hy), (hx, hy), (-hx + ch, hy), (-hx, hy - ch)],
                 "F.Fab", 0.1, False)
    b += fab_ref(1.0)
    cm = ["F.Cu", "F.Mask"]
    for r, c in pad_names():
        x, y = pad_xy(r, c)
        num = f"{r}{c}"
        if num == "A1":
            b += pad(num, x, y, D, D, cm, 0.125, MASK)
            for side in (-1, 1):
                x0, x1 = (x - D / 2 - 0.15, x - 0.15) if side < 0 else (x + 0.15, x + D / 2 + 0.15)
                b += pad("", (x0 + x1) / 2, y, x1 - x0, D, ["F.Paste"])
        else:
            b += (f'\t(pad "{num}" smd circle\n\t\t(at {f(x)} {f(y)})\n\t\t(size {f(D)} {f(D)})\n'
                  f'\t\t(layers "F.Cu" "F.Mask"){MASK}\n\t\t(uuid "{uid()}")\n\t)\n')
            for side in (-1, 1):
                pts = semicircle(x + side * 0.15, y, side)
                b += custom_pad("", pts, ["F.Paste"],
                                anchor=(x + side * (0.15 + D / 4), y))
    heat = "\n\t\t(property pad_prop_heatsink)" + MASK
    for num, x in (("Th1", -1.7), ("Th2", 1.7)):
        b += pad(num, x, 0, 2.8, 4.2, cm, 0.1 / 2.8, heat)
        for poly in stripes(x, 0, 2.8, 4.2):
            b += custom_pad("", poly, ["F.Paste"], anchor=centroid(poly))
    return footprint(NAME, descr, "Panasonic PAN9019 PAN9019A IW611 IW612 Wi-Fi Bluetooth module LGA",
                     b, -hy - 1.0, hy + 1.0)


def main():
    path = os.path.join(LIB, NAME + ".kicad_mod")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(pan9019())
    print("wrote", path)


if __name__ == "__main__":
    main()

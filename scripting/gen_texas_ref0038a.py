#!/usr/bin/env python3
# Generates Texas_REF0038A_WQFN-38-2EP_4x6mm_P0.4mm into
# footprints/Jonas.pretty: TI's REF0038A WQFN, used by the TPS25751D USB PD
# controller (UPM V2, 2026-11-20). No stock KiCad match: the package has two
# exposed pads and merged multi-pin lands.
#
# Source: TPS25751 data sheet SLVSH93A (October 2023, revised March 2024),
# REF0038A drawing 4226763/C (11/2021): package outline p.80, example board
# layout p.81, stencil p.82. Pinout from Figure 5-1 (top view).
#
# Package: 6.0 x 4.0 (5.9-6.1 x 3.9-4.1), 0.8 mm max. Pins 1-6 on the left
# short side and 7-19 / 26-38 on the long sides at 0.4 pitch (row 4.8 long,
# centred); pins 20-25 on the right short side at 0.45 pitch (2.2 span,
# centred), in two merged groups. Exposed pads: 39 (GND) 2.72 x 2.65 centred
# at x -0.965, 40 (DRAIN) 1.53 x 2.65 at x +1.56, 0.4 apart.
#
# Land pattern (p.81), origin at the package centre, pin 1 top left:
#   - 30 single pads 0.55 x 0.2, R0.05, non-solder-mask-defined (mask
#     opening = pad; TI allows 0.05 max). Rows: x -2.925 (pins 1-6, y -1.0
#     to +1.0), y +1.925 (7-19, x -2.4 to +2.4), y -1.925 (38-26, x -2.4 to
#     +2.4). The 0.55 pads reach 3.2 / 2.2 from the centre.
#   - Merged lands, solder-mask-defined (pads 20-25 and 32-35 on p.81):
#     the copper is a plain rectangle and the mask opening is an E (20-22
#     PPHV, 23-25 VBUS_IN: three 0.55 x 0.2 fingers joined by a 0.2 spine on
#     the inner side) or a U (32-33 VBUS, 34-35 PP5V: two fingers joined by a
#     0.2 bar on the inner side), with the copper 0.05 beyond the opening
#     all round ("0.05 MIN"). The opening's R0.05 corners are drawn square.
#     The first pin of each group carries the copper rectangle; the others
#     are copper-only finger pads inside it, so every pin has a pad. Mask
#     openings are F.Mask polygons, paste the same shapes on an unnumbered
#     F.Paste pad.
#   - Copper between the two E groups and between the two U groups is
#     0.10 mm, as TI draws it. That is below most boards' default
#     clearance: the board needs a rule for this footprint, or the fab's
#     limit checked.
#   - No thermal vias in the footprint: TI's are optional (note 5). Add
#     them on the board (pad 40 is DRAIN, an internal FET node, not GND).
#   - Stencil (p.82, 0.1 mm): 39 as four 1.19 x 1.17 apertures at x -1.665
#     and -0.275, y +-0.69 (78 %); 40 as two 1.4 x 1.17 at x 1.56, y +-0.69
#     (80 %); single pins 0.55 x 0.2; merged lands as their mask openings.
#
# Run, then let KiCad serialize the file:
#   python scripting/gen_texas_ref0038a.py
#   kicad-cli fp upgrade --force footprints/Jonas.pretty
# 3D model: scripting/gen_package_models.py (texas_ref0038a).
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_texas_bms_footprints import (LIB, f, uid, fp_line, fp_poly, rect_lines,  # noqa: E402
                                      fab_body, fab_ref, pad, footprint)

NAME = "Texas_REF0038A_WQFN-38-2EP_4x6mm_P0.4mm"
PL, PW = 0.55, 0.2          # single pad length, width
RR = 0.25                   # R0.05 on 0.2
CM = 0.05                   # copper beyond the mask opening on merged lands


def custom_pad(num, pts, layers, extra="", anchor=None):
    """Custom pad anchored at `anchor`, which must lie inside the polygon (KiCad
    rejects a pad whose anchor and shape do not merge into one polygon); the
    default is the bounding-box centre."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    ax, ay = anchor or ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    rel = " ".join(f"(xy {f(x - ax)} {f(y - ay)})" for x, y in pts)
    lay = " ".join(f'"{l}"' for l in layers)
    return (f'\t(pad "{num}" smd custom\n\t\t(at {f(ax)} {f(ay)})\n\t\t(size 0.1 0.1)\n'
            f'\t\t(layers {lay}){extra}\n\t\t(options\n\t\t\t(clearance outline)\n'
            f'\t\t\t(anchor rect)\n\t\t)\n\t\t(primitives\n\t\t\t(gr_poly\n\t\t\t\t(pts\n'
            f'\t\t\t\t\t{rel}\n\t\t\t\t)\n\t\t\t\t(width 0)\n\t\t\t\t(fill yes)\n\t\t\t)\n'
            f'\t\t)\n\t\t(uuid "{uid()}")\n\t)\n')


def rect_pts(x1, y1, x2, y2):
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def e_group(pins, ys):
    """Right side, three pins at x 2.65..3.2 joined by a spine x 2.65..2.85.
    pins/ys from the top (most negative y) down."""
    xi, xs, xo = 2.65, 2.85, 3.2
    top, bot = ys[0] - PW / 2, ys[-1] + PW / 2
    opening = [(xi, top)]
    for i, y in enumerate(ys):
        opening += [(xo, y - PW / 2), (xo, y + PW / 2)]
        if i < len(ys) - 1:
            opening += [(xs, y + PW / 2), (xs, ys[i + 1] - PW / 2)]
    opening.append((xi, bot))
    copper = rect_pts(xi - CM, top - CM, xo + CM, bot + CM)
    return merged(pins, copper, opening, [((xi + xo) / 2, y, PL, PW) for y in ys])


def u_group(pins, xs, y_row):
    """Top row, two pins at y_row +-0.275 joined by a 0.2 bar on the inner
    (lower) side. xs left to right."""
    yo, yi = y_row - PL / 2, y_row + PL / 2       # outer (top) and inner edge
    yb = yi - 0.2                                 # top of the bar
    l, r = xs[0] - PW / 2, xs[-1] + PW / 2
    opening = [(l, yo), (xs[0] + PW / 2, yo), (xs[0] + PW / 2, yb), (xs[1] - PW / 2, yb),
               (xs[1] - PW / 2, yo), (r, yo), (r, yi), (l, yi)]
    copper = rect_pts(l - CM, yo - CM, r + CM, yi + CM)
    return merged(pins, copper, opening, [(x, y_row, PW, PL) for x in xs])


def merged(pins, copper, opening, fingers):
    a = fingers[0][:2]          # first pin's finger: inside both shapes (a U's
    b = custom_pad(pins[0], copper, ["F.Cu"], anchor=a)   # bbox centre is in its notch)
    for num, (x, y, sx, sy) in zip(pins[1:], fingers[1:]):
        b += pad(num, x, y, sx, sy, ["F.Cu"])
    b += fp_poly(opening, "F.Mask", 0, True)
    b += custom_pad("", opening, ["F.Paste"], anchor=a)
    return b


def ref0038a():
    descr = ("TI REF0038A WQFN-38, 6x4x0.8mm, 0.4mm pitch, two exposed pads (39 GND 2.72x2.65, "
             "40 DRAIN 1.53x2.65), merged solder-mask-defined lands for pins 20-22, 23-25, 32-33, "
             "34-35 (TPS25751 data sheet SLVSH93A, drawing 4226763/C pp.80-82: TI land pattern "
             "and stencil). 0.10mm copper gap between the merged groups as drawn by TI. "
             "TPS25751D. Generated by scripting/gen_texas_ref0038a.py")
    b = ""
    # silkscreen corner marks (body 6.0 x 4.0 + 0.11), 0.2 clear of the pads
    sx_, sy_ = 3.11, 2.11
    for sx in (-1, 1):
        for sy in (-1, 1):
            b += fp_line(sx * sx_, sy * sy_, sx * 2.7, sy * sy_, "F.SilkS", 0.12)
            b += fp_line(sx * sx_, sy * sy_, sx * sx_, sy * 1.45, "F.SilkS", 0.12)
    b += fp_poly([(-3.45, -1.0), (-3.75, -0.82), (-3.75, -1.18)], "F.SilkS", 0.12, True)
    b += rect_lines(-3.45, -2.45, 3.45, 2.45, "F.CrtYd", 0.05)
    b += fab_body(3.0, 2.0, 0.8)
    b += fab_ref(1.0)
    lay = ["F.Cu", "F.Mask", "F.Paste"]
    p, cx, cy = 0.4, 2.925, 1.925
    for i in range(6):                                   # left, top to bottom
        b += pad(str(1 + i), -cx, -1.0 + i * p, PL, PW, lay, RR)
    for i in range(13):                                  # bottom, left to right
        b += pad(str(7 + i), -2.4 + i * p, cy, PW, PL, lay, RR)
    top = {38 - i: -2.4 + i * p for i in range(13)}      # top, 38 left .. 26 right
    for n in (38, 37, 36, 31, 30, 29, 28, 27, 26):
        b += pad(str(n), top[n], -cy, PW, PL, lay, RR)
    # U groups, fingers left to right; E groups top to bottom (25-23, 22-20)
    b += u_group(["35", "34"], [top[35], top[34]], -cy)
    b += u_group(["33", "32"], [top[33], top[32]], -cy)
    b += e_group(["25", "24", "23"], [-1.1, -0.65, -0.2])
    b += e_group(["22", "21", "20"], [0.2, 0.65, 1.1])
    heat = "\n\t\t(property pad_prop_heatsink)\n\t\t(zone_connect 2)"
    b += pad("39", -0.965, 0, 2.72, 2.65, ["F.Cu", "F.Mask"], None, heat)
    b += pad("40", 1.56, 0, 1.53, 2.65, ["F.Cu", "F.Mask"], None, heat)
    for x in (-1.665, -0.275):
        for y in (-0.69, 0.69):
            b += pad("", x, y, 1.19, 1.17, ["F.Paste"])
    for y in (-0.69, 0.69):
        b += pad("", 1.56, y, 1.4, 1.17, ["F.Paste"])
    return footprint(NAME, descr, "WQFN NoLead TI REF0038A TPS25751D USB PD", b, -3.4, 3.4)


def main():
    path = os.path.join(LIB, NAME + ".kicad_mod")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ref0038a())
    print("wrote", path)


if __name__ == "__main__":
    main()

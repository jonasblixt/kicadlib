#!/usr/bin/env python3
# Generates two footprints for the TDK ANT162442DT-2001A2 dual-band
# (2.4 GHz / 5 GHz W-LAN) multilayer chip antenna, 1.6 x 0.8 x 0.4 mm
# (EIA 0603), into footprints/Jonas.pretty. Added 2026-11-21 for the Branka
# brain board (Panasonic PAN9019A, whose CE/FCC grant lists this antenna).
#
# Source: TDK data sheet "ANT162442DT-2001A2", Ver. 9.0, Dec. 2024:
#   p.2 shapes and terminals, p.5 evaluation board, p.8 recommended land
#   pattern, solder resist pattern, metal-mask apertures and the "Example of
#   Antenna pattern layout (TDK Standard PCB)". The same layout is required
#   by the Panasonic PAN9019/PAN9019A Module Integration Guide Rev. 1.0,
#   5.2.1.2 (pp.18-19, dimensioned in um); the two agree. Where a dimension
#   is only drawn, the value was read from the vector outlines of TDK's p.8
#   (53.5 px/mm), noted below.
#
# Terminals (p.2, top view): 1 = radiator electrode 2.4 GHz (left end),
# 4 = radiator electrode 5.5 GHz (right end), 2/3 (bottom side) and 5/6
# (top side) = feed point, connected inside the part. The land pattern has
# one land for 2+3 and one for 5+6, numbered here 2 (bottom) and 5 (top).
#
# TDK_ANT162442DT-2001A2 (chip only), origin at the chip centre:
#   lands (p.8): ends 0.35 x 0.8 at x +-0.625 (1.6 overall, 0.9 between);
#   feed lands 0.6 x 0.26 at y +-0.235 (0.73 overall, 0.21 between).
#   Solder resist openings (p.8, solder-mask-defined at the ends): ends
#   0.315 x 0.73 at x +-0.6075 (1.53 overall, 0.9 between); feed 0.6 x 0.31
#   at y +-0.21 (0.11 between). Drawn as F.Mask rectangles, pads have no
#   F.Mask layer of their own.
#   Stencil (p.8): ends 0.23 x 0.65 at x +-0.61 (1.45 overall, 0.99
#   between); feed 0.55 x 0.25 at y +-0.2 (0.15 between).
#
# TDK_ANT162442DT-2001A2_Antenna_8x5mm: the chip plus TDK's standard antenna
# pattern, origin at the chip centre. Antenna-area coordinates (X from the
# left edge of the 8 x 5 keep-out, Y from the board edge inwards) map to
# footprint (X - 6.15, Y - 0.88).
#   - The keep-out (8.0 x 5.0, all layers, "GND off") starts at the board
#     edge: GND on top/bottom runs up to its left, right and lower edges.
#   - Top: 2.4 GHz arm X 0.2-5.7, Y 0.5-1.15 (5.5 long, 0.65 high), with a
#     0.45 wide tab X 5.25-5.7 down to Y 1.26 under the chip's end land
#     (Panasonic: 450 / 760 um); 5 GHz piece X 6.6-7.8 (1.2), Y 0.5-1.15,
#     tab X 6.6-7.05 to Y 1.26; 0.9 between them (= the land's 0.9), so the
#     chip sits at X 6.15, Y 0.88 (centre of the 0.76 tab height). Feed
#     strip 0.6 wide (X 5.85-6.45, Panasonic 5850 / 600 um) from the lower
#     feed land down to the keep-out's lower edge (Y 5.0), where the 50 ohm
#     line from the module continues (Mt at the port, outside the area).
#   - Bottom: strip X 0.2-5.3, Y 0.5-1.15 (5.1 x 0.65), joined to the arm by
#     5 vias D0.2 at X 0.8, 1.8, 2.8, 3.8, 4.8 (Y 0.825), drawn as plated
#     holes numbered 1 (pad 0.4, unused inner layers removed).
#   - Inner layers: no copper in the area.
#   - The copper is on F.Cu/B.Cu pads numbered like the chip terminal they
#     connect to (1 arm, 4 5 GHz piece, 2 feed), without mask openings.
#   - A rule area over the 8 x 5 keep-out (all copper layers): no copper
#     pour, no tracks, no vias. Ft 2.4 GHz (shunt C from the arm's left end
#     to GND), Ft 5 GHz (from the 5 GHz piece's right end to GND) and Mt
#     (shunt L at the port) are separate parts; their positions are marked
#     on F.Fab. Panasonic's tuning: 3.9 pF / 0.6 pF / 1 nH (TDK's own board:
#     6.2 pF / 0.4 pF / 1.3 nH).
#   - Dwgs.User: the board edge, and Panasonic's ground requirement (GND at
#     least 12 mm long on both sides of the area, 20 mm deep).
#
# Run, then let KiCad serialize the files:
#   python scripting/gen_tdk_ant162442dt.py
#   kicad-cli fp upgrade --force footprints/Jonas.pretty
# 3D models: scripting/gen_package_models.py (PLAIN_BODIES, both names).
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_texas_bms_footprints import (LIB, f, uid, fp_line, fp_poly, rect_lines,  # noqa: E402
                                      fab_ref, pad, footprint)
from gen_texas_ref0038a import custom_pad  # noqa: E402

CHIP = "TDK_ANT162442DT-2001A2"
AREA = "TDK_ANT162442DT-2001A2_Antenna_8x5mm"
OX, OY = 6.15, 0.88            # chip centre in antenna-area coordinates


def a(x, y):
    """Antenna-area coordinates -> footprint coordinates."""
    return round(x - OX, 4), round(y - OY, 4)


def rect(x1, y1, x2, y2):
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def chip_lands():
    b = ""
    for num, x in (("1", -0.625), ("4", 0.625)):
        b += pad(num, x, 0, 0.35, 0.8, ["F.Cu"])
    for num, y in (("5", -0.235), ("2", 0.235)):
        b += pad(num, 0, y, 0.6, 0.26, ["F.Cu"])
    for x in (-0.6075, 0.6075):                       # resist openings
        b += fp_poly(rect(x - 0.1575, -0.365, x + 0.1575, 0.365), "F.Mask", 0, True)
    for y in (-0.21, 0.21):
        b += fp_poly(rect(-0.3, y - 0.155, 0.3, y + 0.155), "F.Mask", 0, True)
    for x in (-0.61, 0.61):                           # stencil
        b += pad("", x, 0, 0.23, 0.65, ["F.Paste"])
    for y in (-0.2, 0.2):
        b += pad("", 0, y, 0.55, 0.25, ["F.Paste"])
    return b


def fab_chip():
    # body 1.6 x 0.8; no pin-1 chamfer convention for antennas, mark the
    # 2.4 GHz end (terminal 1) with a short line
    b = rect_lines(-0.8, -0.4, 0.8, 0.4, "F.Fab", 0.1)
    b += fp_line(-0.55, -0.4, -0.55, 0.4, "F.Fab", 0.1)
    return b


def chip():
    descr = ("TDK ANT162442DT-2001A2 dual-band 2.4/5 GHz multilayer chip antenna, 1.6x0.8x0.4mm "
             "(EIA 0603), chip lands only (TDK data sheet Ver. 9.0 Dec. 2024 p.8: land pattern, "
             "solder-mask-defined resist openings drawn on F.Mask, stencil). Pads 1 = 2.4 GHz "
             "radiator, 4 = 5.5 GHz radiator, 2 (terminals 2+3) and 5 (5+6) = feed. Use "
             f"{AREA} for TDK's standard antenna pattern. Generated by scripting/gen_tdk_ant162442dt.py")
    b = chip_lands() + fab_chip() + fab_ref(0.4)
    # silkscreen: two lines above/below, clear of the lands
    b += fp_line(-0.3, -0.62, 0.3, -0.62, "F.SilkS", 0.12)
    b += fp_line(-0.3, 0.62, 0.3, 0.62, "F.SilkS", 0.12)
    b += rect_lines(-1.05, -0.65, 1.05, 0.65, "F.CrtYd", 0.05)
    return footprint(CHIP, descr, "TDK ANT162442DT chip antenna dual band 2.4GHz 5GHz WLAN Bluetooth",
                     b, -1.3, 1.3)


def keepout(x1, y1, x2, y2):
    pts = " ".join(f"(xy {f(x)} {f(y)})" for x, y in rect(x1, y1, x2, y2))
    return ('\t(zone\n\t\t(net 0)\n\t\t(net_name "")\n\t\t(layers "*.Cu")\n'
            f'\t\t(uuid "{uid()}")\n\t\t(name "Antenna keep-out")\n\t\t(hatch edge 0.5)\n'
            '\t\t(connect_pads\n\t\t\t(clearance 0)\n\t\t)\n\t\t(min_thickness 0.25)\n'
            '\t\t(filled_areas_thickness no)\n\t\t(keepout\n\t\t\t(tracks not_allowed)\n'
            '\t\t\t(vias not_allowed)\n\t\t\t(pads allowed)\n\t\t\t(copperpour not_allowed)\n'
            '\t\t\t(footprints allowed)\n\t\t)\n'
            '\t\t(placement\n\t\t\t(enabled no)\n\t\t\t(sheetname "")\n\t\t)\n'
            '\t\t(fill\n\t\t\t(thermal_gap 0.5)\n\t\t\t(thermal_bridge_width 0.5)\n\t\t)\n'
            f'\t\t(polygon\n\t\t\t(pts\n\t\t\t\t{pts}\n\t\t\t)\n\t\t)\n\t)\n')


def fp_text(s, x, y, layer, size=0.5):
    th = round(size * 0.15, 3)
    return (f'\t(fp_text user "{s}"\n\t\t(at {f(x)} {f(y)} 0)\n\t\t(layer "{layer}")\n'
            f'\t\t(uuid "{uid()}")\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size {f(size)} {f(size)})\n'
            f"\t\t\t\t(thickness {th})\n\t\t\t)\n\t\t)\n\t)\n")


def via(x, y):
    return (f'\t(pad "1" thru_hole circle\n\t\t(at {f(x)} {f(y)})\n\t\t(size 0.4 0.4)\n'
            '\t\t(drill 0.2)\n\t\t(layers "*.Cu")\n\t\t(remove_unused_layers yes)\n'
            f'\t\t(keep_end_layers yes)\n\t\t(uuid "{uid()}")\n\t)\n')


def area():
    descr = ("TDK ANT162442DT-2001A2 dual-band 2.4/5 GHz chip antenna with TDK's standard antenna "
             "pattern and 8x5mm keep-out at the board edge (TDK data sheet Ver. 9.0 Dec. 2024 p.8; "
             "identical to the Panasonic PAN9019/PAN9019A Module Integration Guide Rev. 1.0 sec. "
             "5.2.1.2). Origin at the chip centre, board edge at y -0.88. Top: 2.4 GHz arm, 5 GHz "
             "piece, 0.6mm feed strip to the area's lower edge (y 4.12); bottom: 5.1x0.65 strip, 5 "
             "vias D0.2. Rule area: no pour/tracks/vias on any copper layer. Ft 2.4 GHz, Ft 5 GHz "
             "(shunt C to GND at the arm ends) and Mt (shunt L at the port) are separate parts, "
             "marked on F.Fab. Generated by scripting/gen_tdk_ant162442dt.py")
    b = chip_lands() + fab_chip()
    # top copper (no mask openings): arm with tab -> pad 1, 5 GHz piece -> 4, feed -> 2
    arm = [a(0.2, 0.5), a(5.7, 0.5), a(5.7, 1.26), a(5.25, 1.26), a(5.25, 1.15), a(0.2, 1.15)]
    b += custom_pad("1", arm, ["F.Cu"], anchor=a(3.0, 0.825))
    hb = [a(6.6, 0.5), a(7.8, 0.5), a(7.8, 1.15), a(7.05, 1.15), a(7.05, 1.26), a(6.6, 1.26)]
    b += custom_pad("4", hb, ["F.Cu"], anchor=a(7.2, 0.825))
    x1, y1 = a(5.85, 0.985)
    x2, y2 = a(6.45, 5.0)
    b += pad("2", (x1 + x2) / 2, (y1 + y2) / 2, x2 - x1, y2 - y1, ["F.Cu"])
    # bottom strip + vias
    x1, y1 = a(0.2, 0.5)
    x2, y2 = a(5.3, 1.15)
    b += pad("1", (x1 + x2) / 2, (y1 + y2) / 2, x2 - x1, y2 - y1, ["B.Cu"])
    for X in (0.8, 1.8, 2.8, 3.8, 4.8):
        b += via(*a(X, 0.825))
    # keep-out (8 x 5 from the board edge)
    kx1, ky1 = a(0, 0)
    kx2, ky2 = a(8.0, 5.0)
    b += keepout(kx1, ky1, kx2, ky2)
    b += rect_lines(kx1, ky1, kx2, ky2, "F.Fab", 0.1)
    # board edge and the ground requirement (Dwgs.User)
    b += fp_line(kx1 - 12, ky1, kx2 + 12, ky1, "Dwgs.User", 0.1)
    b += fp_text("board edge", (kx1 + kx2) / 2, ky1 - 0.6, "Dwgs.User")
    b += rect_lines(kx1 - 12, ky1, kx2 + 12, ky1 + 20, "Dwgs.User", 0.1)
    b += fp_text("GND top+bottom: >= 12 mm each side, >= 20 mm deep (PAN9019 MIG 5.2.1.2)",
                 (kx1 + kx2) / 2, ky1 + 19.2, "Dwgs.User")
    # matching parts (F.Fab markers)
    for label, (X, Y) in (("Ft 2.4G", (0.0, 0.825)), ("Ft 5G", (8.0, 0.825)), ("Mt", (6.15, 5.6))):
        x, y = a(X, Y)
        b += rect_lines(x - 0.3, y - 0.15, x + 0.3, y + 0.15, "F.Fab", 0.05)
        b += fp_text(label, x, y + 0.6, "F.Fab", 0.4)
    b += fab_ref(0.5)
    # courtyard: the antenna copper and keep-out, leaving the area's left and
    # right 0.4 mm for the Ft capacitors; open at the board edge
    b += rect_lines(kx1 + 0.4, ky1, kx2 - 0.4, ky2, "F.CrtYd", 0.05)
    return footprint(AREA, descr, "TDK ANT162442DT chip antenna dual band WLAN keep-out layout",
                     b, ky2 + 1.0, ky2 + 2.2)


def main():
    for name, gen in ((CHIP, chip), (AREA, area)):
        path = os.path.join(LIB, name + ".kicad_mod")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(gen())
        print("wrote", path)


if __name__ == "__main__":
    main()

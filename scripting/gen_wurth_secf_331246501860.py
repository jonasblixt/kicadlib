#!/usr/bin/env python3
# Generates the Wurth WE-SECF 331246501860 SMT EMI contact finger (size 2460):
#   footprints/Jonas.pretty/Wurth_331246501860.kicad_mod
#   the symbol conn:Wurth_331246501860 in library/conn.kicad_sym
# For UPM V2 E1: the spring that bonds the anodized Hammond 1455A802 extrusion
# to the board, on the board's TOP side so that the board is assembled from one
# side. It presses on a stripped patch of the extrusion's roof, 4.45 mm above
# the board, inside the part's 3.7 to 5.8 mm working height. (The shorter
# 331256381840 does the same from the bottom side, against the floor.)
#
# Data sheet 331246501860 page 1:
#   part 5.0 +-0.1 long, 2.2 +-0.1 wide (2.6 over the side tabs), 6.0 +-0.1
#   high unloaded; the lower cage is 3.3 long and 3.7 high, the arm 1.4 wide;
#   the solder foot is 2.0 long and starts 0.65 from the foot end;
#   recommended working height 5.8 to 3.7 mm
#   land pattern: ONE pad, 2.0 x 2.2 mm
#   phosphor bronze, nickel plated, tin on the soldering area; MSL 1
# Wurth's STEP model agrees: the flat solder foot is 1.98 x 1.98 mm and starts
# 0.66 mm from the foot end, so the part reaches 1.65 mm beyond the pad centre
# at the foot end and 3.35 mm at the other end.
#
# Shape, from the data sheet's side view and the STEP: the arm leaves the foot
# at board level towards -X, turns in a loop at the -X end (the 1.4 mm wide
# tail) and rises as a ramp back over the cage. Its top is flat from X -0.4 to
# +1.65: above the pad, NOT at the loop end. A surface sliding along it should
# move from the loop towards the tip, +X: it then meets the ramp.
#
# Footprint frame: origin at the pad centre, the arm's loop towards -X.
# Wurth's cautions: keep solder out of the first bend of the spring, and do not
# compress it below the working height (it does not come back).
#
# 3D model: Wurth's own STEP (Download_STP_331246501860 rev1, file
# 33124x501860.stp, supplied by Jonas 2026-11-22), copied by hand to
# footprints/Jonas.3dshapes/Wurth_331246501860.step. In the file X is the length
# (foot end at -4.429, loop end at 0.57), Y the height (foot at 14.457) and Z
# the width (centre 0). Rotate (-90, 0, 180) and offset (-2.779, 0, -14.457)
# put the foot on the pad; measured on an STL export of a test board (see the
# review list).
#
# The symbol is saved in the order KiCad serializes it; check with a COPY of
# conn.kicad_sym (kicad-cli sym upgrade --force) that the block is unchanged.
#
#   python scripting/gen_wurth_secf_331246501860.py
import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_wurth_632723130112_symbol import block         # noqa: E402

NAME = "Wurth_331246501860"
REPO = Path(__file__).resolve().parent.parent
FP = REPO / "footprints" / "Jonas.pretty" / f"{NAME}.kicad_mod"
LIB = REPO / "library" / "conn.kicad_sym"
DATASHEET = "https://www.we-online.com/components/products/datasheet/331246501860.pdf"

LENGTH, WIDTH, WIDTH_TABS, HEIGHT = 5.0, 2.2, 2.6, 6.0
CAGE_L, CAGE_H, ARM_W = 3.3, 3.7, 1.4
PAD_L, PAD_W = 2.0, 2.2
PAD_FROM_END = 0.65                     # data sheet; 0.66 in Wurth's STEP
X_FOOT = PAD_L / 2 + PAD_FROM_END       # +1.65
X_ARM = X_FOOT - LENGTH                 # -3.35, the loop end
X_TOUCH = 0.6                           # middle of the arm's flat top (X -0.4 to 1.65 in the STEP)
MODEL_OFFSET, MODEL_ROTATE = (-2.779, 0, -14.457), (-90, 0, 180)
WORK_MIN, WORK_MAX = 3.7, 5.8

_n = 0


def uid():
    global _n
    _n += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"jonas-kicadlib/{NAME}/{_n}"))


def f(v):
    return f"{round(v, 4) + 0.0:g}"


def stroke(w):
    return f"\t\t(stroke\n\t\t\t(width {f(w)})\n\t\t\t(type solid)\n\t\t)\n"


def line(x1, y1, x2, y2, layer, w):
    return (f"\t(fp_line\n\t\t(start {f(x1)} {f(y1)})\n\t\t(end {f(x2)} {f(y2)})\n{stroke(w)}"
            f'\t\t(layer "{layer}")\n\t\t(uuid "{uid()}")\n\t)\n')


def rect(x1, y1, x2, y2, layer, w):
    return (f"\t(fp_rect\n\t\t(start {f(x1)} {f(y1)})\n\t\t(end {f(x2)} {f(y2)})\n{stroke(w)}"
            f'\t\t(fill no)\n\t\t(layer "{layer}")\n\t\t(uuid "{uid()}")\n\t)\n')


def text(kind, s, x, y, layer, size, th, hide=False):
    h = "\t\t(hide yes)\n" if hide else ""
    head = f'\t(property "{kind}" "{s}"' if kind != "user" else f'\t(fp_text user "{s}"'
    return (f"{head}\n\t\t(at {f(x)} {f(y)} 0)\n\t\t(layer \"{layer}\")\n{h}\t\t(uuid \"{uid()}\")\n"
            f"\t\t(effects\n\t\t\t(font\n\t\t\t\t(size {f(size)} {f(size)})\n"
            + (f"\t\t\t\t(thickness {f(th)})\n" if th else "") + "\t\t\t)\n\t\t)\n\t)\n")


SHORT = (f"Wurth WE-SECF 331246501860 SMT EMI contact finger, {LENGTH} x {WIDTH_TABS} x {HEIGHT} mm, "
         f"working height {WORK_MIN} to {WORK_MAX} mm")


def footprint():
    descr = (f"{SHORT} (size 2460), phosphor bronze, nickel plated, tin on the soldering area. Land pattern from the "
             f"Wurth data sheet 331246501860 page 1: one pad, {PAD_L} x {PAD_W} mm. Origin at the pad "
             f"centre, the loop of the spring arm towards -X. The pad starts {PAD_FROM_END} mm from the foot end (the "
             f"data sheet's figure; Wurth's STEP has 0.66), so the part spans X {f(X_ARM)} to {f(X_FOOT)}. "
             f"The arm turns at the -X end and rises as a ramp back over the cage: it touches with its flat top, above the pad, "
             f"X -0.4 to 1.65 (marked on F.Fab at {f(X_TOUCH)}). Let a surface slide along it towards +X. Unloaded "
             f"height {HEIGHT} mm; do not compress below {WORK_MIN} mm. Keep solder out of the spring's first bend. "
             f"Generated by scripting/gen_wurth_secf_331246501860.py. 3D model: Wurth's own STEP.")
    o = [f'(footprint "{NAME}"\n\t(version 20260206)\n\t(generator "pcbnew")\n\t(generator_version "10.0")\n'
         f'\t(layer "F.Cu")\n\t(descr "{descr}")\n'
         f'\t(tags "EMI contact finger spring ground chassis shield Wurth WE-SECF 2460")\n']
    hw = WIDTH_TABS / 2
    o.append(text("Reference", "REF**", (X_ARM + X_FOOT) / 2, -hw - 1.15, "F.SilkS", 1, 0.15))
    o.append(text("Value", NAME, (X_ARM + X_FOOT) / 2, hw + 1.25, "F.Fab", 1, 0.15))
    o.append(text("Datasheet", DATASHEET, 0, 0, "F.Fab", 1.27, 0, True))
    o.append(text("Description", SHORT, 0, 0, "F.Fab", 1.27, 0, True))
    o.append("\t(attr smd)\n\t(duplicate_pad_numbers_are_jumpers no)\n")
    ys = hw + 0.16
    for s in (-1, 1):                           # silk along both long sides
        o.append(line(X_ARM, s * ys, X_FOOT, s * ys, "F.SilkS", 0.12))
    o.append(line(X_ARM - 0.16, -ys, X_ARM - 0.16, ys, "F.SilkS", 0.12))   # bar at the arm end
    o.append(rect(X_ARM - 0.4, -hw - 0.4, X_FOOT + 0.4, hw + 0.4, "F.CrtYd", 0.05))
    o.append(rect(X_FOOT - CAGE_L, -WIDTH / 2, X_FOOT, WIDTH / 2, "F.Fab", 0.1))     # cage
    o.append(rect(X_ARM, -ARM_W / 2, X_FOOT - CAGE_L, ARM_W / 2, "F.Fab", 0.1))      # arm
    for dx, dy in ((0.3, 0.3), (0.3, -0.3)):    # where the arm touches, about
        o.append(line(X_TOUCH - dx, -dy, X_TOUCH + dx, dy, "F.Fab", 0.1))
    o.append(text("user", "${REFERENCE}", -2.5, 0, "F.Fab", 0.4, 0.06))
    o.append(f'\t(pad "1" smd roundrect\n\t\t(at 0 0)\n\t\t(size {f(PAD_L)} {f(PAD_W)})\n'
             f'\t\t(layers "F.Cu" "F.Paste" "F.Mask")\n\t\t(roundrect_rratio 0.1)\n\t\t(uuid "{uid()}")\n\t)\n')
    o.append("\t(embedded_fonts no)\n")
    o.append(f'\t(model "${{JONAS_KICADLIB}}/footprints/Jonas.3dshapes/{NAME}.step"\n'
             f"\t\t(offset\n\t\t\t(xyz {' '.join(f(v) for v in MODEL_OFFSET)})\n\t\t)\n"
             "\t\t(scale\n\t\t\t(xyz 1 1 1)\n\t\t)\n"
             f"\t\t(rotate\n\t\t\t(xyz {' '.join(f(v) for v in MODEL_ROTATE)})\n\t\t)\n\t)\n)\n")
    FP.write_text("".join(o), encoding="utf-8", newline="\n")


def prop(name, value, x, y, hide=False, justify=None):
    h = "\t\t\t(hide yes)\n" if hide else ""
    j = f"\t\t\t\t(justify {justify})\n" if justify else ""
    return (f'\t\t(property "{name}" "{value}"\n\t\t\t(at {f(x)} {f(y)} 0)\n\t\t\t(show_name no)\n'
            f"\t\t\t(do_not_autoplace no)\n{h}\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n"
            f"\t\t\t\t)\n{j}\t\t\t)\n\t\t)\n")


def polyline(pts, width):
    return ("\t\t\t(polyline\n\t\t\t\t(pts\n\t\t\t\t\t" + " ".join(f"(xy {f(x)} {f(y)})" for x, y in pts)
            + f"\n\t\t\t\t)\n\t\t\t\t(stroke\n\t\t\t\t\t(width {f(width)})\n\t\t\t\t\t(type default)\n\t\t\t\t)\n"
            "\t\t\t\t(fill\n\t\t\t\t\t(type none)\n\t\t\t\t)\n\t\t\t)\n")


def symbol():
    """A spring arm on its foot, pressing against a hatched surface (the enclosure)."""
    font = "\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n"
    s = [f'\t(symbol "{NAME}"\n\t\t(pin_numbers\n\t\t\t(hide yes)\n\t\t)\n\t\t(pin_names\n\t\t\t(offset 1.016)\n'
         "\t\t\t(hide yes)\n\t\t)\n\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n"
         "\t\t(in_pos_files yes)\n\t\t(duplicate_pin_numbers_are_jumpers no)\n"]
    s.append(prop("Reference", "E", 5.08, 1.27, justify="left"))
    s.append(prop("Value", NAME, 5.08, -1.27, justify="left"))
    s.append(prop("Footprint", f"Jonas:{NAME}", 0, 0, hide=True))
    s.append(prop("Datasheet", DATASHEET, 0, 0, hide=True))
    s.append(prop("Description", "SMT EMI contact finger (spring contact to a chassis), 5.0 x 2.6 x 6.0 mm, working "
                  "height 3.7 to 5.8 mm, phosphor bronze, nickel plated, WE-SECF", 0, 0, hide=True))
    s.append(prop("Manufacturer", "Wurth", 0, 0, hide=True))
    s.append(prop("Part Number", "331246501860", 0, 0, hide=True))
    s.append(f'\t\t(symbol "{NAME}_0_1"\n')
    s.append(polyline([(-3.81, 2.54), (3.81, 2.54)], 0.254))                        # the surface it presses on
    for x in (-3.175, -1.27, 0.635, 2.54):
        s.append(polyline([(x, 2.54), (x + 1.27, 3.81)], 0))
    s.append(polyline([(-2.54, -2.54), (2.54, -2.54), (-1.905, 1.27), (-1.27, 2.286), (0, 2.286), (0.635, 1.27)],
                      0.254))                                                       # foot, arm and its curl
    s.append("\t\t)\n")
    s.append(f'\t\t(symbol "{NAME}_1_1"\n\t\t\t(pin passive line\n\t\t\t\t(at 0 -5.08 90)\n\t\t\t\t(length 2.54)\n'
             f'\t\t\t\t(name "1"\n{font}\t\t\t\t)\n\t\t\t\t(number "1"\n{font}\t\t\t\t)\n\t\t\t)\n\t\t)\n')
    s.append("\t\t(embedded_fonts no)\n\t)")
    new = "".join(s)
    lib = LIB.read_text(encoding="utf-8")
    key = f'\t(symbol "{NAME}"\n'
    if key in lib:
        start = lib.index(key)
        lib = lib[:start] + new + lib[block(lib, start + 1):]
    else:                                   # before the shorter contact finger, the next Wurth part
        start = lib.index('\t(symbol "Wurth_331256381840"\n')
        lib = lib[:start] + new + "\n" + lib[start:]
    LIB.write_text(lib, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    footprint()
    symbol()
    print(f"{NAME}: part X {X_ARM:g} to {X_FOOT:g}, pad {PAD_L} x {PAD_W} at the origin, touches above the pad, about X {X_TOUCH:g}")

#!/usr/bin/env python3
# Generates the footprint of the Wurth WR-SMP 60124602122404, a straight SMP
# plug for through-hole reflow (THR), limited detent:
#   footprints/Jonas.pretty/Wurth_60124602122404.kicad_mod
# For the lfvna frontend: the board connector of the input coax (from the BNC
# in the front plate) and of the LO coax. KiCad has no SMP footprint.
#
# Data sheet 60124602122404 (rev 001.001, 2020-05-29) page 1, all in mm:
#   body 6 x 6, mating sleeve diameter 4.2, 6.6 high, 2.5 standoff
#   four ground posts 0.92 square on a 5.08 square
#   recommended hole pattern: four holes 1.36 +-0.05 on the 5.08 square;
#   a ground land 6.4 x 6.4 with R0.9 around each hole, a copper-free circle of
#   4.6 in the middle, and a slot 2.0 wide from that circle to the edge on the
#   side of the centre contact; the centre contact is an SMD pad 0.48 x 1.15,
#   on the axis, starting 2.41 from the centre
# Page 2: 50 Ohm, DC to 12 GHz, VSWR <= 1.5, 500 cycles, 45 N to engage,
#   >= 9 N to disengage, brass, gold over nickel, LCP insulator.
#
# Footprint frame: origin at the centre of the plug, the centre contact
# towards +Y. Pad 1 is the centre contact (SMD, on F.Cu only, so the input
# stays on L1 without a via). Pad 2 is ground: the four plated holes with
# round pads of 1.8 (the R0.9 of the land), and the C-shaped land as a custom
# SMD pad on F.Cu with paste for the reflow.
# Gap from pad 1 to the land: >= 0.76 mm (slot half width 1.0 minus 0.24).
#
# 3D model: Wurth's own STEP (STEP_60124602122404 rev1, supplied by Jonas
# 2026-12-20), copied to footprints/Jonas.3dshapes/Wurth_60124602122404.step.
# MODEL_OFFSET and MODEL_ROTATE put it on the pads; checked with
# scripting/render_footprints.py (see the F8 review list).
#
#   python scripting/gen_wurth_60124602122404.py
import math
import uuid
from pathlib import Path

NAME = "Wurth_60124602122404"
REPO = Path(__file__).resolve().parent.parent
FP = REPO / "footprints" / "Jonas.pretty" / f"{NAME}.kicad_mod"
DATASHEET = "https://www.we-online.com/components/products/datasheet/60124602122404.pdf"

BODY = 6.0
PITCH = 5.08
HOLE, HOLE_PAD = 1.36, 1.8
LAND, OPEN_D, SLOT_W = 6.4, 4.6, 2.0
C_W, C_L, C_FROM = 0.48, 1.15, 2.41
SLEEVE_D = 4.2
CRT = 3.75                              # land 3.2 + 0.5 (connector courtyard), rounded
MODEL_OFFSET = (0, 0, 1.4)
MODEL_ROTATE = (0, 0, -90)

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


def circle(r, layer, w):
    return (f"\t(fp_circle\n\t\t(center 0 0)\n\t\t(end {f(r)} 0)\n{stroke(w)}"
            f'\t\t(fill no)\n\t\t(layer "{layer}")\n\t\t(uuid "{uid()}")\n\t)\n')


def text(kind, s, x, y, layer, size, th, hide=False):
    h = "\t\t(hide yes)\n" if hide else ""
    head = f'\t(property "{kind}" "{s}"' if kind != "user" else f'\t(fp_text user "{s}"'
    return (f"{head}\n\t\t(at {f(x)} {f(y)} 0)\n\t\t(layer \"{layer}\")\n{h}\t\t(uuid \"{uid()}\")\n"
            f"\t\t(effects\n\t\t\t(font\n\t\t\t\t(size {f(size)} {f(size)})\n"
            + (f"\t\t\t\t(thickness {f(th)})\n" if th else "") + "\t\t\t)\n\t\t)\n\t)\n")


def land_outline():
    """The C-shaped ground land: square minus the circle, open at +Y through the slot."""
    h, r, s = LAND / 2, OPEN_D / 2, SLOT_W / 2
    yc = math.sqrt(r * r - s * s)                  # where the slot meets the circle
    a0 = math.degrees(math.atan2(yc, -s))          # left slot wall, about 116 degrees
    a1 = math.degrees(math.atan2(yc, s)) + 360     # right slot wall, about 424 degrees
    pts = [(s, h), (h, h), (h, -h), (-h, -h), (-h, h), (-s, h), (-s, yc)]
    n = 60
    for i in range(1, n):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((r * math.cos(a), r * math.sin(a)))
    pts.append((s, yc))
    return pts


SHORT = "Wurth WR-SMP 60124602122404 SMP plug, straight, through-hole reflow, limited detent, 50 Ohm, DC to 12 GHz"


def footprint():
    descr = (f"{SHORT}. Body {BODY} x {BODY} mm, 6.6 mm high. Land pattern from the Wurth data sheet page 1: "
             f"four ground holes {HOLE} mm on a {PITCH} mm square (round pads {HOLE_PAD} mm, the R0.9 of the land), "
             f"a C-shaped ground land {LAND} mm square with a {OPEN_D} mm copper-free circle and a {SLOT_W} mm slot, "
             f"and the centre contact as an SMD pad {C_W} x {C_L} mm starting {C_FROM} mm from the centre. "
             f"Origin at the centre, the centre contact towards +Y. Generated by scripting/gen_wurth_60124602122404.py. "
             f"3D model: Wurth's own STEP.")
    o = [f'(footprint "{NAME}"\n\t(version 20260206)\n\t(generator "pcbnew")\n\t(generator_version "10.0")\n'
         f'\t(layer "F.Cu")\n\t(descr "{descr}")\n'
         f'\t(tags "SMP coaxial connector plug THR Wurth WR-SMP")\n']
    o.append(text("Reference", "REF**", 0, -4.8, "F.SilkS", 1, 0.15))
    o.append(text("Value", NAME, 0, 5.0, "F.Fab", 1, 0.15))
    o.append(text("Datasheet", DATASHEET, 0, 0, "F.Fab", 1.27, 0, True))
    o.append(text("Description", SHORT, 0, 0, "F.Fab", 1.27, 0, True))
    o.append("\t(attr through_hole)\n\t(duplicate_pad_numbers_are_jumpers no)\n")
    sl = 3.65                                       # silk outside the land and the hole pads
    o.append(line(-sl, -sl, sl, -sl, "F.SilkS", 0.12))
    o.append(line(-sl, -sl, -sl, sl, "F.SilkS", 0.12))
    o.append(line(sl, -sl, sl, sl, "F.SilkS", 0.12))
    for s in (-1, 1):                               # gap for the centre pad at +Y
        o.append(line(s * sl, sl, s * 0.85, sl, "F.SilkS", 0.12))
    o.append(rect(-CRT, -CRT, CRT, CRT, "F.CrtYd", 0.05))
    o.append(rect(-BODY / 2, -BODY / 2, BODY / 2, BODY / 2, "F.Fab", 0.1))
    o.append(circle(SLEEVE_D / 2, "F.Fab", 0.1))
    o.append(text("user", "${REFERENCE}", 0, 0, "F.Fab", 0.8, 0.12))
    cy = C_FROM + C_L / 2
    o.append(f'\t(pad "1" smd rect\n\t\t(at 0 {f(cy)})\n\t\t(size {f(C_W)} {f(C_L)})\n'
             f'\t\t(layers "F.Cu" "F.Paste" "F.Mask")\n\t\t(uuid "{uid()}")\n\t)\n')
    p = PITCH / 2
    for x, y in ((-p, -p), (p, -p), (p, p), (-p, p)):
        o.append(f'\t(pad "2" thru_hole circle\n\t\t(at {f(x)} {f(y)})\n\t\t(size {f(HOLE_PAD)} {f(HOLE_PAD)})\n'
                 f'\t\t(drill {f(HOLE)})\n\t\t(layers "*.Cu" "*.Mask")\n\t\t(remove_unused_layers no)\n'
                 f'\t\t(uuid "{uid()}")\n\t)\n')
    # The land as a custom pad: its anchor sits in the copper at -Y, and the
    # primitive coordinates are relative to the anchor.
    ay = -(OPEN_D / 2 + LAND / 2) / 2
    pts = " ".join(f"(xy {f(x)} {f(y - ay)})" for x, y in land_outline())
    o.append(f'\t(pad "2" smd custom\n\t\t(at 0 {f(ay)})\n\t\t(size 0.5 0.5)\n'
             f'\t\t(layers "F.Cu" "F.Paste" "F.Mask")\n\t\t(options\n\t\t\t(clearance outline)\n\t\t\t(anchor circle)\n\t\t)\n'
             f'\t\t(primitives\n\t\t\t(gr_poly\n\t\t\t\t(pts\n\t\t\t\t\t{pts}\n'
             f'\t\t\t\t)\n\t\t\t\t(width 0)\n\t\t\t\t(fill yes)\n\t\t\t)\n\t\t)\n\t\t(uuid "{uid()}")\n\t)\n')
    o.append("\t(embedded_fonts no)\n")
    o.append(f'\t(model "${{JONAS_KICADLIB}}/footprints/Jonas.3dshapes/{NAME}.step"\n'
             f"\t\t(offset\n\t\t\t(xyz {' '.join(f(v) for v in MODEL_OFFSET)})\n\t\t)\n"
             "\t\t(scale\n\t\t\t(xyz 1 1 1)\n\t\t)\n"
             f"\t\t(rotate\n\t\t\t(xyz {' '.join(f(v) for v in MODEL_ROTATE)})\n\t\t)\n\t)\n)\n")
    FP.write_text("".join(o), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    footprint()
    print(f"wrote {FP}")

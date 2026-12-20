#!/usr/bin/env python3
# Generates the symbol logic:74CBTLV3253 (dual 4:1 FET switch, TSSOP16,
# SOT403-1) with its switches drawn (Jonas, 2026-12-20), instead of the pin
# groups of docs/symbol-style.md. The title band, pin names and text fields
# follow that style.
#
# Pinout: Nexperia 74CBTLV3253 Rev. 7 (23 April 2024), Table 2.
# Function: Table 3 of the same data sheet. nOE HIGH disconnects switch n.
# With nOE LOW, S1 S0 = LL, LH, HL, HH connects nA to nB1, nB2, nB3, nB4.
# S0 and S1 are common to both switches.
#
# What the symbol shows, per switch: an enable contact, closed by nOE LOW,
# and a four-way selector. The number at each contact is S1 S0. The dashed
# lines are control: "1 of 4" moves both selectors together. Drawn with
# S1 S0 = 00 and both enables open.
# The drawing shows the function, not the circuit: the part has one FET per
# path (nA to nBx), not two contacts in series, so the on-resistance is that
# of one FET.
#
# Pin types: the switch pins carry analog signals both ways (passive). Nexperia
# advises a pull-up from nOE to VCC, so that the switches stay off during
# power-up.
#
#   python scripting/gen_74cbtlv3253_symbol.py [--replace] library/logic.kicad_sym
#   kicad-cli sym upgrade --force library/logic.kicad_sym
import argparse
import math
import sys

from gen_ic_symbol import GRID, LINE, fmt, pin, prop, text

NAME = "74CBTLV3253"
TITLE = "Dual 4:1 Switch"
PROPS = {
    "Footprint": "Package_SO:TSSOP-16_4.4x5mm_P0.65mm",
    "Datasheet": "https://assets.nexperia.com/documents/data-sheet/74CBTLV3253.pdf",
    "Description": "Dual 1-of-4 FET multiplexer/demultiplexer, common select, separate output enables, 2.3 V to 3.6 V, TSSOP-16",
    "Manufacturer": "Nexperia",
    "Part Number": "74CBTLV3253PW,118",
    "ki_keywords": "analog switch multiplexer bus-switch mixer",
    "ki_fp_filters": "TSSOP*4.4x5mm*P0.65mm*",
}
# (A, OE, (B1, B2, B3, B4)) as (number, name), and the y of the A pin
SWITCHES = [
    (("7", "1A"), ("1", "~{1OE}"), (("6", "1B1"), ("5", "1B2"), ("4", "1B3"), ("3", "1B4")), 12 * GRID),
    (("9", "2A"), ("15", "~{2OE}"), (("10", "2B1"), ("11", "2B2"), ("12", "2B3"), ("13", "2B4")), 6 * GRID),
]

W, H = 11 * GRID, 18 * GRID
BAND = H - 2 * GRID
R = 0.508                       # contact circle
X_EN1, X_EN2 = 6.35, 10.16      # enable contact
X_POLE, X_B = 12.7, 17.78       # selector: pole and the four contacts
X_LINE = 22.606                 # the B lines end here, left of the pin names
X_SEL = (X_POLE + X_B) / 2      # control line of the selectors
X_OE = (X_EN1 + X_EN2) / 2
BOX = (11.43, 19.05)            # "1 of 4"


def poly(*pts, width=LINE, kind="solid"):
    xy = " ".join(f"(xy {fmt(x)} {fmt(y)})" for x, y in pts)
    return (f"\t\t\t(polyline (pts {xy}) (stroke (width {fmt(width)}) (type {kind})) (fill (type none)))\n")


def contact(x, y):
    return (f"\t\t\t(circle (center {fmt(x)} {fmt(y)}) (radius {R}) "
            f"(stroke (width {LINE}) (type solid)) (fill (type none)))\n")


def rect(x1, y1, x2, y2):
    return (f"\t\t\t(rectangle (start {fmt(x1)} {fmt(y1)}) (end {fmt(x2)} {fmt(y2)}) "
            f"(stroke (width {LINE}) (type solid)) (fill (type none)))\n")


def blade(x1, y1, x2, y2):
    """A switch blade from the edge of the contact circle at (x1, y1)."""
    d = math.hypot(x2 - x1, y2 - y1)
    return poly((x1 + (x2 - x1) * R / d, y1 + (y2 - y1) * R / d), (x2, y2), width=0.4064)


def left(p, typ, y):
    return pin(*p, typ, -5.08, y, 0)


def right(p, typ, y):
    return pin(*p, typ, W + 5.08, y, 180)


def build():
    g = [rect(0, H, W, 0), poly((0, BAND), (W, BAND)), text(TITLE, W / 2, BAND + GRID, 2.032)]
    p = []
    for a, oe, bs, y in SWITCHES:
        ys = [y + 2 * GRID, y + GRID, y - GRID, y - 2 * GRID]
        p += [left(a, "passive", y), left(oe, "input", y - 2 * GRID)]
        # enable contact, open
        g += [poly((4.064, y), (X_EN1 - R, y)), contact(X_EN1, y), contact(X_EN2, y),
              blade(X_EN1, y, X_EN2 - 0.2, y + 1.524), poly((X_EN2 + R, y), (X_POLE - R, y))]
        g.append(poly((5.588, y - 2 * GRID), (X_OE, y - 2 * GRID), (X_OE, y + 0.7), width=0, kind="dash"))
        # selector, at B1
        g.append(contact(X_POLE, y))
        d = math.hypot(X_B - X_POLE, ys[0] - y)
        g.append(blade(X_POLE, y, X_B - (X_B - X_POLE) * R / d, ys[0] - (ys[0] - y) * R / d))
        for code, b, yb in zip(("00", "01", "10", "11"), bs, ys):
            p.append(right(b, "passive", yb))
            g += [contact(X_B, yb), poly((X_B + R, yb), (X_LINE, yb)),
                  text(code, (X_B + R + X_LINE) / 2, yb + 0.9, 1.016)]
        g.append(text("S1 S0", (X_B + R + X_LINE) / 2, ys[0] + 2.54, 1.016))
    # select
    y_s0, y_s1 = 2 * GRID, GRID
    g += [poly((4.064, y_s0), (BOX[0], y_s0)), poly((4.064, y_s1), (BOX[0], y_s1)),
          rect(BOX[0], y_s0 + 1.27, BOX[1], y_s1 - 1.27), text("1 of 4", X_SEL, (y_s0 + y_s1) / 2, 1.27),
          poly((X_SEL, y_s0 + 1.27), (X_SEL, SWITCHES[0][3] + GRID), width=0, kind="dash")]
    p += [left(("14", "S0"), "input", y_s0), left(("2", "S1"), "input", y_s1),
          right(("16", "VCC"), "power_in", y_s0), right(("8", "GND"), "power_in", y_s1)]

    out = [f'\t(symbol "{NAME}"\n\t\t(pin_names\n\t\t\t(offset 1.016)\n\t\t)\n'
           "\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n"
           "\t\t(in_pos_files yes)\n\t\t(duplicate_pin_numbers_are_jumpers no)\n",
           prop("Reference", "U", 0, H + 0.254, hide=False, justify="justify left bottom"),
           prop("Value", NAME, 0.254, -1.524, hide=False, justify="justify left top")]
    for i, (k, v) in enumerate(PROPS.items()):
        out.append(prop(k, v, 0, -5.08 - GRID * i))
    out += [f'\t\t(symbol "{NAME}_0_1"\n', *g, "\t\t)\n", f'\t\t(symbol "{NAME}_1_1"\n', *p, "\t\t)\n",
            "\t\t(embedded_fonts no)\n\t)\n"]
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("library")
    ap.add_argument("--replace", action="store_true", help="remove an existing symbol of the same name first")
    a = ap.parse_args()
    raw = open(a.library, "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")
    head = f'\t(symbol "{NAME}"\n'
    if head in txt:
        if not a.replace:
            sys.exit(f"{NAME} is already in {a.library}; use --replace")
        i = txt.index(head)
        txt = txt[:i] + txt[txt.index("\n\t)\n", i) + 4:]
    end = txt.rstrip().rindex(")")
    open(a.library, "wb").write((txt[:end] + build() + txt[end:]).replace("\n", nl).encode("utf-8"))
    print(f"{NAME}: now run: kicad-cli sym upgrade --force {a.library}")


if __name__ == "__main__":
    main()

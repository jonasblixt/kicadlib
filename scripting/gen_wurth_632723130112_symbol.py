#!/usr/bin/env python3
# Generates the symbol conn:Wurth_632723130112 (USB Type-C receptacle, 24 pin)
# in library/conn.kicad_sym, drawn as the connector's mating face so that a pin
# can be found on the real part from the schematic (Jonas, 2026-11-22; after the
# 12401598E4_2A symbol shown on the KiCad forum).
#
# What the symbol shows: the view INTO the receptacle (Wurth data sheet rev
# 002.000 p.1 detail A, the same as the USB Type-C specification's receptacle
# front view), turned a quarter turn clockwise so the pins come out sideways:
#
#     front view            in the symbol
#     A1 ........ A12       B12 | A1      the A row is the right-hand column,
#     B12 ....... B1         :  |  :      A1 at the top; the B row the left-hand
#                           B1  | A12     column, B12 at the top
#
# The A row is the one away from the board (top side) on this mid-mount part:
# detail A draws A1/A12 above the tongue with the stakes pointing down.
#
# Drawn: the shell as a stadium (outer and inner wall), the tongue, one filled
# contact per pin on the tongue's side facing that pin, and two notes in the
# upper end of the shell. Not to scale: the opening is 8.34 x 2.56 mm, the
# symbol is 2.54 mm per contact (0.5 mm on the part) and wide enough for the
# pin names. Pin names are the data sheet's, except A5/B5, which keep CC1/CC2
# (the data sheet says CC/VCONN, which is the plug's view). All pins passive,
# one S1 pin for the shell (every shell pad of the footprint is S1).
#
# The symbol's properties (footprint, data sheet, description, part number) are
# kept from the existing symbol; only pin_names offset and the Reference and
# Value positions are set here. The library is serialized by KiCad afterwards:
# upgrade a COPY of conn.kicad_sym (kicad-cli sym upgrade --force) and check
# that only this symbol differs.
#
#   python scripting/gen_wurth_632723130112_symbol.py
import math
import re
from pathlib import Path

NAME = "Wurth_632723130112"
LIB = Path(__file__).resolve().parent.parent / "library" / "conn.kicad_sym"

P = 2.54
YC = 1.27               # shell centre; puts every pin on the 2.54 mm grid
HW = 11.43              # shell half width
WALL = 0.762            # shell wall, drawn
HS = 6.5 * P            # half length of the shell's straight part
PIN_L = 6.35            # long enough for the pin number and a GND bar across the pin
TONGUE_HW = 1.27
TONGUE_HL = 6 * P
CONTACT_L, CONTACT_W = 0.9, 1.1
NAME_OFFSET = 1.27

A = ["GND", "SSTXP1", "SSTXN1", "VBUS", "CC1", "DP1", "DN1", "SBU1", "VBUS", "SSRXN2", "SSRXP2", "GND"]
B = ["GND", "SSTXP2", "SSTXN2", "VBUS", "CC2", "DP2", "DN2", "SBU2", "VBUS", "SSRXN1", "SSRXP1", "GND"]


def f(v):
    return f"{round(v, 4) + 0.0:g}"     # + 0.0: no "-0"


def row_y(i):
    """Y of the i-th contact position from the top (0..11)."""
    return YC + 5.5 * P - i * P


def stadium(hw, n=24):
    pts = []
    for k in range(n + 1):          # upper end, right to left
        a = math.pi * k / n
        pts.append((hw * math.cos(a), YC + HS + hw * math.sin(a)))
    for k in range(n + 1):          # lower end, left to right
        a = math.pi + math.pi * k / n
        pts.append((hw * math.cos(a), YC - HS + hw * math.sin(a)))
    pts.append(pts[0])
    return pts


def polyline(pts, width, fill):
    rows = []
    for i in range(0, len(pts), 5):
        rows.append("\t\t\t\t\t" + " ".join(f"(xy {f(x)} {f(y)})" for x, y in pts[i:i + 5]))
    return ("\t\t\t(polyline\n\t\t\t\t(pts\n" + "\n".join(rows) + "\n\t\t\t\t)\n"
            f"\t\t\t\t(stroke\n\t\t\t\t\t(width {f(width)})\n\t\t\t\t\t(type default)\n\t\t\t\t)\n"
            f"\t\t\t\t(fill\n\t\t\t\t\t(type {fill})\n\t\t\t\t)\n\t\t\t)\n")


def rectangle(x1, y1, x2, y2, width, fill):
    return (f"\t\t\t(rectangle\n\t\t\t\t(start {f(x1)} {f(y1)})\n\t\t\t\t(end {f(x2)} {f(y2)})\n"
            f"\t\t\t\t(stroke\n\t\t\t\t\t(width {f(width)})\n\t\t\t\t\t(type default)\n\t\t\t\t)\n"
            f"\t\t\t\t(fill\n\t\t\t\t\t(type {fill})\n\t\t\t\t)\n\t\t\t)\n")


def text(s, x, y, size):
    return (f'\t\t\t(text "{s}"\n\t\t\t\t(at {f(x)} {f(y)} 0)\n\t\t\t\t(effects\n\t\t\t\t\t(font\n'
            f"\t\t\t\t\t\t(size {f(size)} {f(size)})\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t)\n")


def pin(number, name, x, y, angle):
    font = "\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n"
    return (f"\t\t\t(pin passive line\n\t\t\t\t(at {f(x)} {f(y)} {angle})\n\t\t\t\t(length {f(PIN_L)})\n"
            f'\t\t\t\t(name "{name}"\n{font}\t\t\t\t)\n\t\t\t\t(number "{number}"\n{font}\t\t\t\t)\n\t\t\t)\n')


def body():
    g = [f'\t\t(symbol "{NAME}_0_1"\n']
    # in the order KiCad saves them: rectangles, polylines, text
    g.append(rectangle(-TONGUE_HW, YC + TONGUE_HL, TONGUE_HW, YC - TONGUE_HL, 0.1524, "none"))
    for s in (-1, 1):
        for i in range(12):
            y = row_y(i)
            g.append(rectangle(s * TONGUE_HW, y + CONTACT_W / 2, s * (TONGUE_HW + CONTACT_L), y - CONTACT_W / 2,
                               0, "outline"))
    g.append(polyline(stadium(HW - WALL), 0.1524, "none"))
    g.append(polyline(stadium(HW), 0.254, "background"))
    g.append(text("Front view", 0, YC + HS + 5.4, 1.27))
    g.append(text("A row: top side", 0, YC + HS + 2.6, 1.0))
    g.append("\t\t)\n")
    g.append(f'\t\t(symbol "{NAME}_1_1"\n')
    x = HW + PIN_L
    for i in range(12):
        g.append(pin(f"A{i + 1}", A[i], x, row_y(i), 180))
    for n in range(1, 13):          # B12 at the top, saved in number order
        g.append(pin(f"B{n}", B[n - 1], -x, row_y(12 - n), 0))
    g.append(pin("S1", "SHIELD", 0, YC - HS - HW - PIN_L, 90))
    g.append("\t\t)\n")
    return "".join(g)


def block(text_, start):
    depth, i = 0, start
    while True:
        c = text_[i]
        if c == '"':                # skip strings
            i += 1
            while text_[i] != '"':
                i += 2 if text_[i] == "\\" else 1
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1


def set_at(head, prop, x, y, justify):
    m = re.search(rf'\(property "{prop}" "[^"]*"\n\t\t\t\(at [^)]*\)', head)
    assert m, prop
    new = re.sub(r"\(at [^)]*\)", f"(at {f(x)} {f(y)} 0)", m.group(0))
    head = head[:m.start()] + new + head[m.end():]
    m = re.search(rf'\(property "{prop}"', head)
    j = head.index("(justify", m.start())
    return head[:j] + f"(justify {justify})" + head[head.index(")", j) + 1:]


def main():
    lib = LIB.read_text(encoding="utf-8")
    start = lib.index(f'\t(symbol "{NAME}"\n') + 1
    end = block(lib, start)
    old = lib[start:end]
    head = old[:old.index(f'\t\t(symbol "{NAME}_0_1"')]
    head = re.sub(r"\(offset [^)]*\)", f"(offset {f(NAME_OFFSET)})", head, count=1)
    head = set_at(head, "Reference", -HW, YC + HS + HW - 1.27, "left bottom")
    head = set_at(head, "Value", 1.27, YC - HS - HW - 1.27, "left top")
    new = head + body() + "\t\t(embedded_fonts no)\n\t)"
    LIB.write_text(lib[:start] + new + lib[end:], encoding="utf-8", newline="\n")
    print(f"{NAME}: shell {2 * HW:g} x {2 * (HS + HW):g}, pins at x +-{HW + PIN_L:g}, "
          f"y {row_y(0):g} to {row_y(11):g}, S1 at (0, {YC - HS - HW - PIN_L:g})")


if __name__ == "__main__":
    main()

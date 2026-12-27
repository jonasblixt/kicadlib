#!/usr/bin/env python3
# Generates two logic symbols with their function drawn in the body (Jonas,
# 2026-12-21), instead of the pin groups of docs/symbol-style.md. Pin numbers,
# pin types and text fields follow that style. No title band: the drawing
# says what the part is.
#
# logic:74LVC1G123 (single retriggerable monostable, Nexperia 74LVC1G123DP,
# TSSOP8). Pinout: Nexperia 74LVC1G123 Rev. 5 (14 June 2016), Table 3.
# Drawing: Fig 1 (logic symbol) of the same data sheet: a Schmitt-trigger
# buffer at each input, ~A inverted; one AND gate of A, B and CLR triggers the
# monostable; CLR also resets it (R, active low). CEXT and REXT/CEXT leave the
# top of the monostable, REXT/CEXT above as in Fig 2 (logic diagram). The pulse
# in the box is only a sign for "one-shot". VCC and GND on the left, above the
# inputs.
#
# logic:SN74LVC1G74 (D flip-flop with preset and clear, TI SN74LVC1G74DCTR,
# SSOP-8 DCT). Pinout: TI SCES794G (September 2021), Figure 5-1 and the pin
# table. Drawing: a standard D flip-flop: D and the clock (wedge) on the left,
# Q and ~Q on the right, ~PRE on top and ~CLR at the bottom, active low
# (bubble), VCC and GND beside them. Function: Table 8-1: PRE low sets Q, CLR
# low clears it, and the rising clock edge stores D. The Value sits left of the
# bottom-left corner, because ~CLR leaves the middle of the bottom edge.
#
#   python scripting/gen_logic_block_symbols.py [--replace] library/logic.kicad_sym
#   kicad-cli sym upgrade --force library/logic.kicad_sym
import argparse
import sys

from gen_ic_symbol import GRID, LINE, fmt, prop

THIN = 0.1524   # Schmitt-trigger sign


def poly(*pts, width=LINE, fill="none"):
    xy = " ".join(f"(xy {fmt(x)} {fmt(y)})" for x, y in pts)
    return f"\t\t\t(polyline (pts {xy}) (stroke (width {fmt(width)}) (type solid)) (fill (type {fill})))\n"


def rect(x1, y1, x2, y2):
    return (f"\t\t\t(rectangle (start {fmt(x1)} {fmt(y1)}) (end {fmt(x2)} {fmt(y2)}) "
            f"(stroke (width {LINE}) (type solid)) (fill (type none)))\n")


def circle(x, y, r, fill="none"):
    return (f"\t\t\t(circle (center {fmt(x)} {fmt(y)}) (radius {fmt(r)}) "
            f"(stroke (width {LINE}) (type solid)) (fill (type {fill})))\n")


def arc(start, mid, end):
    return (f"\t\t\t(arc (start {fmt(start[0])} {fmt(start[1])}) (mid {fmt(mid[0])} {fmt(mid[1])}) "
            f"(end {fmt(end[0])} {fmt(end[1])}) (stroke (width {LINE}) (type solid)) (fill (type none)))\n")


def label(s, x, y, size=1.27, justify=None):
    j = f" (justify {justify})" if justify else ""
    return (f'\t\t\t(text "{s}" (at {fmt(x)} {fmt(y)} 0) '
            f"(effects (font (size {fmt(size)} {fmt(size)})){j}))\n")


def pin(num, name, typ, x, y, ang, shape="line"):
    eff = "(effects (font (size 1.27 1.27)))"
    return (f"\t\t\t(pin {typ} {shape} (at {fmt(x)} {fmt(y)} {ang}) (length 5.08)\n"
            f'\t\t\t\t(name "{name}" {eff})\n\t\t\t\t(number "{num}" {eff})\n\t\t\t)\n')


def schmitt(x, y, bubble=False):
    """Input buffer with the hysteresis sign, input at x, output at x + 3.81."""
    x1 = x + 1.27
    if bubble:   # the bubble sits at the buffer input, as in the data sheet
        g = [poly((x, y), (x1 - 0.762, y)), circle(x1 - 0.381, y, 0.381)]
    else:
        g = [poly((x, y), (x1, y))]
    g.append(poly((x1, y - 1.143), (x1, y + 1.143), (x1 + 2.54, y), (x1, y - 1.143)))
    cx, s = x1 + 0.889, 0.38
    g.append(poly((cx - s * 1.6, y - s), (cx + s * 0.6, y - s), (cx + s * 0.6, y + s), width=THIN))
    g.append(poly((cx - s * 0.6, y - s), (cx - s * 0.6, y + s), (cx + s * 1.6, y + s), width=THIN))
    return g, x1 + 2.54


# ------------------------------------------------------------------ 74LVC1G123
def one_shot():
    W, H = 14 * GRID, 8 * GRID
    y_a, y_b, y_clr = 12.7, 7.62, 2.54
    y_q, y_rc, y_c = 7.62, 17.78, 15.24
    g = [rect(0, H, W, 0)]
    x_in = 6.35                                   # graphics start right of the pin names
    ga, xa = schmitt(x_in - 1.27, y_a, bubble=True)
    gb, xb = schmitt(x_in - 1.27, y_b)
    gc, xc = schmitt(x_in - 1.27, y_clr)
    g += ga + gb + gc
    # AND gate: flat back at x_and, three inputs
    x_and, y_and, h = 13.97, 11.43, 2.286
    xm = x_and + 1.524
    g += [poly((xm, y_and + h), (x_and, y_and + h), (x_and, y_and - h), (xm, y_and - h)),
          arc((xm, y_and - h), (xm + h, y_and), (xm, y_and + h))]
    g.append(poly((xa, y_a), (x_and, y_a)))
    g.append(poly((xb, y_b), (11.43, y_b), (11.43, y_and), (x_and, y_and)))
    # monostable box
    bx0, by0, bx1, by1 = 20.32, 1.27, 27.94, 13.97
    g.append(rect(bx0, by1, bx1, by0))
    g.append(poly((xm + h, y_and), (bx0, y_and)))
    # CLR: to the AND gate and to the reset input (active low)
    g += [poly((xc, y_clr), (bx0 - 0.762, y_clr)), circle(bx0 - 0.381, y_clr, 0.381),
          poly((12.7, y_clr), (12.7, 10.16), (x_and, 10.16)), circle(12.7, y_clr, 0.3, fill="outline"),
          label("R", bx0 + 0.508, y_clr, 1.27, "left")]
    # pulse sign
    cx, cy = (bx0 + bx1) / 2, 7.62
    g.append(poly((cx - 2.54, cy - 1.27), (cx - 1.27, cy - 1.27), (cx - 1.27, cy + 1.27),
                  (cx + 1.27, cy + 1.27), (cx + 1.27, cy - 1.27), (cx + 2.54, cy - 1.27), width=THIN))
    # output and the timing pins, which leave the top of the box, REXT/CEXT
    # above CEXT as in Fig 2 (the lines would cross the other way round)
    name_end = lambda n: W - 1.016 - 1.15 * len(n) - 0.508   # noqa: E731
    g += [poly((bx1, y_q), (name_end("Q"), y_q)),
          poly((bx0 + 1.27, by1), (bx0 + 1.27, y_rc), (name_end("REXT/CEXT"), y_rc)),
          poly((bx1 - 2.54, by1), (bx1 - 2.54, y_c), (name_end("CEXT"), y_c))]
    p = [pin("8", "VCC", "power_in", -5.08, 17.78, 0), pin("4", "GND", "power_in", -5.08, 15.24, 0),
         pin("1", "~{A}", "input", -5.08, y_a, 0), pin("2", "B", "input", -5.08, y_b, 0),
         pin("3", "~{CLR}", "input", -5.08, y_clr, 0),
         pin("5", "Q", "output", W + 5.08, y_q, 180),
         pin("7", "REXT/CEXT", "passive", W + 5.08, y_rc, 180),
         pin("6", "CEXT", "passive", W + 5.08, y_c, 180)]
    props = {
        "Footprint": "Package_SO:SSOP-8_2.95x2.8mm_P0.65mm",
        "Datasheet": "https://assets.nexperia.com/documents/data-sheet/74LVC1G123.pdf",
        "Description": "Single retriggerable monostable multivibrator, Schmitt trigger inputs, 1.65 V to 5.5 V, TSSOP8 (SOT505-2)",
        "Manufacturer": "Nexperia",
        "Part Number": "74LVC1G123DP,125",
        "ki_keywords": "logic monostable one-shot timer",
        "ki_fp_filters": "SSOP*2.95x2.8mm*P0.65mm*",
    }
    return "74LVC1G123", W, H, g, p, props, None


# ------------------------------------------------------------------ SN74LVC1G74
def flip_flop():
    W, H = 8 * GRID, 10 * GRID
    y_d, y_clk = 17.78, 7.62
    x_pc, x_pwr = W / 2, W - GRID     # ~PRE and ~CLR centred, the supplies beside them
    g = [rect(0, H, W, 0)]
    p = [pin("2", "D", "input", -5.08, y_d, 0), pin("1", "CLK", "input", -5.08, y_clk, 0, "clock"),
         pin("5", "Q", "output", W + 5.08, y_d, 180), pin("3", "~{Q}", "output", W + 5.08, y_clk, 180),
         pin("7", "~{PRE}", "input", x_pc, H + 5.08, 270, "inverted"),
         pin("6", "~{CLR}", "input", x_pc, -5.08, 90, "inverted"),
         pin("8", "VCC", "power_in", x_pwr, H + 5.08, 270),
         pin("4", "GND", "power_in", x_pwr, -5.08, 90)]
    props = {
        "Footprint": "Package_SO:SSOP-8_2.95x2.8mm_P0.65mm",
        "Datasheet": "https://www.ti.com/lit/ds/symlink/sn74lvc1g74.pdf",
        "Description": "Single positive-edge-triggered D-type flip-flop with preset and clear, 1.65 V to 5.5 V, SSOP-8 (DCT)",
        "Manufacturer": "TI",
        "Part Number": "SN74LVC1G74DCTR",
        "ki_keywords": "logic flip-flop d-type latch",
        "ki_fp_filters": "SSOP*2.95x2.8mm*P0.65mm*",
    }
    # The Value goes left of the bottom-left corner: below the body it would
    # run into ~CLR.
    return "SN74LVC1G74", W, H, g, p, props, (-0.254, -1.524, "justify right top")


def build(name, W, H, g, p, props, value_at):
    vx, vy, vj = value_at or (0.254, -1.524, "justify left top")
    out = [f'\t(symbol "{name}"\n\t\t(pin_names\n\t\t\t(offset 1.016)\n\t\t)\n'
           "\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n"
           "\t\t(in_pos_files yes)\n\t\t(duplicate_pin_numbers_are_jumpers no)\n",
           prop("Reference", "U", 0, H + 0.254, hide=False, justify="justify left bottom"),
           prop("Value", name, vx, vy, hide=False, justify=vj)]
    for i, (k, v) in enumerate(props.items()):
        out.append(prop(k, v, 0, -5.08 - GRID * i))
    out += [f'\t\t(symbol "{name}_0_1"\n', *g, "\t\t)\n", f'\t\t(symbol "{name}_1_1"\n', *p, "\t\t)\n",
            "\t\t(embedded_fonts no)\n\t)\n"]
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("library")
    ap.add_argument("--replace", action="store_true", help="remove existing symbols of the same names first")
    a = ap.parse_args()
    raw = open(a.library, "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")
    for spec in (one_shot(), flip_flop()):
        name = spec[0]
        head = f'\t(symbol "{name}"\n'
        new = build(*spec)
        if head in txt:
            if not a.replace:
                sys.exit(f"{name} is already in {a.library}; use --replace")
            i = txt.index(head)
            txt = txt[:i] + new + txt[txt.index("\n\t)\n", i) + 4:]   # keep the symbol's place in the file
        else:
            end = txt.rstrip().rindex(")")
            txt = txt[:end] + new + txt[end:]
        print(f"{name}: written")
    open(a.library, "wb").write(txt.replace("\n", nl).encode("utf-8"))
    print(f"now run: kicad-cli sym upgrade --force {a.library}")


if __name__ == "__main__":
    main()

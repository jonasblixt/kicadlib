# Generates an amplifier symbol (op amp, buffer, comparator) in the triangle
# style of docs/symbol-style.md from a spec file and adds it to a
# hand-maintained symbol library. Box symbols: gen_ic_symbol.py.
#
#   python scripting/gen_amp_symbol.py scripting/ic_symbols/<NAME>.py library/<lib>.kicad_sym
#   kicad-cli sym upgrade --force library/<lib>.kicad_sym   # let KiCad serialize it
#
# A spec is a Python file defining:
#   NAME, PROPS, PINCOUNT   as in gen_ic_symbol.py
#   UNITS  list of units, each a dict:
#     size    half the height of the triangle in mm, a multiple of 2.54. The
#             triangle points right, is centred on the origin and is as wide
#             as it is high. None: no triangle, for a unit with only the
#             supply pins of a multi-channel part.
#     mark    optional text inside, as (text, x, y), e.g. ("x1", -2.54, 0)
#     left    list of (number, name, type, y)
#     right   the same; the output is at y = 0, on the tip, with the name ""
#             (there is no room for a name in the tip)
#     top, bottom  list of (number, name, type, x). The pins end on a common
#             line and reach down (up) to the sloping edge.
#     hidden  list of (number, name, x, y): NC pins, type no_connect, not
#             shown. They end inside the body, so no wire can touch them.
import argparse
import runpy
import sys

from gen_ic_symbol import GRID, fmt, pin, prop, text

SIDE_LEN = 2.54   # left and right pins


def shorten(p, length, hide=False):
    p = p.replace("(length 5.08)", f"(length {fmt(length)})")
    return p.replace("\t\t\t\t(name ", "\t\t\t\t(hide yes)\n\t\t\t\t(name ", 1) if hide else p


def draw_unit(u):
    h = u["size"]
    body, pins, seen = [], [], []
    if h:
        pts = " ".join(f"(xy {fmt(x)} {fmt(y)})" for x, y in ((-h, h), (h, 0), (-h, -h), (-h, h)))
        body.append(f"\t\t\t(polyline\n\t\t\t\t(pts {pts})\n\t\t\t\t(stroke (width 0.254) (type solid))\n"
                    "\t\t\t\t(fill (type none))\n\t\t\t)\n")
    if u.get("mark"):
        t, x, y = u["mark"]
        body.append(text(t, x, y, 2.032))
    reach = h or 2 * GRID        # the end of the top and bottom pins

    def edge(x):                 # half the height of the body at x
        return (h - x) / 2 if h else GRID

    def add(num, name, typ, x, y, ang, length, hide=False):
        for v in (x, y):
            if abs(v / GRID - round(v / GRID)) > 1e-6 and not hide:
                sys.exit(f"pin {num} is off the {GRID} mm grid")
        seen.append(num)
        pins.append(shorten(pin(num, name, typ, x, y, ang), length, hide))

    for num, name, typ, y in u.get("left", []):
        add(num, name, typ, -h - SIDE_LEN, y, 0, SIDE_LEN)
    for num, name, typ, y in u.get("right", []):
        add(num, name, typ, h + SIDE_LEN, y, 180, SIDE_LEN + 2 * abs(y))
    for num, name, typ, x in u.get("top", []):
        add(num, name, typ, x, reach, 270, reach - edge(x))
    for num, name, typ, x in u.get("bottom", []):
        add(num, name, typ, x, -reach, 90, reach - edge(x))
    for num, name, x, y in u.get("hidden", []):
        add(num, name, "no_connect", x, y, 0, 0, hide=True)
    return body, pins, seen


def build(spec):
    name = spec["NAME"]
    drawn = [draw_unit(u) for u in spec["UNITS"]]
    seen = [n for d in drawn for n in d[2]]
    if sorted(seen, key=int) != [str(i) for i in range(1, spec["PINCOUNT"] + 1)]:
        sys.exit(f"{name}: pins are not exactly 1..{spec['PINCOUNT']}")
    h = max(u["size"] or 0 for u in spec["UNITS"])
    x = round(h / 3 / GRID) * GRID
    out = [f'\t(symbol "{name}"\n\t\t(pin_names\n\t\t\t(offset 0.762)\n\t\t)\n'
           "\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n"
           "\t\t(in_pos_files yes)\n\t\t(duplicate_pin_numbers_are_jumpers no)\n",
           prop("Reference", "U", x, h - 1.27, hide=False, justify="justify left"),
           prop("Value", name, x, h - 3.81, hide=False, justify="justify left")]
    y = -h - 2 * GRID
    for key, val in spec["PROPS"].items():
        out.append(prop(key, val, 0, y))
        y -= GRID
    for n, (body, pins, _) in enumerate(drawn, 1):
        out.append(f'\t\t(symbol "{name}_{n}_1"\n' + "".join(body) + "".join(pins) + "\t\t)\n")
    out.append("\t\t(embedded_fonts no)\n\t)\n")
    return "".join(out), len(seen)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("library")
    ap.add_argument("--replace", action="store_true", help="remove an existing symbol of the same name first")
    a = ap.parse_args()
    spec = runpy.run_path(a.spec)
    sym, npins = build(spec)
    raw = open(a.library, "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")
    head = f'\t(symbol "{spec["NAME"]}"\n'
    if head in txt:
        if not a.replace:
            sys.exit(f'{spec["NAME"]} is already in {a.library}; use --replace')
        i = txt.index(head)
        txt = txt[:i] + txt[txt.index("\n\t)\n", i) + 4:]
    end = txt.rstrip().rindex(")")
    open(a.library, "wb").write((txt[:end] + sym + txt[end:]).replace("\n", nl).encode("utf-8"))
    print(f'{spec["NAME"]}: {npins} pins; now run: kicad-cli sym upgrade --force {a.library}')


if __name__ == "__main__":
    main()

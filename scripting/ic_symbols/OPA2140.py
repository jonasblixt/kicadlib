# OPA2140, SOIC-8 (D): dual precision JFET-input op amp, 11 MHz. Amplifier
# shape, one unit per channel, supplies on unit A: generate with
# gen_amp_symbol.py.
# Pinout: TI SBOS498F, Table 5-2 (D and DGK packages).
# The outputs (1 OUT A, 7 OUT B) have no name in the symbol: there is no
# room for it in the tip. KiCad pin names take no spaces, hence IN_A.
NAME = "OPA2140"
PINCOUNT = 8
PROPS = {
    "Footprint": "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/opa2140.pdf",
    "Description": "Dual precision JFET-input op amp, 11 MHz, 120 uV offset, 1 uV/C drift, 5.1 nV/rtHz, rail-to-rail output, 4.5 V to 36 V, SOIC-8",
    "Manufacturer": "TI",
    "Part Number": "OPA2140AIDR",
    "ki_keywords": "opamp dual jfet precision low-noise",
    "ki_fp_filters": "SOIC*3.9x4.9mm*P1.27mm*",
}
UNITS = [
    {
        "size": 7.62,
        "left": [("3", "+IN_A", "input", 2.54), ("2", "-IN_A", "input", -2.54)],
        "right": [("1", "", "output", 0)],   # OUT A
        "top": [("8", "V+", "power_in", 0)],
        "bottom": [("4", "V-", "power_in", 0)],
    },
    {
        "size": 7.62,
        "left": [("5", "+IN_B", "input", 2.54), ("6", "-IN_B", "input", -2.54)],
        "right": [("7", "", "output", 0)],   # OUT B
    },
]

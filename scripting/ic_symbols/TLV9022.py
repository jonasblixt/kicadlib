# TLV9022, SOIC-8 (D): dual comparator with open-drain outputs, 100 ns.
# Amplifier shape, supplies on unit 1: generate with gen_amp_symbol.py.
# Pinout: TI SNOSDA3H, Table 4-2. The outputs (1 OUT1, 7 OUT2) have no name
# in the symbol. They are open drain: type open_collector. The TLV9032 is
# the same part with push-pull outputs.
NAME = "TLV9022"
PINCOUNT = 8
PROPS = {
    "Footprint": "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/tlv9022.pdf",
    "Description": "Dual comparator, open-drain outputs, 100 ns, 300 uV offset, rail-to-rail input, 1.65 V to 5.5 V, SOIC-8",
    "Manufacturer": "TI",
    "Part Number": "TLV9022DR",
    "ki_keywords": "comparator dual open-drain rail-to-rail",
    "ki_fp_filters": "SOIC*3.9x4.9mm*P1.27mm*",
}
UNITS = [
    {
        "size": 7.62,
        "left": [("3", "IN1+", "input", 2.54), ("2", "IN1-", "input", -2.54)],
        "right": [("1", "", "open_collector", 0)],   # OUT1
        "top": [("8", "V+", "power_in", 0)],
        "bottom": [("4", "V-", "power_in", 0)],
    },
    {
        "size": 7.62,
        "left": [("5", "IN2+", "input", 2.54), ("6", "IN2-", "input", -2.54)],
        "right": [("7", "", "open_collector", 0)],   # OUT2
    },
]

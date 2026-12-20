# OPA2810, SOIC-8 (D): dual FET-input op amp, 70 MHz gain-bandwidth.
# Amplifier shape, supplies on unit 1: generate with gen_amp_symbol.py.
# Pinout: TI SBOS789C, pin functions table, D package. The outputs (1 VO1, 7
# VO2) have no name in the symbol.
NAME = "OPA2810"
PINCOUNT = 8
PROPS = {
    "Footprint": "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/opa2810.pdf",
    "Description": "Dual FET-input op amp, 70 MHz, 192 V/us, 6 nV/rtHz, rail-to-rail input/output, 4.75 V to 27 V, SOIC-8",
    "Manufacturer": "TI",
    "Part Number": "OPA2810IDR",
    "ki_keywords": "opamp dual fet rail-to-rail wideband",
    "ki_fp_filters": "SOIC*3.9x4.9mm*P1.27mm*",
}
UNITS = [
    {
        "size": 10.16,
        "left": [("3", "VIN1+", "input", 5.08), ("2", "VIN1-", "input", -5.08)],
        "right": [("1", "", "output", 0)],   # VO1
        "top": [("8", "VS+", "power_in", -2.54)],
        "bottom": [("4", "VS-", "power_in", -2.54)],
    },
    {
        "size": 10.16,
        "left": [("5", "VIN2+", "input", 5.08), ("6", "VIN2-", "input", -5.08)],
        "right": [("7", "", "output", 0)],   # VO2
    },
]

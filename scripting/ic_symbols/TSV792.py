# TSV792, SO8: dual rail-to-rail input/output op amp, 50 MHz. Amplifier
# shape, supplies on unit 1: generate with gen_amp_symbol.py.
# Pinout: ST DS13480 Rev 7, Table 2. The outputs (1 OUT1, 7 OUT2) have no
# name in the symbol.
NAME = "TSV792"
PINCOUNT = 8
PROPS = {
    "Footprint": "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
    "Datasheet": "https://www.st.com/resource/en/datasheet/tsv792.pdf",
    "Description": "Dual rail-to-rail input/output op amp, 50 MHz, 30 V/us, 6.5 nV/rtHz, 200 uV offset, 2.2 V to 5.5 V, SO8",
    "Manufacturer": "ST",
    "Part Number": "TSV792IDT",
    "ki_keywords": "opamp dual rail-to-rail wideband",
    "ki_fp_filters": "SOIC*3.9x4.9mm*P1.27mm*",
}
UNITS = [
    {
        "size": 10.16,
        "left": [("3", "IN1+", "input", 5.08), ("2", "IN1-", "input", -5.08)],
        "right": [("1", "", "output", 0)],   # OUT1
        "top": [("8", "VCC+", "power_in", -2.54)],
        "bottom": [("4", "VCC-", "power_in", -2.54)],
    },
    {
        "size": 10.16,
        "left": [("5", "IN2+", "input", 5.08), ("6", "IN2-", "input", -5.08)],
        "right": [("7", "", "output", 0)],   # OUT2
    },
]

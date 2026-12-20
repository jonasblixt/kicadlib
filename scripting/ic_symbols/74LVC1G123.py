# 74LVC1G123, TSSOP8 (SOT505-2, 3 x 3 mm, 0.65 mm pitch): retriggerable
# monostable multivibrator with Schmitt trigger inputs.
# Pinout: Nexperia 74LVC1G123 Rev. 5, Table 3.
# Pin types: CEXT and REXT/CEXT take the external timing parts (passive).
# Footprint: the leads of SOT505-2 span 3.9 to 4.1 mm (lead length 0.5 mm),
# as TI's DCT package. The stock TSSOP-8_3x3mm is for SOT505-1 (4.9 mm span)
# and doesn't fit. Second source: TI SN74LVC1G123DCT.
NAME = "74LVC1G123"
TITLE = "Monostable"
PINCOUNT = 8
PROPS = {
    "Footprint": "Package_SO:SSOP-8_2.95x2.8mm_P0.65mm",
    "Datasheet": "https://assets.nexperia.com/documents/data-sheet/74LVC1G123.pdf",
    "Description": "Single retriggerable monostable multivibrator, Schmitt trigger inputs, 1.65 V to 5.5 V, TSSOP8 (SOT505-2)",
    "Manufacturer": "Nexperia",
    "Part Number": "74LVC1G123DP,125",
    "ki_keywords": "logic monostable one-shot timer",
    "ki_fp_filters": "SSOP*2.95x2.8mm*P0.65mm*",
}
LEFT = [
    ("Power", [("8", "VCC", "power_in"), None, ("4", "GND", "power_in")]),
    ("Trigger", [("1", "~{A}", "input"), ("2", "B", "input"), ("3", "~{CLR}", "input")]),
]
RIGHT = [
    ("Timing", [("7", "REXT/CEXT", "passive"), None, ("6", "CEXT", "passive")]),
    ("Output", [("5", "Q", "output")]),
]

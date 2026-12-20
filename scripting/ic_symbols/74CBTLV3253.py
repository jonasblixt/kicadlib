# 74CBTLV3253, TSSOP16 (SOT403-1): dual 4:1 bus switch (FET switches), used
# as an analog multiplexer.
# Pinout: Nexperia 74CBTLV3253 Rev. 7 (23 April 2024), Table 2.
# Pin types: the switch pins carry analog signals both ways (passive). An
# output enable is active LOW; Nexperia advises a pull-up to VCC so the
# switches stay off during power-up.
NAME = "74CBTLV3253"
TITLE = "Dual 4:1 FET Switch"
PINCOUNT = 16
PROPS = {
    "Footprint": "Package_SO:TSSOP-16_4.4x5mm_P0.65mm",
    "Datasheet": "https://assets.nexperia.com/documents/data-sheet/74CBTLV3253.pdf",
    "Description": "Dual 1-of-4 FET multiplexer/demultiplexer, common select, separate output enables, 2.3 V to 3.6 V, TSSOP-16",
    "Manufacturer": "Nexperia",
    "Part Number": "74CBTLV3253PW,118",
    "ki_keywords": "analog switch multiplexer bus-switch mixer",
    "ki_fp_filters": "TSSOP*4.4x5mm*P0.65mm*",
}
LEFT = [
    ("Power", [("16", "VCC", "power_in"), None, ("8", "GND", "power_in")]),
    ("Control", [
        ("14", "S0", "input"), ("2", "S1", "input"),
        None,
        ("1", "~{1OE}", "input"), ("15", "~{2OE}", "input"),
    ]),
]
RIGHT = [
    ("Switch 1", [
        ("7", "1A", "passive"),
        None,
        ("6", "1B1", "passive"), ("5", "1B2", "passive"),
        ("4", "1B3", "passive"), ("3", "1B4", "passive"),
    ]),
    ("Switch 2", [
        ("9", "2A", "passive"),
        None,
        ("10", "2B1", "passive"), ("11", "2B2", "passive"),
        ("12", "2B3", "passive"), ("13", "2B4", "passive"),
    ]),
]

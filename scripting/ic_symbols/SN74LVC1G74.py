# SN74LVC1G74, SSOP-8 (DCT, 2.95 x 2.8 mm, 0.65 mm pitch): D-type flip-flop
# with preset and clear.
# Pinout: TI SCES794G, pin functions table, DCT/DCU packages.
# Footprint: the leads of DCT0008A span 3.95 to 4.25 mm. The stock
# TSSOP-8_3x3mm and VSSOP-8_3x3mm are for a 4.9 mm span and don't fit.
NAME = "SN74LVC1G74"
TITLE = "D Flip-Flop"
PINCOUNT = 8
PROPS = {
    "Footprint": "Package_SO:SSOP-8_2.95x2.8mm_P0.65mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/sn74lvc1g74.pdf",
    "Description": "Single positive-edge-triggered D-type flip-flop with preset and clear, 1.65 V to 5.5 V, SSOP-8 (DCT)",
    "Manufacturer": "TI",
    "Part Number": "SN74LVC1G74DCTR",
    "ki_keywords": "logic flip-flop d-type latch",
    "ki_fp_filters": "SSOP*2.95x2.8mm*P0.65mm*",
}
LEFT = [
    ("Power", [("8", "VCC", "power_in"), None, ("4", "GND", "power_in")]),
    ("Clock / Data", [("1", "CLK", "input"), ("2", "D", "input")]),
]
RIGHT = [
    ("Set / Reset", [("7", "~{PRE}", "input"), None, ("6", "~{CLR}", "input")]),
    ("Outputs", [("5", "Q", "output"), ("3", "~{Q}", "output")]),
]

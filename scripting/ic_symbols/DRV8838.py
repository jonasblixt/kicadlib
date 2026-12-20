# DRV8838, WSON-8 (DSG0008A) 2 x 2 mm, 0.5 mm pitch, exposed pad: H-bridge
# with phase/enable inputs.
# Pinout: TI SLVSBA4F, Figure 5-2 and the pin functions table (DRV8838
# column). The DRV8837 differs only in pins 5 and 6 (IN2, IN1).
# The thermal pad is pin 9 (drawing DSG0008A).
NAME = "DRV8838"
TITLE = "H-Bridge Driver"
PINCOUNT = 9
PROPS = {
    "Footprint": "Package_SON:Texas_DSG0008A_WSON-8-1EP_2x2mm_P0.5mm_EP0.9x1.6mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/drv8838.pdf",
    "Description": "H-bridge driver, 1.8 A, phase/enable inputs, motor supply 0 to 11 V, logic supply 1.8 V to 7 V, sleep mode, WSON-8 2x2 mm",
    "Manufacturer": "TI",
    "Part Number": "DRV8838DSGR",
    "ki_keywords": "h-bridge motor relay driver",
    "ki_fp_filters": "*DSG0008A*",
}
LEFT = [
    ("Power", [
        ("1", "VM", "power_in"), ("8", "VCC", "power_in"),
        None,
        ("4", "GND", "power_in"), ("9", "PAD", "power_in"),
    ]),
]
RIGHT = [
    ("Control", [("5", "EN", "input"), ("6", "PH", "input"), ("7", "nSLEEP", "input")]),
    ("Output", [("2", "OUT1", "output"), ("3", "OUT2", "output")]),
]

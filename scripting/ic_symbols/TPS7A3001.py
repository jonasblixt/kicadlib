# TPS7A3001, HVSSOP-8 PowerPAD (DGN, drawing DGN0008D) 3 x 3 mm, 0.65 mm
# pitch: low-noise negative linear regulator, -35 V, 200 mA.
# Pinout: TI SBVS125D, pin functions table, DGN package. The TPS7A4901 and
# TPS7A3001 have the same pin numbers.
# Pin types: FB senses the output divider (input); NR/SS takes the noise
# reduction and soft-start capacitor (passive). NC is not connected inside
# (may be open or tied to GND); DNC must stay open: both no_connect. The
# PowerPAD is pin 9 and may be open or tied to GND (passive); tie it to the
# ground plane for cooling.
NAME = "TPS7A3001"
TITLE = "Negative LDO Regulator"
PINCOUNT = 9
PROPS = {
    "Footprint": "Package_SO:Texas_DGN0008D_VSSOP-8-1EP_3x3mm_P0.65mm_EP2x2.94mm_Mask1.57x1.89mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/tps7a30.pdf",
    "Description": "Low-noise negative linear regulator, 200 mA, -3 V to -35 V input, -1.18 V to -33 V adjustable output, 14 uVrms (20 Hz to 20 kHz), enable, HVSSOP-8",
    "Manufacturer": "TI",
    "Part Number": "TPS7A3001DGNR",
    "ki_keywords": "ldo regulator negative low-noise adjustable",
    "ki_fp_filters": "*DGN0008D*",
}
LEFT = [
    ("Input", [("8", "IN", "power_in"), ("5", "EN", "input")]),
    ("Ground", [("4", "GND", "power_in"), ("9", "PAD", "passive")]),
]
RIGHT = [
    ("Output", [("1", "OUT", "power_out"), ("2", "FB", "input"), ("6", "NR/SS", "passive")]),
    ("NC", [("3", "NC", "no_connect"), ("7", "DNC", "no_connect")]),
]

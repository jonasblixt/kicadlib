# BUF802, VQFN-16 (RGT0016C) 3.0 x 3.0 x 1.0 mm, 0.5 mm pitch, one exposed
# pad: unity-gain JFET-input buffer, 3.1 GHz. Amplifier shape: generate with
# gen_amp_symbol.py.
# Pinout: TI SBOS998E (June 2021, revised March 2026), Figure 4-1 (top view)
# and Table 4-1, checked against each other pin for pin, and against the
# stock symbol Amplifier_Buffer:BUF802.
# Two modes: buffer mode (BF) and composite loop mode (CL, with an external
# precision amplifier). In_Bias, In_Aux and Aux_Bias are used only in CL mode
# and float in BF mode. In CL mode Aux_Bias goes to VS-.
# VS- is on pins 5 and 8, internally shorted; both are shown. VSO+/VSO- must
# be at the same potential as VS+/VS- (back-to-back diodes inside).
# Pin 17 is the thermal pad (drawing 4222419/E numbers it 17). It is isolated
# from the die and all pins and may go to any potential.
# Pin types: IN, In_Aux, CLH and CLL inputs; supplies power_in. In_Bias and
# R_Bias connect to external resistors, Aux_Bias is a mode strap that may
# float, and the pad is isolated: all passive, so the ERC accepts both modes.
# NC (9, 13, 16): "Do not connect"; hidden no_connect pins.
# OUT (11) has no name in the symbol: there is no room for it in the tip.
# Footprint: stock pads, EP 1.68 x 1.68 mm as in RGT0016C. Its pads are 0.825 x
# 0.25 mm, TI's example has 0.6 x 0.24 mm: the stock pads reach 0.175 mm
# further out and 0.05 mm further in, with 0.21 mm to the exposed pad.
NAME = "BUF802"
PINCOUNT = 17
PROPS = {
    "Footprint": "Jonas:Texas_RGT0016C_VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/buf802.pdf",
    "Description": "JFET-input unity-gain buffer, 3.1 GHz, 2.3 nV/rtHz, adjustable bias current, output clamp, buffer or composite loop mode, VQFN-16 3x3 mm",
    "Manufacturer": "TI",
    "Part Number": "BUF802IRGTR",
    "ki_keywords": "buffer jfet high-impedance composite-loop",
    "ki_fp_filters": "*VQFN*1EP*3x3mm*P0.5mm*",
}
UNITS = [{
    "size": 15.24,
    "mark": ("x1", -5.08, 0),
    "left": [
        ("15", "CLH", "input", 10.16),
        ("3", "In_Bias", "passive", 5.08),
        ("2", "IN", "input", 0),
        ("4", "In_Aux", "input", -5.08),
        ("14", "CLL", "input", -10.16),
    ],
    "right": [("11", "", "output", 0)],   # OUT
    "top": [
        ("1", "VS+", "power_in", -5.08),
        ("12", "VSO+", "power_in", 0),
    ],
    "bottom": [
        ("5", "VS-", "power_in", -7.62),
        ("8", "VS-", "power_in", -5.08),
        ("10", "VSO-", "power_in", -2.54),
        ("6", "Aux_Bias", "passive", 2.54),
        ("7", "R_Bias", "passive", 5.08),
        ("17", "PAD", "passive", 7.62),
    ],
    "hidden": [("9", "NC", -2.54, 5.08), ("13", "NC", -2.54, 2.54), ("16", "NC", -2.54, -2.54)],
}]

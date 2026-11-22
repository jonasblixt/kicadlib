# TPS25751D, WQFN-38 (REF0038A) 6.0 x 4.0 x 0.8 mm, two exposed pads: USB
# Type-C and USB PD 3.1 controller (USB-IF certified, TID 10306), single
# port, sink/source/DRP, with an integrated 5 V / 3 A source switch (PP5V ->
# VBUS) and an integrated 20 V / 5 A bidirectional high-voltage switch
# (PPHV <-> VBUS_IN) with reverse-current, under- and overvoltage protection
# and slew-rate control. 26 V tolerant CC pins, PPS source/sink, liquid
# detection, BC1.2, I2C target (host / patch load) and I2C controller
# (EEPROM, TI battery chargers), 10 GPIO. Supplied from VIN_3V3 or from VBUS
# through its own LDO (dead battery).
# Pinout: TI SLVSH93A (October 2023, revised March 2024), Figure 5-1 (top
# view, TPS25751D 38-pin QFN) and Table 5-1, checked against each other pin
# for pin. Pin 39 is the GND thermal pad and pin 40 the DRAIN thermal pad
# (Figure 5-1; drawing 4226763/C numbers them 39 and 40).
# DRAIN (15, 30, 40) is the common drain of the internal high-voltage FETs:
# connect it only to its own copper (heat), never to GND.
# Pin types: VIN_3V3 supply (power_in); GND power_in. LDO_3V3 and LDO_1V5
# are regulator outputs (power_out). PP5V is the 5 V input of the source
# switch (power_in). PPHV, VBUS_IN and VBUS are the terminals of the
# bidirectional switches and VBUS also feeds the internal LDO; they source
# or sink depending on the role, so passive. DRAIN passive. ADCIN1/2
# (configuration dividers) and I2Ct_SCL inputs; I2Cc_IRQ input (from the
# controller-side device). I2Ct_IRQ is an active-low open-drain output and
# I2Cc_SCL an open-drain output: open_collector. SDA lines and GPIOs
# bidirectional; CC1/CC2 bidirectional.
# The TPS25751S (RSM0032A, external high-voltage path) has another pinout
# and needs its own symbol.
NAME = "TPS25751D"
TITLE = "TPS25751 USB PD"
PINCOUNT = 40
PROPS = {
    "Footprint": "Jonas:Texas_REF0038A_WQFN-38-2EP_4x6mm_P0.4mm",
    "Datasheet": "https://www.ti.com/lit/ds/symlink/tps25751.pdf",
    "Description": "USB Type-C and USB PD 3.1 controller, single port, sink/source/DRP, integrated 5 V 3 A source switch and 20 V 5 A bidirectional switch with OVP/UVP/RCP and slew control, 26 V tolerant CC, PPS, I2C target and controller, 10 GPIO; WQFN-38 4x6 mm, two exposed pads",
    "Manufacturer": "TI",
    "Part Number": "TPS25751DREFR",
    "ki_fp_filters": "*REF0038A*",
}
LEFT = [
    ("Power", [
        ("38", "VIN_3V3", "power_in"), ("34", "PP5V", "power_in"), ("35", "PP5V", "power_in"),
        None,
        ("1", "LDO_3V3", "power_out"), ("4", "LDO_1V5", "power_out"),
        None,
        ("11", "GND", "power_in"), ("12", "GND", "power_in"), ("14", "GND", "power_in"),
        ("31", "GND", "power_in"), ("39", "GND", "power_in"),
    ]),
    ("Config", [("2", "ADCIN1", "input"), ("3", "ADCIN2", "input")]),
    ("I2C Target", [
        ("8", "I2Ct_SDA", "bidirectional"), ("9", "I2Ct_SCL", "input"),
        ("10", "I2Ct_IRQ", "open_collector"),
    ]),
    ("I2C Controller", [
        ("16", "I2Cc_SDA", "bidirectional"), ("17", "I2Cc_SCL", "open_collector"),
        ("18", "I2Cc_IRQ", "input"),
    ]),
]
RIGHT = [
    ("Power Path", [
        ("20", "PPHV", "passive"), ("21", "PPHV", "passive"), ("22", "PPHV", "passive"),
        None,
        ("23", "VBUS_IN", "passive"), ("24", "VBUS_IN", "passive"), ("25", "VBUS_IN", "passive"),
        ("32", "VBUS", "passive"), ("33", "VBUS", "passive"),
        None,
        ("15", "DRAIN", "passive"), ("30", "DRAIN", "passive"), ("40", "DRAIN", "passive"),
    ]),
    ("Type-C", [("28", "CC1", "bidirectional"), ("29", "CC2", "bidirectional")]),
    ("GPIO", [
        ("5", "GPIO0", "bidirectional"), ("6", "GPIO1", "bidirectional"),
        ("7", "GPIO2", "bidirectional"), ("19", "GPIO3", "bidirectional"),
        ("26", "GPIO4/USB_P/LD1", "bidirectional"), ("27", "GPIO5/USB_N/LD2", "bidirectional"),
        ("37", "GPIO6", "bidirectional"), ("36", "GPIO7", "bidirectional"),
        ("13", "GPIO11", "bidirectional"),
    ]),
]

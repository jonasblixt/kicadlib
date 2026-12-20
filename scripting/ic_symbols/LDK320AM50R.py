# LDK320AM50R, SOT23-5L: linear regulator, 5 V, 200 mA.
# Pinout: ST DS11321 Rev 13, pin description table, SOT23-5L, fixed output.
# Pin 4 is not connected in the fixed-output version (no_connect).
NAME = "LDK320AM50R"
TITLE = "5 V LDO Regulator"
PINCOUNT = 5
PROPS = {
    "Footprint": "Package_TO_SOT_SMD:SOT-23-5",
    "Datasheet": "https://www.st.com/resource/en/datasheet/ldk320.pdf",
    "Description": "Linear regulator, 5 V +-0.5 %, 200 mA, input 2.5 V to 18 V, PSRR 88 dB at 120 Hz, enable, SOT23-5L",
    "Manufacturer": "ST",
    "Part Number": "LDK320AM50R",
    "ki_keywords": "ldo regulator fixed",
    "ki_fp_filters": "SOT?23*",
}
LEFT = [
    ("Input", [("1", "IN", "power_in"), ("3", "EN", "input")]),
]
RIGHT = [
    ("Output", [("5", "OUT", "power_out"), ("4", "NC", "no_connect"), ("2", "GND", "power_in")]),
]

# LDLN025M33R, SOT23-5L: linear regulator, 3.3 V, 250 mA.
# Pinout: ST DS11756 Rev 8, pin description table, SOT23-5L, fixed output.
# Pin 4 is not connected in the fixed-output version (no_connect).
NAME = "LDLN025M33R"
TITLE = "3.3 V LDO Regulator"
PINCOUNT = 5
PROPS = {
    "Footprint": "Package_TO_SOT_SMD:SOT-23-5",
    "Datasheet": "https://www.st.com/resource/en/datasheet/ldln025.pdf",
    "Description": "Linear regulator, 3.3 V, 250 mA, input 1.5 V to 5.5 V, 6.5 uVrms, PSRR 60 dB at 100 kHz, enable, SOT23-5L",
    "Manufacturer": "ST",
    "Part Number": "LDLN025M33R",
    "ki_keywords": "ldo regulator fixed",
    "ki_fp_filters": "SOT?23*",
}
LEFT = [
    ("Input", [("1", "VIN", "power_in"), ("3", "EN", "input")]),
]
RIGHT = [
    ("Output", [("5", "VOUT", "power_out"), ("4", "NC", "no_connect"), ("2", "GND", "power_in")]),
]

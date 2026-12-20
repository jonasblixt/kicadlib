# M24C02, SO8N: 2-Kbit I2C EEPROM.
# Pinout: ST DS9398 Rev 8, Figure 2 and the signal names table (SO8N,
# TSSOP8, UFDFPN8). The array is write protected when WC is HIGH and can
# be written when it is LOW or floating.
NAME = "M24C02"
TITLE = "2-Kbit I2C EEPROM"
PINCOUNT = 8
PROPS = {
    "Footprint": "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
    "Datasheet": "https://www.st.com/resource/en/datasheet/m24c02-r.pdf",
    "Description": "2-Kbit I2C EEPROM (256 x 8), 400 kHz, 16-byte page, write protection, 1.8 V to 5.5 V, SO8",
    "Manufacturer": "ST",
    "Part Number": "M24C02-RMN6TP",
    "ki_keywords": "eeprom i2c memory",
    "ki_fp_filters": "SOIC*3.9x4.9mm*P1.27mm*",
}
LEFT = [
    ("Power", [("8", "VCC", "power_in"), None, ("4", "VSS", "power_in")]),
    ("Address", [("1", "E0", "input"), ("2", "E1", "input"), ("3", "E2", "input")]),
]
RIGHT = [
    ("I2C", [("6", "SCL", "input"), None, ("5", "SDA", "bidirectional")]),
    ("Write Control", [("7", "~{WC}", "input")]),
]

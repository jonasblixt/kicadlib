# STTS22H, UDFN-6L 2 x 2 x 0.5 mm, 0.65 mm pitch, exposed pad: digital
# temperature sensor, I2C/SMBus 3.0.
# Pinout: ST DS12606 Rev 8 (30 March 2026), Figure 1 and Table 1; package
# drawing Figure 9.
# Pin types: ALERT/INT is open drain. Addr selects the bus address with a
# tie to VDD or GND or a pull-up (Table 2). The exposed pad is numbered 7
# here; ST gives it no number and says nothing about its connection, so it
# is passive.
NAME = "STTS22H"
TITLE = "Temperature Sensor"
PINCOUNT = 7
PROPS = {
    "Footprint": "Jonas:ST_UDFN-6-1EP_2x2mm_P0.65mm_EP0.65x1.45mm",
    "Datasheet": "https://www.st.com/resource/en/datasheet/stts22h.pdf",
    "Description": "Digital temperature sensor, +-0.5 C from -10 C to 60 C, 16 bit, I2C/SMBus 3.0, alert output, 1.5 V to 3.6 V, UDFN-6 2x2 mm",
    "Manufacturer": "ST",
    "Part Number": "STTS22HTR",
    "ki_keywords": "temperature sensor i2c smbus",
    "ki_fp_filters": "ST_UDFN*1EP*2x2mm*P0.65mm*",
}
LEFT = [
    ("Power", [
        ("3", "VDD", "power_in"),
        None,
        ("5", "GND", "power_in"), ("7", "EP", "passive"),
    ]),
]
RIGHT = [
    ("I2C", [
        ("1", "SCL", "input"), ("6", "SDA", "bidirectional"),
        ("4", "Addr", "input"), ("2", "ALERT/INT", "open_collector"),
    ]),
]

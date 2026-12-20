# PCAL6408A, TSSOP16 (SOT403-1): 8-bit I2C I/O expander with two supplies,
# interrupt and reset.
# Pinout: NXP PCAL6408A Rev. 3.5 (24 October 2025), Figure 2 and the pin
# description table.
# VDD(I2C-bus) supplies the bus side (SCL, SDA, INT, RESET), VDD(P) the
# ports P0 to P7 and the ADDR level (VIH in the static characteristics).
NAME = "PCAL6408A"
TITLE = "8-Bit I2C I/O Expander"
PINCOUNT = 16
PROPS = {
    "Footprint": "Package_SO:TSSOP-16_4.4x5mm_P0.65mm",
    "Datasheet": "https://www.nxp.com/docs/en/data-sheet/PCAL6408A.pdf",
    "Description": "8-bit I2C/SMBus I/O expander, level translating (1.65 V to 5.5 V on both sides), interrupt, reset, programmable pull-ups and drive strength, TSSOP-16",
    "Manufacturer": "NXP",
    "Part Number": "PCAL6408APWJ",
    "ki_keywords": "gpio expander i2c smbus",
    "ki_fp_filters": "TSSOP*4.4x5mm*P0.65mm*",
}
LEFT = [
    ("Power", [
        ("1", "VDD(I2C)", "power_in"), ("16", "VDD(P)", "power_in"),
        None,
        ("8", "VSS", "power_in"),
    ]),
    ("I2C", [
        ("14", "SCL", "input"), ("15", "SDA", "bidirectional"), ("2", "ADDR", "input"),
        None,
        ("13", "~{INT}", "open_collector"), ("3", "~{RESET}", "input"),
    ]),
]
RIGHT = [
    ("Port P", [
        ("4", "P0", "bidirectional"), ("5", "P1", "bidirectional"),
        ("6", "P2", "bidirectional"), ("7", "P3", "bidirectional"),
        ("9", "P4", "bidirectional"), ("10", "P5", "bidirectional"),
        ("11", "P6", "bidirectional"), ("12", "P7", "bidirectional"),
    ]),
]

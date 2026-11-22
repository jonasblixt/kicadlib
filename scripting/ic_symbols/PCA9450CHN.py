# PCA9450CHN: NXP PMIC for the i.MX 8M Plus (the EVK's PMIC, SPF-46368 A3
# sheet 11), HVQFN56 7 x 7 mm, 0.4 mm pitch, 4.7 mm exposed pad (SOT949-6).
# Six bucks (PCA9450C: BUCK1 + BUCK3 one 6 A dual-phase regulator, BUCK2
# 3 A with DVS and remote sense, BUCK4-6), five LDOs, 400 mA SD-card load
# switch, 2-bit I2C level translator, 32.768 kHz crystal driver.
# Pinout: NXP PCA9450 data sheet Rev. 2.3 (8 July 2024), Figure 2 (pin
# map, top view) and Table 3 (pin description); EP is pin 57 here.
# PCA9450AAHN (i.MX 8M Mini) and PCA9450BHN (i.MX 8M Nano) have the same
# pinout and package, but R_SNSP3_CFG means something else on each
# (BUCK3 remote sense on AA, tie to VSYS on B, tie to GND on C).
# Pin types: VSYS, INL1, INB13/INB26/INB45 and SWIN supplies (power_in),
# AGND, BUCK_AGND and EP grounds (power_in). LDO1-5, VINT (internal supply,
# 1 uF) and SWOUT (load switch output) regulator outputs (power_out). LXn
# switch nodes (output). BUCK4FB/5FB/6FB and R_SNSP1/2 sense the buck
# outputs on their rails, which nothing else drives: power_out, as on
# STPMIC25 (else every buck rail needs a PWR_FLAG). R_SNSP3_CFG is a logic
# input on the C (tied to GND). POR_B and IRQ_B are open drain;
# RTC_RESET_B goes high-Z with an internal pull-up to LDO1: open_collector.
# The level translator (SDAH/SCLH/SDAL/SCLL) senses direction
# automatically: bidirectional.
# Three units as on the EVK (U6A/B/C): bucks with their inputs and the
# load switch, LDOs, control / I2C / crystal / status with VSYS and the
# grounds. Pins sit in the rows of the power sheet's circuit (empty rows
# between them, col() below), so its wires run straight across; split
# 2026-11-20 at Jonas's request (was one 45.72 x 114.3 mm unit).
NAME = "PCA9450CHN"
PINCOUNT = 57
PROPS = {
    "Footprint": "Jonas:NXP_SOT949-6_HVQFN-56-1EP_7x7mm_P0.4mm_EP4.7x4.7mm",
    "Datasheet": "https://www.nxp.com/docs/en/data-sheet/PCA9450.pdf",
    "Description": "PMIC for i.MX 8M Plus: 6 A dual-phase buck (BUCK1/3) + 5 bucks with DVS and remote sense, 5 LDOs, 400 mA SD load switch, I2C level translator, 32.768 kHz oscillator, I2C; 2.7-5.5 V input; HVQFN-56 7x7 mm P0.4 mm (SOT949-6)",
    "Manufacturer": "NXP",
    "Part Number": "PCA9450CHNY",
    "ki_fp_filters": "*SOT949*HVQFN*56*7x7mm*P0.4mm*",
}
pw, po, o, i, io, oc = "power_in", "power_out", "output", "input", "bidirectional", "open_collector"


def col(groups):
    """groups: [(heading, {row: pin})], row 0 = the unit's first pin row. Fills the
    rows between pins with empty rows; a group's separator and heading take the two
    rows above its first pin."""
    out = []
    for g, (heading, pins) in enumerate(groups):
        start = min(pins)
        end = min(groups[g + 1][1]) - 2 if g + 1 < len(groups) else max(pins) + 1
        assert (g or start == 0) and max(pins) < end, heading
        out.append((heading, [pins.get(r) for r in range(start, end)]))
    return out


UNITS = [
    ("PCA9450C Bucks",
     col([("Buck Inputs", {0: ("47", "INB26", pw), 12: ("34", "INB13", pw), 13: ("35", "INB13", pw),
                           24: ("33", "INB13", pw), 33: ("17", "INB45", pw), 34: ("18", "INB45", pw),
                           42: ("16", "INB45", pw), 51: ("48", "INB26", pw), 52: ("49", "INB26", pw)}),
          ("Load Switch", {60: ("22", "SWIN", pw), 69: ("12", "SW_EN", i)})]),
     col([("BUCK2", {0: ("45", "LX2", o), 1: ("46", "LX2", o), 8: ("44", "R_SNSP2", po)}),
          ("BUCK1", {12: ("36", "LX1", o), 13: ("37", "LX1", o), 20: ("38", "R_SNSP1", po)}),
          ("BUCK3", {24: ("31", "LX3", o), 25: ("32", "LX3", o), 27: ("30", "R_SNSP3_CFG", i)}),
          ("BUCK4", {33: ("19", "LX4", o), 34: ("20", "LX4", o), 36: ("21", "BUCK4FB", po)}),
          ("BUCK5", {42: ("15", "LX5", o), 45: ("14", "BUCK5FB", po)}),
          ("BUCK6", {51: ("50", "LX6", o), 52: ("51", "LX6", o), 54: ("52", "BUCK6FB", po)}),
          ("Load Switch", {60: ("23", "SWOUT", po)})])),
    ("PCA9450C LDOs",
     col([("Supply", {0: ("56", "INL1", pw)}),
          ("Control", {36: ("29", "SD_VSEL", i)})]),
     col([("LDOs", {0: ("3", "LDO1", po), 9: ("2", "LDO2", po), 18: ("54", "LDO3", po),
                    27: ("1", "LDO4", po), 36: ("55", "LDO5", po)})])),
    ("PCA9450C Control",
     col([("Supply", {0: ("53", "VSYS", pw)}),
          ("Control", {9: ("39", "PMIC_ON_REQ", i), 10: ("40", "PMIC_STBY_REQ", i), 18: ("8", "PMIC_RST_B", i),
                       26: ("28", "WDOG_B", i)}),
          ("I2C", {30: ("41", "SCL", i), 31: ("42", "SDA", io)}),
          ("Level Shift", {35: ("27", "SCLL", io), 36: ("26", "SDAL", io), 37: ("25", "SCLH", io),
                           38: ("24", "SDAH", io)}),
          ("32 kHz Crystal", {42: ("10", "XTAL_IN", i), 47: ("11", "XTAL_OUT", o)})]),
     col([("Int. Supply", {0: ("4", "VINT", po)}),
          ("Status", {9: ("6", "RTC_RESET_B", oc), 10: ("9", "POR_B", oc), 11: ("13", "IRQ_B", oc),
                      12: ("7", "CLK_32K_OUT", o)}),
          ("Ground", {45: ("5", "AGND", pw), 46: ("43", "BUCK_AGND", pw), 47: ("57", "EP", pw)})])),
]

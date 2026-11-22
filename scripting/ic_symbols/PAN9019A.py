# Panasonic PAN9019A (ENWF9511C1KF): Wi-Fi 6 1x1 dual-band (2.4/5 GHz,
# 80 MHz, MCS11) + Bluetooth 5.4 BR/EDR/LE + IEEE 802.15.4 module on the NXP
# IW612. 15.3 x 12.0 x 2.5 mm, 68 pads + 2 thermal pads, one shared RF pad
# (RF1) for all three radios. Mainline Linux: nxpwifi (SDIO, Wi-Fi) and
# btnxpuart (UART, Bluetooth).
# Pinout: PAN9019A Product Specification Rev. 1.3 (2025-07-29), section 2.2
# "Pin Configuration" (pin assignment, top view, and the pin function table,
# pp.11-15) and 2.3 "Host Interface" (SDIO/UART/SPI tables). Supply
# requirements: PAN9019/PAN9019A Module Integration Guide Rev. 1.0, section
# 4.2: 1V8 main supply >= 0.5 A, 3V3 (PA) >= 1 A; VSD sets the SDIO level,
# VIO all other digital I/O (each 1.8 V or 3.3 V).
# Pin names: the GPIO number first, then the datasheet's alternate
# functions. The GPIO-muxed pins are bidirectional (docs/symbol-style.md
# rule 8); dedicated pins take the datasheet direction. H10 is NC ("do not
# connect or connect to GND"), F3 is NC ("do not connect"). The PAN9019
# (IW611, ENWF9501C1KF) has the same pads without 802.15.4.
NAME = "PAN9019A"
TITLE = "Wi-Fi 6 / BT / 802.15.4 Module"
PROPS = {
    "Footprint": "Jonas:Panasonic_PAN9019",
    "Datasheet": "https://pideu.panasonic.de/download/wm-pan9019a-product-specification.pdf",
    "Description": "Wi-Fi 6 1x1 dual-band 2.4/5 GHz + Bluetooth 5.4 BR/EDR/LE + IEEE 802.15.4 module, NXP IW612, SDIO 3.0 / HS UART / SPI, shared RF pad, 1.8 V + 3.3 V, 15.3x12x2.5 mm",
    "Manufacturer": "Panasonic",
    "Part Number": "ENWF9511C1KF",
    "ki_fp_filters": "Panasonic*PAN9019*",
}
pw, io, i, o = "power_in", "bidirectional", "input", "output"
GND = ["A1", "A5", "A9", "A11", "B3", "B9", "B10", "B11", "C1", "D10", "E2", "E11",
       "G2", "G5", "G9", "G10", "G11", "H1", "H4", "H7", "H9", "H11"]

LEFT = [
    ("Power", [
        ("H5", "1V8", pw), ("H6", "1V8", pw), ("C11", "3V3", pw), ("D11", "3V3", pw),
        ("H2", "VSD", pw), ("H3", "VIO", pw),
        None,
    ] + [(b, "GND", pw) for b in GND] + [("Th1", "GND", pw), ("Th2", "GND", pw)]),
    ("Reset / Power Down", [
        ("H8", "PDn", i),
        ("A8", "GPIO1/IND_RST_WL", io), ("B8", "GPIO2/IND_RST_BT", io),
        ("D3", "GPIO24/IND_RST_15.4", io), ("E10", "GPIO22/RST_IND", io),
        ("C3", "GPIO0/XOSC_EN", io),
    ]),
    ("RF", [("A10", "RF1", "passive")]),
    ("NC", [("F3", "NC", "no_connect"), ("H10", "NC", "no_connect")]),
]
RIGHT = [
    ("SDIO (Wi-Fi)", [
        ("D1", "SD_CLK", i), ("D2", "SD_CMD", io),
        ("E1", "SD_DAT0", io), ("F2", "SD_DAT1", io), ("F1", "SD_DAT2", io), ("G1", "SD_DAT3", io),
        ("C2", "GPIO21/SD_INT", io),
    ]),
    ("UART (Bluetooth)", [
        ("A2", "GPIO10/UART_RX", io), ("A3", "GPIO11/UART_TX", io),
        ("B1", "GPIO8/UART_CTS", io), ("B2", "GPIO9/UART_RTS", io),
    ]),
    ("PCM / I2S", [
        ("B4", "GPIO3/PCM_MCLK/I2S_CCLK", io), ("A6", "GPIO4/PCM_CLK/I2S_BCLK", io),
        ("B6", "GPIO7/PCM_SYNC/I2S_LRCLK", io),
        ("A4", "GPIO6/PCM_DIN/I2S_DIN", io), ("B5", "GPIO5/PCM_DOUT/I2S_DOUT", io),
    ]),
    ("SPI (802.15.4) / PTA", [
        ("E9", "GPIO12/EXT_STATE/SPI_CLK", io), ("C10", "GPIO13/EXT_REQ/SPI_FRM", io),
        ("C9", "GPIO14/EXT_GNT/SPI_RXD", io), ("D9", "GPIO15/EXT_PRI/SPI_TXD", io),
        ("E3", "GPIO20/EXT_FREQ/SPI_INT", io),
    ]),
    ("Wake", [
        ("G8", "GPIO16/WL_WAKE_IN", io), ("F9", "GPIO17/WL_WAKE_OUT", io),
        ("A7", "GPIO18/BT_15.4_WAKE_IN", io), ("B7", "GPIO19/BT_15.4_WAKE_OUT", io),
    ]),
    ("Coexistence (WCI-2)", [
        ("F10", "GPIO25/WCI-2_SIN", io), ("F11", "GPIO26/WCI-2_SOUT", io),
    ]),
    ("JTAG", [
        ("G6", "GPIO28/JTAG_TCK", io), ("G7", "GPIO29/JTAG_TMS", io),
        ("G3", "GPIO30/JTAG_TDI", io), ("G4", "GPIO31/JTAG_TDO", io),
    ]),
]

# Pads (section 3.2): rows A-H, columns 1-11; rows C-F have only columns
# 1-3 and 9-11 (the thermal pads sit in between).
BALLS = ({f"{r}{c}" for r in "ABGH" for c in range(1, 12)}
         | {f"{r}{c}" for r in "CDEF" for c in (1, 2, 3, 9, 10, 11)}
         | {"Th1", "Th2"})
assert len(BALLS) == 70

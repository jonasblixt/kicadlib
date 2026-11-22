#!/usr/bin/env python3
# Generates simple B-Rep 3D models (stacks of boxes, via step_brep_box.py)
# for Jonas.pretty footprints that have no vendor STEP. Each model is
# written to footprints/Jonas.3dshapes/<footprint>.step and is referenced
# from its footprint with an identity transform (offset 0, scale 1,
# rotate 0): the models are built in footprint coordinates, origin at the
# footprint origin, Z up from the board surface.
#
# KiCad's 3D Y axis points the other way from the PCB editor's Y axis, so a
# footprint point (x, y) is model point (x, -y). Pin-1 marks below use that.
#
# These are envelope models (body, terminals, pin-1 mark) for clearance and
# BOM visuals, not detailed vendor geometry. Dimensions and their sources:
#
#   QFN-20_5x5mm_EP2.7x2.7mm_P0.8mm (Skyworks Si3402-B-GM): Si3402-B data
#     sheet rev 1.1 (2021-08-06), section 5 / Table 9: D = E = 5.00,
#     A = 0.85 nom, b = 0.30, e = 0.80, L = 0.55, D2 = E2 = 2.70 (MO-220
#     VHHB-1). 4 terminals on the left/right sides (pins 1-4, 11-14) and 6
#     on the top/bottom (5-10, 15-20), Figures 6/7. Pin 1 is the top of the
#     left row (footprint pad 1 at x = -2.35, y = -1.2).
#   Analog_UDC20-18_QFN-18-2EP_3x4mm_P0.5mm (LT8640): LT8640/LT8640-1
#     data sheet rev G, p.27 (UDC20(18), LTC DWG 05-08-1956 rev C): 3.00 x
#     4.00, A = 0.75, b = 0.25, L = 0.40, e = 0.50; pins 5 and 12 removed;
#     two SW pads 0.22 wide (0.356 and 0.400 long, 0.770 apart). Pin 1 is
#     the top of the left row (footprint pad 1 at x = -1.40, y = -1.25).
#     analog.com refuses downloads here, so no vendor STEP.
#   Sullins_GBC08SGSN-M89: Sullins catalog pp.112-113 (-M89 SMT horizontal,
#     GS head 8.08 / tail 4.57, insulator 2.54 x 3.56, B = 20.32). The tail's
#     jog and foot are ESTIMATED from the drawing (Sullins: consult factory).
#   NX1255GB (NDK): NDK catalog sheet cu37_071108_NX1255GB_e1: body
#     11.8 x 5.5, H = 2.5 +-0.15; four wraparound terminals 2.0 wide x 1.5
#     deep on the long edges at 5.08 mm pitch.
#   Texas_YJE (TI CSD83325L, PicoStar YJE0006A): CSD83325L data sheet
#     SLPS494C, package outline 4221674/C: 1.07-1.15 x 2.12-2.20, 0.22 mm
#     max height, 6 lands 0.27-0.33 on a 0.65 mm grid (3 rows x 2), pin A1
#     top-left (footprint pad A1 at x = -0.325, y = -0.65).
#   Texas_RSM0032A_VQFN-32-1EP_4x4mm_P0.4mm_EP1.4x1.4mm (BQ40Z50-R2):
#     data sheet SLUSCS4C, drawing 4219107/A: 4.0 x 4.0, 1 mm max (0.9
#     used), b = 0.2, L = 0.4, e = 0.4, thermal pad 1.4.
#   Texas_Q3A_SON-8_3.3x3.3mm_P0.65mm (CSD17579Q3A): data sheet SLPS527A
#     7.1: 3.0 x 3.15, 0.9 max, leads 0.3 at 0.65 standing 0.15 proud,
#     thermal pad 1.74 x 2.45.
#   ST_VQFN-56-1EP_6.5x6.5mm_P0.4mm_EP4.5x4.5mm (STPMIC25): data sheet
#     DS14278 Rev 7, Figure 22 / Table 109: D = E = 6.5, A = 0.80-0.90
#     (0.9 used), b = 0.2 (0.17-0.23), L = 0.4 (0.35-0.45), e = 0.4, 14
#     terminals per side, exposed pad D2 = E2 = 4.5. Pin 1 is the top of
#     the left row (footprint pad 1 at x -3.225, y -2.6).
#   NXP_SOT949-6_HVQFN-56-1EP_7x7mm_P0.4mm_EP4.7x4.7mm (PCA9450): data
#     sheet Rev. 2.3, Figures 26/27 (98ASA01369D rev A): D = E = 7.0,
#     A = 0.8-1.0 (1.0 used), b = 0.15-0.25, L = 0.35-0.55, e = 0.4, 14
#     terminals per side, exposed pad 4.6-4.8 (4.7 used). Pin 1 is the top
#     of the left row (footprint pad 1 at x -3.4, y -2.6).
#   Texas_REF0038A_WQFN-38-2EP_4x6mm_P0.4mm (TPS25751D): TPS25751 data
#     sheet SLVSH93A, drawing 4226763/C p.80: 6.0 x 4.0, 0.8 max (used),
#     b = 0.2 (0.15-0.25), L = 0.35 (0.25-0.45); pins 1-6 / 7-19 / 26-38
#     at 0.4, pins 20-25 at 0.45 (y +-0.2, +-0.65, +-1.1); exposed pads
#     2.72 x 2.65 at x -0.965 and 1.53 x 2.65 at x +1.56. Pin 1 is the top
#     of the left row (footprint pad 1 at x -2.925, y -1.0).
#   LED_Wurth_155124M173200_3.2x1.5mm_Horizontal (WL-SFSW side-view RGB):
#     Wurth data sheet 155124M173200, p.1: base 3.2 x 0.5 x 1.0, lens
#     2.2 wide reaching 1.0 out of the base. The lens is drawn as a box.
#   Panasonic_PAN9019 (PAN9019 / PAN9019A Wi-Fi 6 + BT module): PAN9019A
#     Product Specification Rev. 1.3, 3.1: 15.3 x 12.0 x 2.5 with case;
#     substrate thickness (0.8) and can inset (0.3) ASSUMED, not dimensioned.
#
# Run with no arguments to regenerate all of them; --out writes elsewhere.
#
# Footprint names changed 2026-10-19 (footprints review F4.8, KiCad-stock /
# Vendor_Part naming): QFN-20_5x5mm_EP2.7x2.7mm_P0.8mm ->
# Skyworks_QFN-20-1EP_5x5mm_P0.8mm_EP2.7x2.7mm; NX1255GB ->
# Crystal_SMD_NDK_NX1255GB-4Pin_12.5x5.5mm; Texas_YJE ->
# Texas_YJE0006A_PicoStar-6_1.15x2.2mm.
# Older names in the comments above refer to the same files.
import argparse
import os

from step_brep_box import write_step_boxes

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BODY_BLACK = (0.15, 0.15, 0.15)
BODY_DARK = (0.25, 0.25, 0.27)
TIN = (0.80, 0.80, 0.82)
MARK = (0.90, 0.90, 0.90)


def box_c(cx, cy, z0, sx, sy, sz, rgb):
    """Centre-in-XY, bottom-at-z0 box -> step_brep_box's corner/size tuple."""
    return ((round(cx - sx / 2, 4), round(cy - sy / 2, 4), round(z0, 4)),
            (round(sx, 4), round(sy, 4), round(sz, 4)), rgb)


def qfn20_si3402():
    d, a, b, e, l, ep = 5.0, 0.85, 0.30, 0.80, 0.55, 2.70
    t = 0.2           # visible terminal height on the package side
    out = 0.02        # terminals stand 0.02 proud of the body so they show
    boxes = [box_c(0, 0, 0, d, d, a, BODY_BLACK)]
    # Not 5 per side: pins 1-4 and 11-14 are on the left/right sides,
    # pins 5-10 and 15-20 on the top/bottom (data sheet Figures 6 and 7).
    for sign in (-1, 1):
        for p in [(-1.5 + i) * e for i in range(4)]:
            # left/right rows (terminal length along X)
            boxes.append(box_c(sign * (d / 2 - l / 2 + out / 2), p, 0, l + out, b, t, TIN))
        for p in [(-2.5 + i) * e for i in range(6)]:
            # top/bottom rows (terminal length along Y)
            boxes.append(box_c(p, sign * (d / 2 - l / 2 + out / 2), 0, b, l + out, t, TIN))
    boxes.append(box_c(0, 0, 0, ep, ep, 0.02, TIN))
    # pin-1 mark on top, near footprint pad 1 (x -2.35, y -1.2) -> model (-, +)
    boxes.append(box_c(-1.7, 1.7, a, 0.5, 0.5, 0.01, MARK))
    return 'Skyworks_QFN-20-1EP_5x5mm_P0.8mm_EP2.7x2.7mm', boxes, 'QFN-20 5x5x0.85 mm, Si3402-B-GM'


def analog_udc18():
    # LT8640/LT8640-1 data sheet rev G p.27 (UDC20(18), LTC DWG 05-08-1956
    # rev C; the UDCF on p.28 has the same outline): 3.00 x 4.00 x 0.75,
    # b = 0.25, L = 0.40, e = 0.50; pins 1-6 / 11-16 on the long sides with
    # 5 and 12 removed, 7-10 / 17-20 on the short sides; SW pads 0.22 wide,
    # 22 is 0.356 long from 0.127 below centre, 21 is 0.400 long, 0.770 on.
    w, d, a, b, e, l = 3.0, 4.0, 0.75, 0.25, 0.50, 0.40
    t, out = 0.2, 0.02
    boxes = [box_c(0, 0, 0, w, d, a, BODY_BLACK)]
    for sign in (-1, 1):
        for i in range(6):
            if i == 4:    # pin 5 (left) / pin 12 (right) position
                continue
            boxes.append(box_c(sign * (w / 2 - l / 2 + out / 2), -(-1.25 + i * e), 0, l + out, b, t, TIN))
        for x in (-0.75, -0.25, 0.25, 0.75):
            boxes.append(box_c(x, sign * (d / 2 - l / 2 + out / 2), 0, b, l + out, t, TIN))
    for y, ln in ((0.127 + 0.356 / 2, 0.356), (0.127 + 0.356 / 2 + 0.770, 0.400)):
        boxes.append(box_c(0, -y, 0, 0.22, ln, 0.02, TIN))
    # pin-1 mark on top, near footprint pad 1 (x -1.40, y -1.25) -> model (-, +)
    boxes.append(box_c(-0.9, 1.4, a, 0.4, 0.4, 0.01, MARK))
    return 'Analog_UDC20-18_QFN-18-2EP_3x4mm_P0.5mm', boxes, 'UDC20(18) QFN 3x4x0.75 mm, LT8640'


def sullins_gbc08_m89():
    # Sullins GBC08SGSN-M89 (catalog pp.112-113): 1x08 2.54 mm header lying
    # flat (-M89), GS head 8.08 / tail 4.57, insulator 20.32 x 2.54 x 3.56
    # on the board, 0.64 posts at mid-height (1.78). The tail's jog and foot
    # are ESTIMATED from the drawing (not dimensioned): straight 0.85, jog
    # down to the board, foot 1.74 long ending 4.57 from the insulator.
    # Footprint origin = pad 1, head towards footprint -y.
    p, ins0, ins1, head, foot0, foot1, b = 2.54, -6.34, -3.80, -14.42, -0.97, 0.77, 0.64
    zc = 1.78
    boxes = [box_c(3.5 * p, -(ins0 + ins1) / 2, 0, 8 * p, ins1 - ins0, 3.56, BODY_BLACK)]
    for i in range(8):
        x = i * p
        boxes.append(box_c(x, -(head + ins1 + 0.85) / 2, zc - b / 2, b, ins1 + 0.85 - head, b, TIN))
        # the jog as a box clear of the board; only the foot touches it
        boxes.append(box_c(x, -(ins1 + 0.85 + foot0) / 2, b, b, foot0 - ins1 - 0.85, zc - b / 2, TIN))
        boxes.append(box_c(x, -(foot0 + foot1) / 2, 0, b, foot1 - foot0, b, TIN))
    # pin-1 mark on top of the insulator above post 1
    boxes.append(box_c(0, -(ins0 + ins1) / 2, 3.56, 0.8, 0.8, 0.01, MARK))
    return 'Sullins_GBC08SGSN-M89', boxes, 'Sullins GBC08SGSN-M89 1x08 horizontal SMT header envelope'


def nx1255gb():
    lx, wy, h = 11.8, 5.5, 2.5
    tw, td, th, out = 2.0, 1.5, 0.5, 0.03
    boxes = [box_c(0, 0, 0, lx, wy, h, BODY_DARK)]
    for x in (-2.54, 2.54):
        for sign in (-1, 1):
            # wraparound terminal: 1.5 under the body + 0.5 up the long side
            boxes.append(box_c(x, sign * (wy / 2 - td / 2 + out / 2), 0, tw, td + out, th, TIN))
    return 'Crystal_SMD_NDK_NX1255GB-4Pin_12.5x5.5mm', boxes, 'NDK NX1255GB 11.8x5.5x2.5 mm'


def texas_yje():
    lx, wy, h, land, lh = 1.11, 2.16, 0.20, 0.30, 0.02
    boxes = [box_c(0, 0, lh, lx, wy, h, BODY_BLACK)]
    for x in (-0.325, 0.325):
        for y in (-0.65, 0.0, 0.65):
            boxes.append(box_c(x, y, 0, land, land, lh, TIN))
    # pin-A1 mark on top, footprint A1 (x -0.325, y -0.65) -> model (-, +)
    boxes.append(box_c(-0.33, 0.78, lh + h, 0.25, 0.25, 0.005, MARK))
    return 'Texas_YJE0006A_PicoStar-6_1.15x2.2mm', boxes, 'TI PicoStar YJE0006A 1.11x2.16x0.22 mm, CSD83325L'


def texas_rsm0032a():
    # BQ40Z50-R2 data sheet SLUSCS4C, RSM0032A drawing 4219107/A p.52:
    # 4.0 x 4.0, 1 mm max (0.9 used), b = 0.2 (0.15-0.25), L = 0.4
    # (0.3-0.5), e = 0.4, 8 terminals per side, thermal pad 1.4 square.
    # Pin 1 is the top of the left row (footprint pad 1 at x -1.9, y -1.4).
    d, a, b, e, l, ep = 4.0, 0.9, 0.2, 0.4, 0.4, 1.4
    t, out = 0.2, 0.02
    boxes = [box_c(0, 0, 0, d, d, a, BODY_BLACK)]
    for sign in (-1, 1):
        for p in [(-3.5 + i) * e for i in range(8)]:
            boxes.append(box_c(sign * (d / 2 - l / 2 + out / 2), p, 0, l + out, b, t, TIN))
            boxes.append(box_c(p, sign * (d / 2 - l / 2 + out / 2), 0, b, l + out, t, TIN))
    boxes.append(box_c(0, 0, 0, ep, ep, 0.02, TIN))
    boxes.append(box_c(-1.4, 1.4, a, 0.5, 0.5, 0.01, MARK))
    return ('Texas_RSM0032A_VQFN-32-1EP_4x4mm_P0.4mm_EP1.4x1.4mm', boxes,
            'TI RSM0032A VQFN-32 4x4x0.9 mm, BQ40Z50-R2')


def texas_ref0038a():
    # TPS25751 data sheet SLVSH93A, REF0038A drawing 4226763/C (see header).
    dx, dy, a, b, l = 6.0, 4.0, 0.8, 0.2, 0.35
    t, out = 0.2, 0.02
    boxes = [box_c(0, 0, 0, dx, dy, a, BODY_BLACK)]
    for sign in (-1, 1):
        for i in range(13):                                  # long sides
            boxes.append(box_c(-2.4 + 0.4 * i, sign * (dy / 2 - l / 2 + out / 2), 0, b, l + out, t, TIN))
    for i in range(6):                                       # left, 0.4 pitch
        boxes.append(box_c(-(dx / 2 - l / 2 + out / 2), -1.0 + 0.4 * i, 0, l + out, b, t, TIN))
    for y in (-1.1, -0.65, -0.2, 0.2, 0.65, 1.1):            # right, 0.45 pitch
        boxes.append(box_c(dx / 2 - l / 2 + out / 2, y, 0, l + out, b, t, TIN))
    boxes.append(box_c(-0.965, 0, 0, 2.72, 2.65, 0.02, TIN))
    boxes.append(box_c(1.56, 0, 0, 1.53, 2.65, 0.02, TIN))
    boxes.append(box_c(-2.5, 1.5, a, 0.5, 0.5, 0.01, MARK))   # pin 1 (footprint -x, -y)
    return ('Texas_REF0038A_WQFN-38-2EP_4x6mm_P0.4mm', boxes,
            'TI REF0038A WQFN-38 6x4x0.8 mm, two exposed pads, TPS25751D')


def st_vqfn56():
    # STPMIC25 data sheet DS14278 Rev 7, Table 109 (see header).
    d, a, b, e, l, ep = 6.5, 0.9, 0.2, 0.4, 0.4, 4.5
    t, out = 0.2, 0.02
    boxes = [box_c(0, 0, 0, d, d, a, BODY_BLACK)]
    for sign in (-1, 1):
        for p in [(-6.5 + i) * e for i in range(14)]:
            boxes.append(box_c(sign * (d / 2 - l / 2 + out / 2), p, 0, l + out, b, t, TIN))
            boxes.append(box_c(p, sign * (d / 2 - l / 2 + out / 2), 0, b, l + out, t, TIN))
    boxes.append(box_c(0, 0, 0, ep, ep, 0.02, TIN))
    boxes.append(box_c(-2.6, 2.6, a, 0.6, 0.6, 0.01, MARK))
    return ('ST_VQFN-56-1EP_6.5x6.5mm_P0.4mm_EP4.5x4.5mm', boxes,
            'ST VQFN 56L 6.5x6.5x0.9 mm, STPMIC25')


def nxp_sot949_6():
    # PCA9450 data sheet Rev. 2.3, Figures 26/27 (see header).
    d, a, b, e, l, ep = 7.0, 1.0, 0.2, 0.4, 0.45, 4.7
    t, out = 0.2, 0.02
    boxes = [box_c(0, 0, 0, d, d, a, BODY_BLACK)]
    for sign in (-1, 1):
        for p in [(-6.5 + i) * e for i in range(14)]:
            boxes.append(box_c(sign * (d / 2 - l / 2 + out / 2), p, 0, l + out, b, t, TIN))
            boxes.append(box_c(p, sign * (d / 2 - l / 2 + out / 2), 0, b, l + out, t, TIN))
    boxes.append(box_c(0, 0, 0, ep, ep, 0.02, TIN))
    boxes.append(box_c(-2.8, 2.8, a, 0.6, 0.6, 0.01, MARK))
    return ('NXP_SOT949-6_HVQFN-56-1EP_7x7mm_P0.4mm_EP4.7x4.7mm', boxes,
            'NXP HVQFN56 SOT949-6 7x7x1.0 mm, PCA9450')


def texas_q3a():
    # CSD17579Q3A data sheet SLPS527A, 7.1 Q3A package dimensions: body
    # 3.0 x 3.15 (2.9-3.1 x 3.05-3.25), 0.9 max; leads 0.3 wide (0.25-0.35)
    # at 0.65 pitch, 3.3 nominal across the leads (3.1-3.5 TYP), so they
    # stand 0.15 proud of the body; thermal pad 1.74 wide from 0.565 left
    # of centre, 2.45 tall. Pins 1-4 on the left, pin 1 at the top
    # (footprint pad 1 at x -1.55, y -0.975).
    bx, by, a, b, e = 3.0, 3.15, 0.9, 0.3, 0.65
    lead_out, lead_in, t = 1.65, 1.25, 0.2
    boxes = [box_c(0, 0, 0, bx, by, a, BODY_BLACK)]
    for sign in (-1, 1):
        for p in [(-1.5 + i) * e for i in range(4)]:
            boxes.append(box_c(sign * (lead_out + lead_in) / 2, p, 0, lead_out - lead_in, b, t, TIN))
    boxes.append(box_c(-0.565 + 1.74 / 2, 0, 0, 1.74, 2.45, 0.02, TIN))
    boxes.append(box_c(-1.0, 1.1, a, 0.5, 0.5, 0.01, MARK))
    return 'Texas_Q3A_SON-8_3.3x3.3mm_P0.65mm', boxes, 'TI Q3A SON-8 3.0x3.15x0.9 mm NexFET, CSD17579Q3A'


def apem_pt65503():
    # APEM PT65 series catalog (pages G17-G20): straight-terminal body
    # 10.00 x 10.00 x 6.50, terminals 0.55 x 0.27 on a 7.62 x 2.54 grid,
    # footprint origin = pin 1, body centred on the pin grid (3.81, 2.54).
    # The segment wheel (SRPT659544: 9.50 dia, 2.80 wide, 4.40 above the
    # body) is drawn as a box; its orientation is ASSUMED (not dimensioned
    # against the pins in the catalog).
    cx, cy = 3.81, -2.54          # model Y = -footprint Y
    boxes = [box_c(cx, cy, 0, 10.0, 10.0, 6.5, BODY_DARK),
             box_c(cx, cy, 6.5, 2.8, 9.5, 4.4, (0.85, 0.75, 0.15))]
    for x in (0.0, 7.62):
        for y in (0.0, 2.54, 5.08):
            boxes.append(box_c(x, -y, -3.5, 0.55, 0.27, 3.5, TIN))
    boxes.append(box_c(-0.4, 1.7, 6.5, 0.8, 0.8, 0.01, MARK))
    return 'APEM_PT65503', boxes, 'APEM PT65503 coded rotary switch, segment wheel, 10x10x6.5 mm body'


def led_wurth_155124m173200():
    # Footprint frame: origin at the middle of the base, +Y = emission.
    boxes = [box_c(0, 0, 0, 3.2, 0.5, 1.0, (0.92, 0.92, 0.88)),
             box_c(0, -0.75, 0, 2.2, 1.0, 1.0, (0.95, 0.95, 0.98)),
             box_c(-1.45, 0, 1.0, 0.2, 0.3, 0.01, (0.1, 0.5, 0.1))]   # anode (pad 1) end
    return ('LED_Wurth_155124M173200_3.2x1.5mm_Horizontal', boxes,
            'Wurth WL-SFSW 155124M173200 side-view RGB LED 3.2x1.5x1.0 mm')


def panasonic_pan9019():
    # PAN9019A Product Specification Rev. 1.3, 3.1: 15.30 x 12.00 (+-0.35),
    # 2.50 (+-0.20) high with the shield case. The drawing shows a substrate
    # with a smaller can on it but gives no other dimensions: substrate
    # 0.8 thick and a can inset 0.3 per side are ASSUMED. Pin A1 is the
    # bottom-left pad (footprint x -7.0, y +4.9 -> model y -4.9). No vendor
    # STEP is published (pideu.panasonic.de lists PDFs only, 2026-11-21).
    w, d, h, sub, inset = 15.3, 12.0, 2.5, 0.8, 0.3
    boxes = [box_c(0, 0, 0, w, d, sub, (0.10, 0.35, 0.15)),
             box_c(0, 0, sub, w - 2 * inset, d - 2 * inset, h - sub, (0.78, 0.78, 0.80)),
             box_c(-6.3, -4.2, h, 0.6, 0.6, 0.01, BODY_DARK)]
    return ('Panasonic_PAN9019', boxes,
            'Panasonic PAN9019/PAN9019A Wi-Fi 6 + Bluetooth module 15.3x12x2.5 mm (envelope)')


# Plain bodies for migrated IC footprints (F7.4) that had no model anywhere
# (repo, git history, old projects). Body = the footprint's F.Fab body (in
# footprint coordinates), pin-1 mark at the chamfered F.Fab corner (flipped
# to model Y). Heights: data sheet where noted, otherwise ASSUMED from the
# package type - check them on the F8 review list.
#   name: (x1, y1, x2, y2, height, pin1_corner_xy, height source)
PLAIN_BODIES = {
    'onsemi_WLCSP-16_1.6x1.6mm_Layout4x4_P0.4mm': (-0.8, -0.8, 0.8, 0.8, 0.6, (-0.8, -0.8), 'assumed (typical WLCSP)'),
    'Texas_RNL0022B_VQFN-HR-22_4x5mm_P0.5mm': (-2.0, -2.5, 2.0, 2.5, 0.9, (-2.0, -2.5), 'TI 4226904/A, 0.9 max'),
    'Texas_SIL0008G_MicroSiP-8_3x2.6mm': (-1.5, -1.3, 1.5, 1.3, 1.0, (-1.5, -1.3), 'assumed (MicroSiP with inductor)'),
    'Microchip_MLF-10_2x2mm_P0.4mm': (-1.0, -1.0, 1.0, 1.0, 0.55, (1.0, -1.0), 'MIC23254 data sheet, 0.55 +-0.05'),
    'Microchip_FTQFN-24_3x4mm': (-2.0, -1.5, 2.0, 1.5, 0.75, (-2.0, 1.5), 'assumed (typical FTQFN)'),
    'Torex_XCL226': (-1.5, -1.4, 1.5, 1.5, 1.0, (-1.5, -1.4), 'assumed (micro DC/DC module)'),
    'Microchip_LFBGA-217_15x15mm_Layout17x17_P0.8mm': (-7.5, -7.5, 7.5, 7.5, 1.4, (-7.5, -7.5), 'assumed (typical LFBGA)'),
    'NXP_FCBGA-486_14x14mm_Layout27x27_P0.5mm': (-7.0, -7.0, 7.0, 7.0, 1.2, (-7.0, -7.0), 'assumed (typical FCBGA)'),
    'Texas_RJQ0026A_VQFN-HR-26_4x3.5mm': (-2.0, -1.75, 2.0, 1.75, 1.0, (-2.0, -1.75), 'TI 4223791/C, 1.0 max'),
    'Texas_YZF0015_DSBGA-15_1.96x2.78mm_Layout3x5_P0.5mm': (-1.02, -1.31, 0.94, 1.47, 0.625, (-1.02, -1.31), 'TI 4219381/A, 0.625 max'),
    'Johanson_2450AT18B100': (-1.6, -0.8, 1.6, 0.8, 1.3, (-1.6, -0.8), 'Johanson 2450AT18B100 spec, T 1.30'),
    'Avago_ALM-GA001': (-0.9, -0.7, 0.9, 0.7, 0.75, (-0.9, -0.7), 'assumed'),
    'TDK_ANT016008LCD1575MA1': (-0.8, -0.4, 0.8, 0.4, 0.5, (0.8, 0.4), 'assumed (1608 chip)'),
    'TDK_DPX162500DT': (-0.8, -0.4, 0.8, 0.4, 0.6, (-0.8, -0.4), 'assumed (1608 chip)'),
    'TDK_HHM22106C1': (-1.1, -1.0, 1.1, 1.0, 0.6, (-1.1, 1.0), 'assumed'),
    'Skyworks_SKY13587-378LF': (-0.8, -0.6, 0.8, 0.6, 0.45, (-0.8, -0.6), 'assumed (MLPD)'),
    'Johanson_1575AT43A0040': (-3.5, -1.0, 3.5, 1.0, 0.8, (-3.5, -1.0), 'Johanson 1575AT43A0040001E rev 4.0, T 0.80'),
    'onsemi_UQFN-12_1.7x2mm_P0.4mm': (-0.85, -1.0, 0.85, 1.0, 0.55, (-0.85, -1.0), 'onsemi case 523AE, A 0.55 max'),
    'NXP_FCBGA-548_15x15mm_Layout29x29_P0.5mm': (-7.5, -7.5, 7.5, 7.5, 1.48, (-7.5, -7.5), 'IMX8MPIEC Rev. 2.2 Fig. 52 (98ASA01539D), 1.181-1.481, max used'),
    # TDK ANT162442DT-2001A2 (data sheet Ver. 9.0 p.2: 1.6 x 0.8, 0.40 max);
    # the mark is at terminal 1 (2.4 GHz radiator, -x end)
    'TDK_ANT162442DT-2001A2': (-0.8, -0.4, 0.8, 0.4, 0.4, (-0.8, -0.4), 'TDK data sheet Ver. 9.0, T 0.40 max'),
    'TDK_ANT162442DT-2001A2_Antenna_8x5mm': (-0.8, -0.4, 0.8, 0.4, 0.4, (-0.8, -0.4), 'TDK data sheet Ver. 9.0, T 0.40 max'),
}


def plain_body(name):
    x1, y1, x2, y2, h, (px, py), _src = PLAIN_BODIES[name]
    w, d = x2 - x1, y2 - y1
    boxes = [box_c((x1 + x2) / 2, -(y1 + y2) / 2, 0, w, d, h, BODY_BLACK)]
    m = min(0.4, 0.2 * min(w, d))
    inset = m / 2 + 0.1 * min(w, d)
    sx = 1 if px > (x1 + x2) / 2 else -1
    sy = 1 if -py > -(y1 + y2) / 2 else -1
    boxes.append(box_c(px - sx * inset, -py - sy * inset, h, m, m, 0.01, MARK))
    return name, boxes, '%s plain body %.2fx%.2fx%.2f mm' % (name, w, d, h)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', default=os.path.join(REPO, 'footprints', 'Jonas.3dshapes'))
    out = ap.parse_args().out
    os.makedirs(out, exist_ok=True)
    for name in PLAIN_BODIES:
        name, boxes, descr = plain_body(name)
        path = os.path.join(out, name + '.step')
        write_step_boxes(path, name, boxes, descr)
        print('wrote %s (%d boxes)' % (path, len(boxes)))
    for fn in (qfn20_si3402, analog_udc18, sullins_gbc08_m89, nx1255gb, texas_yje, apem_pt65503,
               texas_rsm0032a, texas_q3a, texas_ref0038a, st_vqfn56, nxp_sot949_6,
               led_wurth_155124m173200, panasonic_pan9019):
        name, boxes, descr = fn()
        path = os.path.join(out, name + '.step')
        write_step_boxes(path, name, boxes, descr)
        print('wrote %s (%d boxes)' % (path, len(boxes)))


if __name__ == '__main__':
    main()

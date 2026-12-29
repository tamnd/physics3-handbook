"""S15, Chapter 13 (Fluids in motion), the opening and sections 01 and 02: the numbers of the text, checked, and
the shapes that the figures share. Run this file to print the numbers.

The cases:

- fig:flu-opening: (a) a garden hose with an open end and with a thumb over part of the end, (b) a stream from a
  tap that narrows as it falls (no numbers);
- the sheet of paper: office paper of 80 g/m^2 lying flat presses with 0.78 Pa, about 0.8 Pa;
- fig:flu-snow: a person of 60 kg (589 N) in boots, with soles of 0.040 m^2 in all (14.7 kPa), and on snow
  shoes of 0.40 m^2 for the pair (1.5 kPa, a tenth);
- the air: p0 = 101 kPa at sea level (College Physics 2e, Section 11.4); the air over each m^2 weighs 101 kN,
  the weight of about 1.0e4 kg;
- fig:flu-column: a column of water of area A and depth h: p A = p0 A + rho A h g (no numbers);
- ex:flu-depth (fig:flu-diver): a diver 10.0 m under fresh water: rho g h = 98.1 kPa, p = 199.1 kPa, about 199 kPa,
  about twice p0; at 20 m, 297 kPa, about three times p0; the dam (no numbers);
- fig:flu-block: a block under water, its top at depth h_1 and its bottom at depth h_2 (no numbers);
- fig:flu-ship: a block of steel sinks, the same steel as a hull floats; steel 7.8e3 kg/m^3 (College Physics 2e,
  Table 11.1), about eight times as dense as water;
- ex:flu-buoyancy (fig:flu-scale, the still of the moving figure flu-buoyancy): a stone of 1.5 kg and 0.50 L on a
  spring scale: 14.7 N in air, F_B = 4.905 N, about 4.9 N, 9.8 N fully under fresh water; its density from the
  two readings, rho_body = rho F_g / F_B = 3000 kg/m^3 = m/V. The start numbers of the moving version are
  ST_M, ST_V and ST_DEPTH (the fraction of the stone under water, 1 in the still);
- the answers of chk:flu-ready, chk:flu-pressure and chk:flu-buoyancy.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib.tikz import tint   # a TikZ tint of a palette colour, accent!25
except ImportError:  # the numbers below need neither
    np = style = tint = None

PI = math.pi
G = 9.81                      # m/s^2, \const{g}
RHO_W = 1000.0                # kg/m^3, fresh water (College Physics 2e, Table 11.1: 1.000e3 at 4 C)
P0 = 101e3                    # Pa, the air at sea level, about 101 kPa (College Physics 2e, Section 11.4)
RHO_STEEL = 7.8e3             # kg/m^3, iron or steel (College Physics 2e, Table 11.1)


def depth_p(h, rho=RHO_W, p0=P0):
    """eq:flu-depth: the pressure at the depth h below the surface of a liquid at rest."""
    return p0 + rho * G * h


def buoyant(v, rho=RHO_W):
    """eq:flu-buoyancy: the buoyant force on a volume v under the surface."""
    return rho * v * G


# ------------------------------------------------------------------------------------------- 01: paper and snow
PAPER = 0.080 * G             # Pa, 80 g on each m^2
assert f"{PAPER:.2f}" == "0.78" and f"{PAPER:.1f}" == "0.8"

SN_M = 60.0                   # kg, the person
SN_F = SN_M * G               # N, the weight
SN_BOOTS = 0.040              # m^2, the two soles
SN_SHOES = 0.40               # m^2, the two snow shoes
SN_P_BOOTS, SN_P_SHOES = SN_F / SN_BOOTS, SN_F / SN_SHOES
assert f"{SN_F:.0f}" == "589"
assert f"{SN_P_BOOTS / 1e3:.1f}" == "14.7" and f"{589 / SN_BOOTS / 1e3:.1f}" == "14.7"
assert f"{SN_P_SHOES / 1e3:.1f}" == "1.5" and f"{589 / SN_SHOES / 1e3:.1f}" == "1.5"
assert abs(SN_P_BOOTS / SN_P_SHOES - 10) < 1e-12

# ------------------------------------------------------------------------------------------- 01: the air
AIR_M = P0 / G                # kg over each m^2
assert f"{P0 / 1e3:.0f}" == "101" and f"{AIR_M:.1e}" == "1.0e+04"

# ------------------------------------------------------------------------------------------- 01: ex:flu-depth
DV_H = 10.0                   # m
DV_RGH = RHO_W * G * DV_H
DV_P = depth_p(DV_H)
assert f"{DV_RGH:.0f}" == "98100" and f"{DV_RGH / 1e3:.1f}" == "98.1"
assert f"{DV_P / 1e3:.1f}" == "199.1" and f"{DV_P / 1e3:.0f}" == "199"
assert f"{101 + 98.1:.1f}" == "199.1"
assert f"{DV_P / P0:.2f}" == "1.97"                              # about twice
assert 1000 * 10 * 10 == 100000                                   # the estimate, g about 10
DV_DEPTHS = (0.0, 10.0, 20.0)  # m, the three divers of fig:flu-diver
DV_PS = [depth_p(h) for h in DV_DEPTHS]
DV_LABELS = [f"{p / 1e3:.0f}" for p in DV_PS]
assert DV_LABELS == ["101", "199", "297"] and f"{DV_PS[2] / P0:.2f}" == "2.94"   # about three times

# ------------------------------------------------------------------------------------------- 02: the ship
assert f"{RHO_STEEL / RHO_W:.1f}" == "7.8"                       # about eight times as dense

# ------------------------------------------------------------------------------------------- 02: ex:flu-buoyancy
ST_M = 1.5                    # kg, the stone
ST_V = 0.50e-3                # m^3, 0.50 L
ST_DEPTH = 1.0                # the fraction of the stone under water in the still
ST_FG = ST_M * G
ST_FB = buoyant(ST_V * ST_DEPTH)
ST_READ = ST_FG - ST_FB
assert f"{ST_FG:.1f}" == "14.7" and f"{ST_FB:.3f}" == "4.905" and f"{ST_FB:.1f}" == "4.9"
assert f"{ST_READ:.1f}" == "9.8" and f"{14.7 - 4.9:.1f}" == "9.8"
assert 0.5 * 10 == 5 and 1.5 * 10 == 15                          # the estimate: 5 N, 15 N, 10 N
ST_RHO = RHO_W * ST_FG / ST_FB
assert f"{ST_RHO:.0f}" == "3000" and f"{ST_M / ST_V:.0f}" == "3000" and f"{1000 * 14.7 / 4.9:.0f}" == "3000"
assert f"{RHO_W * ST_V:.2f}" == "0.50"                           # the check: a stone as dense as water

# ------------------------------------------------------------------------------------------- the checks
CHK_READY = {
    1: f"{2.0 * G:.1f}",                                          # the weight of 2.0 kg, N
    2: (f"{0.30 * 0.20:.3f}", f"{PI * 0.10 ** 2:.4f}"),           # m^2
    3: (f"{0.5 * 0.50 * 4.0 ** 2:.1f}", f"{0.50 * G * 2.0:.2f}"),  # J
    4: f"{math.sqrt(2 * G * 5.0):.2f}",                           # m/s
    5: f"{2.0 * math.sqrt(2 * 0.80 / G):.2f}",                    # m
    6: (f"{math.sqrt(0.49):.2f}", f"{math.sqrt(19.6):.2f}"),
}
assert CHK_READY == {1: "19.6", 2: ("0.060", "0.0314"), 3: ("4.0", "9.81"), 4: "9.90", 5: "0.81",
                     6: ("0.70", "4.43")}

CHK_PRESSURE = {
    1: (f"{20 / 1.0e-4:.1e}", f"{20 / 1.0e-7:.1e}"),               # Pa, the head and the point of the pin
    2: (f"{RHO_W * G * 2.0 / 1e3:.1f}", f"{depth_p(2.0) / 1e3:.0f}"),  # kPa
    3: f"{(3 * P0 - P0) / (RHO_W * G):.1f}",                       # m
}
assert CHK_PRESSURE == {1: ("2.0e+05", "2.0e+08"), 2: ("19.6", "121"), 3: "20.6"}

CHK_BUOYANCY = {
    1: f"{buoyant(2.0e-3):.1f}",                                   # N, a bottle of 2.0 L held under
    2: f"{600 / RHO_W:.2f}",                                       # the part of the wood under water
    3: (f"{2.70 - 1.70:.2f}", f"{RHO_W * 2.70 / (2.70 - 1.70):.0f}"),  # N, kg/m^3
}
assert CHK_BUOYANCY == {1: "19.6", 2: "0.60", 3: ("1.00", "2700")}


# ------------------------------------------------------------------------------------------- shapes
def water(c, x0, x1, y0, y1, surface=True):
    """Water from x0 to x1 and from the bottom y0 up to the surface y1: a light blue region and the surface line."""
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="series1")
    if surface:
        c.path([(x0, y1), (x1, y1)], color="series1", width=style.CTRL)


def tank(c, x0, x1, y0, y1):
    """The walls and the floor of an open tank from x0 to x1 and from y0 up to y1."""
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="ink", width=style.VECTOR)


def stone(c, center, w, h, label=None):
    """A stone drawn as a block with rounded corners and a grey fill, its label in the middle."""
    x, y = center
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.18 * min(w, h), color="ink",
                   width=style.VECTOR, fill=tint("muted", 0.55))
    if label:
        c.label(center, label, pos="center")


def spring_scale(c, top, length=0.62, w=0.2, reading=None):
    """A spring scale that hangs from the point top: a white case with a spring inside and a hook below. The
    reading goes on the right of the case. Gives back the point of the hook."""
    from phb.figlib import physics as ph
    x, y = top
    c.rounded_rect(x - w / 2, y - length, x + w / 2, y, 0.04, color="ink", width=style.VECTOR, fill="white")
    ph.spring(c, (x, y - 0.04), (x, y - length + 0.14), coils=5, width=0.1, lead=0.04)
    c.segment((x - 0.06, y - length + 0.14), (x + 0.06, y - length + 0.14), color="ink", width=style.VECTOR)
    c.segment((x, y - length + 0.14), (x, y - length - 0.06), color="ink", width=style.VECTOR)
    if reading:
        c.label((x + w / 2, y - length / 2), reading, pos="right", gap=3.0)
    return (x, y - length - 0.06)


if __name__ == "__main__":
    print(f"paper: {PAPER:.3f} Pa")
    print(f"snow: F = {SN_F:.2f} N, boots {SN_P_BOOTS:.1f} Pa, snow shoes {SN_P_SHOES:.1f} Pa")
    print(f"air: {P0:.0f} Pa, {AIR_M:.0f} kg over each m^2")
    print(f"ex:flu-depth: rho g h = {DV_RGH:.1f} Pa, p = {DV_P:.1f} Pa, p/p0 = {DV_P / P0:.3f}")
    print(f"divers: {[round(p) for p in DV_PS]} Pa")
    print(f"ex:flu-buoyancy: F_g = {ST_FG:.3f} N, F_B = {ST_FB:.3f} N, reading {ST_READ:.3f} N, rho = {ST_RHO:.1f}")
    print(f"steel/water = {RHO_STEEL / RHO_W:.2f}")
    print("chk:flu-ready", CHK_READY)
    print("chk:flu-pressure", CHK_PRESSURE)
    print("chk:flu-buoyancy", CHK_BUOYANCY)

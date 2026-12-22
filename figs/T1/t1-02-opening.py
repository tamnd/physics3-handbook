"""T1, Chapter 2, fig:gas-opening. One car tyre in a warm garage and on a frosty morning, not to scale.

Two panels with the same tyre, a dial gauge on its valve and a thermometer reading. (a) In the garage at 30 °C the
gauge reads 220 kPa. (b) After a night outside at -5 °C it reads 183 kPa. The air around the tyre is at 101.3 kPa,
and the gauge reads the pressure above it. Asserted: at a fixed volume the absolute pressure follows the kelvin
temperature, (220 + 101.3) 268.15 / 303.15 - 101.3 = 182.9 kPa on the gauge. The needle of the gauge turns through
270 degrees for 0 to 300 kPa.
"""

import math

from phb.figlib import FULL, figure, style, tint

AIR = 101.3
G1, T1, T2 = 220.0, 303.15, 268.15
G2 = (G1 + AIR) * T2 / T1 - AIR
assert round(G2, 1) == 182.9

ALT = ("Two drawings of the same car tyre, standing on the ground, each with a round dial gauge on its valve. "
       "(a) In a warm garage at 30 degrees Celsius the gauge reads 220 kilopascals. (b) On a frosty morning at minus "
       "5 degrees Celsius the needle of the gauge has moved back, and it reads 183 kilopascals.")

R_OUT, R_IN = 0.8, 0.5            # the tyre and the rim
C = (1.0, 0.85)                   # the centre of the wheel
GAUGE = (2.2, 1.95)               # the centre of the dial
RG = 0.38


def needle(kpa):
    """The direction of the needle: 0 kPa at 225 degrees, 300 kPa at -45 degrees, clockwise."""
    a = math.radians(225 - 270 * kpa / 300)
    return (GAUGE[0] + 0.85 * RG * math.cos(a), GAUGE[1] + 0.85 * RG * math.sin(a))


def tyre(c, gauge, temp, fill):
    c.path([(-0.2, 0.05), (2.9, 0.05)], color="ink", width=style.CURVE)
    c.circle(C, R_OUT, color="ink", width=style.CURVE, fill=tint("muted", 0.55))
    c.circle(C, R_IN, color="ink", width=style.VECTOR, fill="white")
    c.circle(C, 0.12, color="ink", width=style.CTRL, fill=tint("muted", 0.8))
    # the valve and a short hose to the gauge
    v = (C[0] + 0.45, C[1] + 0.2)
    c.path([v, (1.75, 1.55), (GAUGE[0] - 0.25, GAUGE[1] - 0.3)], color="ink", width=style.VECTOR)
    c.circle(GAUGE, RG, color="ink", width=style.VECTOR, fill="white")
    for k in range(7):
        a = math.radians(225 - 45 * k)
        c.path([(GAUGE[0] + 0.8 * RG * math.cos(a), GAUGE[1] + 0.8 * RG * math.sin(a)),
                (GAUGE[0] + RG * math.cos(a), GAUGE[1] + RG * math.sin(a))], color="ink", width=style.CTRL)
    c.arrow(GAUGE, needle(gauge), color="accent", width=style.VECTOR)
    c.point(GAUGE, r=1.6)
    c.label((GAUGE[0] + RG, GAUGE[1]), rf"{gauge:.0f}\ \mathrm{{kPa}}", pos="right", gap=4)
    c.rounded_rect(-0.15, 2.05, 0.95, 2.45, 0.06, color="ink", width=style.VECTOR, fill=fill)
    c.label((0.4, 2.25), temp, pos="center")


@figure("t1-02-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    tyre(a, G1, r"30\,^\circ\mathrm{C}", tint("accent", 0.8))
    a.caption = "in the garage"
    tyre(b, round(G2), r"-5\,^\circ\mathrm{C}", "white")
    b.caption = "on a frosty morning"

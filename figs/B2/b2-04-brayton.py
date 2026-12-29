"""B2, Chapter 4, fig:pwp-brayton, Section 3. The ideal Brayton cycle of ex:pwp-brayton: air at T1 = 288.15 K, a
pressure ratio of 20, gamma = 1.4, and gas at T3 = 1644.15 K out of the burner. (a) The pressure-volume diagram, in
units of state 1: the adiabats p v^gamma = constant from 1 to 2 and from 3 to 4, and the lines of constant pressure
2 to 3 and 4 to 1; v2 = 20^(-1/1.4) = 0.1177, v3 = v2 T3/T2 = 0.2853 and v4 = T4/T1 = 2.424. (b) The
temperature-entropy diagram, with s - s1 = c_p ln(T/T1) - R ln(p/p1) for air with c_p = 1.005 kJ/(kg K) and
R = c_p (gamma - 1)/gamma. The temperature axis starts at 0 K, so that the area under a path is the heat: the light
area inside the cycle and the dark area under 4 to 1 together make the heat in, and the dark area alone is the heat
out. The asserts check ex:pwp-brayton."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import EXP, GAMMA, brayton  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

RP, T1, T3 = 20, 288.15, 1644.15
T2, T4, ETA = brayton(RP, T1, T3)
assert round(T2) == 678 and round(ETA, 3) == 0.575 and round(RP ** EXP, 3) == 2.354
V2, V3, V4 = RP ** (-1 / GAMMA), RP ** (-1 / GAMMA) * T3 / T2, T4 / T1
assert [round(V2, 4), round(V3, 4), round(V4, 3)] == [0.1177, 0.2853, 2.424]
CP = 1.005
R = CP * EXP


def s_of(T, p):
    return CP * math.log(T / T1) - R * math.log(p)


def isobar(p, Ta, Tb, n=60):
    return [(s_of(Ta + (Tb - Ta) * k / n, p), Ta + (Tb - Ta) * k / n) for k in range(n + 1)]


ALT = ("Two diagrams of the same cycle. (a) Pressure, as a multiple of the pressure at 1, from 0 to 20, against "
       "volume, as a multiple of the volume at 1, from 0 to 2.5. Point 1 is at 1 and 1. A steep curve rises from 1 "
       "to point 2 at a volume near 0.12 and a pressure of 20. A flat line runs right to point 3 near 0.29. A curve "
       "falls from 3 to point 4 at a volume near 2.4 and a pressure of 1, and a flat line returns to 1. (b) "
       "Temperature in kelvin, from 0 to 1800, against entropy from 0 to 1 kilojoule per kilogram per kelvin. Point "
       "1 at 288 K and point 2 at 678 K lie on one vertical line at 0. A curve rises from 2 to point 3 at 1644 K "
       "near 0.89. A vertical line drops to point 4 near 700 K, and a lower curve runs back to 1. A dark band under "
       "the curve from 4 to 1 marks the heat out; a lighter area inside the cycle sits on top of it.")


@figure("b2-04-brayton", size=(5.3, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def brayton_fig(a, b):
    ph.plot_frame(a, 0, 2.6, 0, 22, x="v/v_1", y="p/p_1", xticks=[0, 0.5, 1, 1.5, 2, 2.5],
                  yticks=[0, 5, 10, 15, 20], grid=False)
    n = 80
    comp = [(1 + (V2 - 1) * k / n, (1 + (V2 - 1) * k / n) ** (-GAMMA)) for k in range(n + 1)]
    expa = [(V3 + (V4 - V3) * k / n, RP * (V3 / (V3 + (V4 - V3) * k / n)) ** GAMMA) for k in range(n + 1)]
    a.curve(comp, color="series1", width=style.CURVE)
    a.curve([(V2, RP), (V3, RP)], color="series1", width=style.CURVE)
    a.curve(expa, color="series1", width=style.CURVE)
    a.curve([(V4, 1), (1, 1)], color="series1", width=style.CURVE)
    for p, lab, pos in (((1, 1), "1", "above right"), ((V2, RP), "2", "above"), ((V3, RP), "3", "above right"),
                        ((V4, 1), "4", "above right")):
        a.point(p, r=1.6)
        a.label(p, lab, pos=pos, gap=2.5)

    ph.plot_frame(b, -0.15, 1.0, 0, 1800, x=r"s - s_1", xunit=r"kJ/(kg\,K)", y="T", yunit="K",
                  xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 500, 1000, 1500], grid=False)
    top = isobar(RP, T2, T3)
    low = isobar(1, T4, T1)
    s3 = top[-1][0]
    b.region([(0, 0), (s3, 0)] + low, color="series1", k=0.55)
    b.region(top + low, color="series1", k=0.85)
    b.curve(top, color="series1", width=style.CURVE)
    b.curve([(s3, T3), (s3, T4)] + low + [(0, T2)], color="series1", width=style.CURVE)
    for p, lab, pos in (((0, T1), "1", "left"), ((0, T2), "2", "left"), ((s3, T3), "3", "above right"),
                        ((s3, T4), "4", "right")):
        b.point(p, r=1.6)
        b.label(p, lab, pos=pos, gap=2.5)
    b.label((0.45, 220), r"q_\mathrm{out}", pos="center")
    b.text((0.55, 860), "net", pos="center")
    b.text((0.55, 750), "work", pos="center")

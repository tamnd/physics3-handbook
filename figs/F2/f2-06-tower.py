"""F2, Chapter 6, fig:prp-tower. Two places where the line of the law fails (_f2_06, ex:prp-tower and ex:prp-speed).

(a) The height H = d tan(theta) for d = 5.00 m against the angle from 80 to 88 degrees, with the tangent at 85
degrees, H = 57.15 m + (d/cos^2 85) (theta - 85). A band of +-0.5 degree, shaded from the axis up to the curve, and the
steps it gives: on the curve +6.38 and -5.22 m, on the tangent +-5.74 m, written in the colours of the two lines.
(b) The speed v = s/t for s = 1.00 m against the time from 0.03 to 0.09 s, with the tangent at 0.050 s,
v = 20 m/s - (s/t^2)(t - 0.050). A band of +-0.010 s, shaded up to the curve, gives +5.0 and -3.3 m/s on the curve and
+-4.0 m/s on the tangent. The asserts check the numbers of the caption.
"""

import math

from _f2_06 import (D_TOW, DEG, H_TOW, H_TOW_DN, H_TOW_UP, S_RUN, T_RUN, TH_TOW, U_TH, U_TOW_LIN, U_TRUN, U_V_LIN,
                    V_DN, V_RUN, V_UP)

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH85, U5 = TH_TOW / DEG, U_TH / DEG


def tower(t):
    return D_TOW * math.tan(t * DEG)


def tower_tan(t):
    return H_TOW + D_TOW / math.cos(TH_TOW) ** 2 * (t - TH85) * DEG


def speed(t):
    return S_RUN / t


def speed_tan(t):
    return V_RUN - S_RUN / T_RUN ** 2 * (t - T_RUN)


A0 = TH85 - H_TOW / (D_TOW / math.cos(TH_TOW) ** 2 * DEG) + 0.05   # where the tangent leaves the axis
assert (D_TOW, round(TH85, 6), round(U5, 6), S_RUN, T_RUN, U_TRUN) == (5.0, 85, 0.5, 1.0, 0.05, 0.01)
assert abs(tower(TH85 + U5) - H_TOW - H_TOW_UP) < 1e-9 and abs(H_TOW - tower(TH85 - U5) - H_TOW_DN) < 1e-9
assert abs(tower_tan(TH85 + U5) - H_TOW - U_TOW_LIN) < 1e-9
assert (round(H_TOW_UP, 2), round(H_TOW_DN, 2), round(U_TOW_LIN, 2)) == (6.38, 5.22, 5.74)
assert abs(speed(T_RUN - U_TRUN) - V_RUN - V_UP) < 1e-9 and abs(speed_tan(T_RUN - U_TRUN) - V_RUN - U_V_LIN) < 1e-9
assert (round(V_UP, 1), round(V_DN, 1), round(U_V_LIN, 1)) == (5.0, 3.3, 4.0)
assert 80 < A0 < 80.2 and tower(88) < 150 and speed(0.03) < 40 and speed_tan(0.09) > 0

ALT = ("Two panels. (a) A graph of H in m, from 0 to 150, against theta in degrees from 80 to 88. A curve labelled "
       "d tan theta rises ever more steeply from about 28 m to 143 m. A straight line labelled tangent touches it "
       "at 85 degrees and 57.15 m. A shaded band from 84.5 to 85.5 degrees runs up from the axis to the curve. A note "
       "in the colour of the curve reads curve: +6.38, -5.22 m, and one in the colour of the line reads tangent: "
       "+-5.74 m. (b) A graph of v in m/s, from 0 to 40, against t in s from 0.03 to 0.09. A curve labelled s/t "
       "falls from 33 to 11 m/s and a straight line labelled tangent touches it at 0.050 s and 20 m/s. A shaded band "
       "from 0.040 to 0.060 s runs up to the curve. The notes read curve: +5.0, -3.3 m/s and tangent: +-4.0 m/s.")


def band(c, f, fn, a, b):
    xs = [a + (b - a) * k / 20 for k in range(21)]
    c.region([f(a, 0)] + [f(x, fn(x)) for x in xs] + [f(b, 0)], color="accent")


def notes(c, p, dy, first, second):
    c.label(p, first, pos="right", color="accent", gap=0, size="footnotesize")
    c.label(p + (0, -dy), second, pos="right", color="ink", gap=0, size="footnotesize")


def heights(c):
    f = ph.Frame(c, (80, 88), (0, 150), box=(0, 0, 2.2, 2.2))
    f.axes(r"\theta", "H", r"{}^\circ", "m", xticks=(80, 82, 84, 86, 88), yticks=(0, 50, 100, 150), grid=False,
           over=0.12)
    band(c, f, tower, TH85 - U5, TH85 + U5)
    f.curve(tower, 80, 88, color="accent", width=style.CURVE)
    pt = f.curve(tower_tan, A0, 88, color="ink", width=style.VECTOR)
    c.point(f(TH85, H_TOW), color="ink", r=1.8)
    c.label(f(87.3, tower(87.3)), r"d\tan\theta", pos="left", color="accent", gap=4)
    c.label(pt[-1], r"\text{tangent}", pos="right", gap=3)
    notes(c, f(80.3, 138), 0.24, f"\\text{{curve: }} {{+}}{H_TOW_UP:.2f},\\ -{H_TOW_DN:.2f}\\ \\mathrm{{m}}",
          f"\\text{{tangent: }} \\pm {U_TOW_LIN:.2f}\\ \\mathrm{{m}}")


def speeds(c):
    f = ph.Frame(c, (0.03, 0.09), (0, 40), box=(0, 0, 2.2, 2.2))
    f.axes("t", "v", "s", "m/s", xticks=(0.03, 0.05, 0.07, 0.09), yticks=(0, 10, 20, 30, 40), grid=False,
           over=0.12)
    band(c, f, speed, T_RUN - U_TRUN, T_RUN + U_TRUN)
    f.curve(speed, 0.03, 0.09, color="accent", width=style.CURVE)
    pt = f.curve(speed_tan, 0.03, 0.09, color="ink", width=style.VECTOR)
    c.point(f(T_RUN, V_RUN), color="ink", r=1.8)
    c.label(f(0.033, speed(0.033)), r"s/t", pos="right", color="accent", gap=4)
    c.label(pt[-1], r"\text{tangent}", pos="right", gap=3)
    notes(c, f(0.049, 37), 0.24, f"\\text{{curve: }} {{+}}{V_UP:.1f},\\ -{V_DN:.1f}\\ \\mathrm{{m/s}}",
          f"\\text{{tangent: }} \\pm {U_V_LIN:.1f}\\ \\mathrm{{m/s}}")


@figure("f2-06-tower", size=(FULL, 2.7), panels=2, alt=ALT)
def tower_fig(a, b):
    heights(a)
    speeds(b)

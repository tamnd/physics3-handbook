"""T1, Chapter 12, fig:phs-co2-diagram. The phase diagram of carbon dioxide, with the pressure on a scale of powers of
ten.

The curves of the solid with the vapour and with the liquid are subl_co2 and melt_co2 of _t1_12, the equations of
Span and Wagner [@span1996], from 150 K to the triple point T, 216.592 K and 0.51795 MPa, and from T to 340 K. The
curve of the vapour is the saturation pressure of data/T1/nist-webbook-fluids/extract/co2-saturation.csv, from 217 K
to 304 K, joined to T and to the critical point C, 304.1282 K and 7.3773 MPa. The dashed line is 101.325 kPa; it
meets the curve of the solid at 194.685 K, -78.46 °C, found by halving. Asserted: that temperature, and the pressure
of the solid with its vapour at 203.15 K, 0.198 MPa.
"""

import math

from _t1_12 import PC2, PT2, TC2, TT2, co2, melt_co2, subl_co2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = co2()
lo, hi = 150.0, TT2
for _ in range(60):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if subl_co2(m) < 101325.0 else (lo, m)
T_DRY = (lo + hi) / 2
assert round(T_DRY, 3) == 194.685 and round(T_DRY - 273.15, 2) == -78.46
assert round(subl_co2(203.15) / 1e6, 3) == 0.198


def lg(p):
    return math.log10(p)


SUB = [(150 + (TT2 - 150) * k / 100, lg(subl_co2(150 + (TT2 - 150) * k / 100))) for k in range(101)]
MELT = [(TT2 + (340 - TT2) * k / 100, lg(melt_co2(TT2 + (340 - TT2) * k / 100))) for k in range(101)]
VAP = [(TT2, lg(PT2))] + [(r["T_K"], lg(r["p_MPa"] * 1e6)) for r in C] + [(TC2, lg(PC2))]

ALT = ("The phase diagram of carbon dioxide: the pressure on a scale of powers of ten, from 100 pascals to a "
       "gigapascal, against the temperature, from 150 to 350 kelvin. The curve of the solid with its vapour rises "
       "steeply from the lower left to the triple point T, at 216.6 kelvin and 0.518 megapascals. From T the curve "
       "of the vapour rises more gently and ends at the critical point C, 304.1 kelvin and 7.38 megapascals. From "
       "T the curve of the solid with the liquid goes up and leans to the right, to about 0.9 gigapascals at 340 "
       "kelvin. The solid lies to the left, the liquid between the two upper curves, and the vapour below. A dashed "
       "horizontal line at 101.325 kilopascals lies below T and meets only the curve of the solid, at 194.7 "
       "kelvin, marked with a dot.")


@figure("t1-12-co2-diagram", size=(FULL, 2.8), alt=ALT)
def co2_diagram(c):
    f = ph.Frame(c, (150, 350), (2, 9.2), box=(0, 0, 4.3, 2.4))
    f.axes("T", "p", r"\mathrm{K}", r"\mathrm{Pa}", xticks=[150, 200, 250, 300, 350], yticks=[2, 3, 4, 5, 6, 7, 8, 9],
           yticklabels=["10^2", "10^3", "10^4", "10^5", "10^6", "10^7", "10^8", "10^9"], grid=True, over=0.15)
    p_air = lg(101325.0)
    c.path([f(150, p_air), f(350, p_air)], color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(350, p_air), r"101.325\,\mathrm{kPa}", pos="below left", gap=2, color="muted", size="footnotesize")
    for line, col in ((SUB, "series2"), (MELT, "series2"), (VAP, "series1")):
        f.curve(([x for x, _ in line], [y for _, y in line]), color=col)
    f.point(T_DRY, p_air, r"-78.5\,^\circ\mathrm{C}", pos="above left", r=1.9)
    f.point(TT2, lg(PT2), "T", pos="below right", r=2.0)
    f.point(TC2, lg(PC2), "C", pos="right", r=2.0)
    c.text(f(185, 7.0), "solid", pos="center")
    c.text(f(275, 8.0), "liquid", pos="center")
    c.text(f(290, 4.2), "vapour", pos="center")

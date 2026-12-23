"""T1, Chapter 4, fig:cal-adiabat. An adiabat and an isotherm of air through one state, 100 kPa and 1.0 L.

The isotherm is pV = 100 J. The adiabat is p V^gamma fixed with gamma = 1.40 (eq:hwk-adiabat, derived in
der:cal-adiabat). Both pass through (1.0 L, 100 kPa); the adiabat is the steeper. At 0.5 L the isotherm gives 200 kPa
and the adiabat 263.9 kPa, where the air is hotter by the factor 2^0.4 = 1.320. At 2.0 L they give 50.0 and 37.9 kPa.
Asserted: these four pressures and the factor.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

GAMMA, P0, V0 = 1.4, 100.0, 1.0
ISO = lambda v: P0 * V0 / v
ADI = lambda v: P0 * (V0 / v) ** GAMMA
assert round(ISO(0.5), 1) == 200.0 and round(ADI(0.5), 1) == 263.9
assert round(ISO(2.0), 1) == 50.0 and round(ADI(2.0), 1) == 37.9 and round(2 ** 0.4, 3) == 1.320

ALT = ("A graph of the pressure, from 0 to 300 kilopascals, against the volume, from 0 to 2.2 litres. Two curves pass "
       "through the marked state at 1.0 litre and 100 kilopascals. The isotherm falls gently, to 200 kilopascals at "
       "0.5 litre and 50 at 2.0 litres. The adiabat, for air with gamma equal to 1.40, is steeper: it reaches 264 "
       "kilopascals at 0.5 litre and 38 at 2.0 litres.")


@figure("t1-04-adiabat", size=(WIDE, 2.5), alt=ALT)
def adiabat(c):
    f = ph.Frame(c, (0, 2.2), (0, 300), box=(0, 0, 3.2, 2.1))
    f.axes("V", "p", "L", "kPa", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 100, 200, 300], grid=True, over=0.12)
    f.curve(ISO, 0.34, 2.2, color="muted", width=style.CURVE)
    f.curve(ADI, 0.45, 2.2, color="accent", width=style.CURVE)
    f.point(V0, P0, color="ink", r=1.9)
    f.point(0.5, ISO(0.5), color="muted", r=1.6)
    f.point(0.5, ADI(0.5), color="accent", r=1.6)
    c.text(f(1.45, ISO(1.45)), "isotherm", pos="above right", size="footnotesize", gap=4)
    c.text(f(2.2, ADI(2.2)), "adiabat", pos="below left", size="footnotesize", gap=4)
    c.label(f(V0, P0), "(1.0,\\ 100)", pos="above right", size="footnotesize")
    c.label(f(0.5, ADI(0.5)), "264", pos="right", size="footnotesize")
    c.label(f(0.5, ISO(0.5)), "200", pos="left", size="footnotesize")

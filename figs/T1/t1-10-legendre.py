"""T1, Chapter 10, fig:fre-legendre. From U(S) to F(T) for one mole of nitrogen at a fixed volume.

C_V = 5/2 R = 20.785 J/K, U = C_V T and S = C_V ln(T/300 K), counted from the state at 300 K. The tangents at 200, 300
and 400 K touch the curve at S = -8.43, 0 and 5.98 J/K and U = 4.16, 6.24 and 8.31 kJ and meet the axis S = 0 at F =
5.84, 6.24 and 5.92 kJ. (b) F(T) = C_V T [1 - ln(T/300 K)]. Asserted: these numbers.
"""

import math

from _t1_10 import R

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CV, TR = 2.5 * R, 300.0
TS = (200, 300, 400)


def s_of(t):
    return CV * math.log(t / TR)


def u_of(t):
    return CV * t / 1000


def f_of(t):
    return u_of(t) - t * s_of(t) / 1000


assert [round(s_of(t), 2) for t in TS] == [-8.43, 0.0, 5.98] and [round(u_of(t), 2) for t in TS] == [4.16, 6.24, 8.31]
assert [round(f_of(t), 2) for t in TS] == [5.84, 6.24, 5.92]

ALT = ("Two graphs. (a) The energy, from 3 to 10 kilojoules, against the entropy, from minus 10 to 10 joules per "
       "kelvin. The curve rises ever steeper. Three straight lines touch it, for 200, 300 and 400 kelvins, and "
       "each meets the upright axis at the entropy zero in a marked point, at 5.84, 6.24 and 5.92 kilojoules. (b) "
       "The heights of these points against the temperature, from 150 to 450 kelvins. They lie on a curve that is "
       "highest at 300 kelvins, the curve of F.")


@figure("t1-10-legendre", size=(FULL, 2.75), panels=2, share=True, alt=ALT)
def legendre(a, b):
    f = ph.Frame(a, (-10, 10), (3, 10), box=(0, 0, 1.95, 2.0))
    f.axes("S", "U", "J/K", "kJ", xticks=[-10, -5, 0, 5, 10], yticks=[4, 6, 8, 10],
           yticklabels=["4", "", "8", "10"], grid=True, over=0.1, yat=0)
    f.curve(lambda s: u_of(TR * math.exp(s / CV)), -10, 9.7, color="accent", width=style.CURVE)
    for t, lo, hi in ((200, -10, 2.5), (300, -8, 6), (400, -2, 9)):
        a.path([f(s, f_of(t) + t * s / 1000) for s in (lo, hi)], color="ink", width=style.VECTOR)
        f.point(s_of(t), u_of(t), r=1.8, color="accent")
        f.point(0, f_of(t), r=1.8, color="ink")
    a.label(f(s_of(200), u_of(200)), r"200\,\mathrm{K}", pos="below right", gap=3, size="footnotesize")
    a.label(f(6, f_of(300) + 1.8), r"300\,\mathrm{K}", pos="below right", gap=1, size="footnotesize")
    a.label(f(s_of(400), u_of(400)), r"400\,\mathrm{K}", pos="above left", gap=3, size="footnotesize")
    a.caption = "tangents of the energy"
    g = ph.Frame(b, (150, 450), (5, 6.4), box=(0, 0, 1.75, 2.0))
    g.axes("T", "F", "K", "kJ", xticks=[200, 300, 400], yticks=[5, 5.5, 6], grid=True, over=0.1)
    g.curve(f_of, 150, 450, color="accent", width=style.CURVE)
    for t in TS:
        g.point(t, f_of(t), r=1.8, color="ink")
    b.caption = "the heights on the axis"

"""F4, Chapter 9, fig:lgd-dipole-history. The dipole of the Earth in the 26 models of IGRF-14, 1900 to 2025.

From g10, g11 and h11 of each epoch (coefficients() of _f4_09, data set igrf14): (a) the field on the dipole equator,
B0 = (g10^2 + g11^2 + h11^2)^(1/2), from 32176 nT in 1900 to 29733 nT in 2025, 7.6 % less (asserted); (b) the tilt
of the dipole axis from the axis of spin, arccos(-g10/B0), highest in 1955 at 11.54 degrees and 9.21 degrees in
2025 (asserted). One dot every five years, joined by thin lines; the dots of 1900, 1955 (b) and 2025 are labelled.
"""

import math

from _f4_09 import coefficients

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YEARS = list(range(1900, 2026, 5))
B0, TILT = [], []
for y in YEARS:
    g, h = coefficients(f"{y}.0")
    b = math.sqrt(g[(1, 0)] ** 2 + g[(1, 1)] ** 2 + h[(1, 1)] ** 2)
    B0.append(b)
    TILT.append(math.degrees(math.acos(-g[(1, 0)] / b)))
assert len(YEARS) == 26 and round(B0[0]) == 32176 and round(B0[-1]) == 29733
assert round(100 * (1 - B0[-1] / B0[0]), 1) == 7.6
K = TILT.index(max(TILT))
assert YEARS[K] == 1955 and round(TILT[K], 2) == 11.54 and round(TILT[-1], 2) == 9.21

ALT = ("(a) The field on the equator of the Earth's dipole against the year from 1900 to 2025, one dot every five "
       "years: it falls steadily from 32176 nanotesla to 29733, by 7.6 percent, a little faster in recent decades. "
       "(b) The tilt of the dipole axis from the axis of spin over the same years: nearly level near 11.4 to 11.5 "
       "degrees until a peak of 11.54 degrees in 1955, then falling ever faster to 9.21 degrees in 2025.")


@figure("f4-09-dipole-history", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def history(a, b):
    f = ph.Frame(a, (1895, 2030), (29.5, 32.5), box=(0, 0, 2.0, 1.6))
    f.axes("\\text{year}", "B_0\\;(\\mu\\mathrm{T})", "", "", xticks=[1900, 1950, 2000], yticks=[30, 31, 32],
           grid=False, xat=29.5, yat=1895)
    f.curve((YEARS, [v / 1000 for v in B0]), color="ink", width=style.CONSTR)
    for y, v in zip(YEARS, B0):
        a.point(f(y, v / 1000), color="accent", r=1.5)
    a.label(f(1900, B0[0] / 1000), "32.18", pos="above right", size="small", gap=2)
    a.label(f(2025, B0[-1] / 1000), "29.73", pos="above right", size="small", gap=2)
    a.caption = "the field on its equator"

    g = ph.Frame(b, (1895, 2030), (9, 12), box=(0, 0, 2.0, 1.6))
    g.axes("\\text{year}", "\\text{tilt}", "", "{}^\\circ", xticks=[1900, 1950, 2000], yticks=[9, 10, 11, 12],
           grid=False, xat=9, yat=1895)
    g.curve((YEARS, TILT), color="ink", width=style.CONSTR)
    for y, v in zip(YEARS, TILT):
        b.point(g(y, v), color="accent", r=1.5)
    b.label(g(1955, TILT[K]), "11.54", pos="above", size="small", gap=3)
    b.label(g(2025, TILT[-1]), "9.21", pos="above right", size="small", gap=2)
    b.caption = "the tilt of its axis"

"""A1, Chapter 8, fig:hrd-lifetime. The main-sequence lifetime against the mass, both on log scales. The line is
eq:hrd-lifetime, t = 1.0e10 yr (M/M_sun)^-2.5 (lifetime() of _a1_08). The dots are the lifetimes of the models in
Fraknoi et al. (2022), table 22.1, for the types O5 to M0 (OPENSTAX_LIFE). The dashed line is the age of the
Universe, 13.8 billion years (Planck 2018). The open squares are the two stars of ex:hrd-lifetimes, 2 and 0.5 M_sun.

The program checks the agreement claimed in sec:hrd-lifetimes: within 3 percent from F0 to O5, 12 percent at G0, and a
factor of about 2 at M0.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

RATIO = {n: t.lifetime(m) / y for n, m, y in t.OPENSTAX_LIFE}
assert all(abs(RATIO[n] - 1) < 0.03 for n in ("O5", "B0", "A0", "F0"))
assert abs(RATIO["G0"] - 1) < 0.13 and abs(RATIO["K0"] - 1.25) < 0.01 and abs(RATIO["M0"] - 0.49) < 0.01
assert abs(t.lifetime(2.0) - 1.77e9) < 0.01e9 and abs(t.lifetime(0.5) - 5.66e10) < 0.01e10
MT = [0.1, 0.3, 1, 3, 10, 30, 100]
YT = [6, 8, 10, 12]

ALT = ("A graph of the main-sequence lifetime in years, on a log scale from 100 000 to 10 to the 13, against the "
       "mass in solar masses, on a log scale from 0.1 to 100. A straight line falls from about 3 times 10 to the 12 "
       "years at 0.1 solar masses to 100 000 years at 100 solar masses, through 10 billion years at 1 solar mass. "
       "Seven dots, labelled O5, B0, A0, F0, G0, K0 and M0, lie on the line from 40 down to 1.1 solar masses; K0 at "
       "0.8 lies a little below it and M0 at 0.4 above it. A dashed horizontal line marks the age of the Universe, "
       "13.8 billion years. Two open squares on the line mark 2 solar masses at 1.8 billion years and 0.5 solar "
       "masses at 57 billion years, above the dashed line.")


def lg(x: float) -> float:
    return math.log10(x)


@figure("a1-08-lifetime", size=(4.25, 3.3), aspect="auto", alt=ALT)
def lifetime(c):
    f = ph.Frame(c, (lg(0.1), lg(100)), (5.0, 13.0), box=(0.0, 0.0, 3.6, 2.9))
    f.axes(r"M/M_\odot", r"t_\mathrm{MS}", "", "yr", xticks=[lg(x) for x in MT], xticklabels=[str(x) for x in MT],
           yticks=YT, yticklabels=[r"10^{6}", r"10^{8}", r"10^{10}", r"10^{12}"], grid=False, over=(0.2, 0.15))
    ends = [f(lg(m), lg(t.lifetime(m))) for m in (0.1, 100.0)]
    c.path(ends, color="series1", width=style.CURVE)
    age = lg(t.AGE_UNIVERSE)
    c.path([f(lg(0.1), age), f(lg(100), age)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(lg(100), age), "age of the Universe", pos="above left", gap=2, size="footnotesize", halo=True)
    for name, m, y in t.OPENSTAX_LIFE:
        p = f(lg(m), lg(y))
        c.point(p, color="series2", r=1.9)
        c.label(p, rf"\mathrm{{{name}}}", pos="above right", gap=3, size="footnotesize", halo=True)
    for m in (2.0, 0.5):
        p = f(lg(m), lg(t.lifetime(m)))
        s = 0.055
        c.polygon([p + (-s, -s), p + (s, -s), p + (s, s), p + (-s, s)], color="ink", width=style.VECTOR)
    c.label(f(lg(30), lg(t.lifetime(30))), r"t_\mathrm{MS} \propto M^{-2.5}", pos="above right", gap=4,
            color="series1", halo=True)

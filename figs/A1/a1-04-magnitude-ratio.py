"""A1, Chapter 4, fig:tel-magnitude-ratio. The ratio of the fluxes of two stars, F_2/F_1 = 10^(0.4 (m_1 - m_2))
(eq:tel-flux-ratio), against their difference in magnitude, on a log scale: a straight line, a factor of 100 for
each 5 magnitudes.

Marked: 1 magnitude, a factor of 2.512; 2.5 magnitudes, 10; 5, 100; 7.5, 1000; 10, 10^4; and Sirius against Polaris,
3.48 magnitudes (ex:tel-sirius-polaris), a factor of about 25.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_04 as t

MARKS = [1.0, 2.5, 5.0, 7.5, 10.0]
SP = t.star_named("Polaris")["vmag"] - t.star_named("Sirius")["vmag"]
assert round(SP, 2) == 3.48 and round(t.flux_ratio(-SP)) == 25
assert round(t.flux_ratio(-1.0), 3) == 2.512 and round(t.flux_ratio(-5.0)) == 100

ALT = ("A graph of the flux ratio of two stars on a log scale, from 1 to 10 to the 4, against their difference in "
       "magnitude from 0 to 10. The points lie on a straight line: 1 magnitude is a factor of 2.512, 2.5 magnitudes "
       "a factor of 10, 5 magnitudes 100, 7.5 magnitudes 1000 and 10 magnitudes 10 to the 4. A point at 3.48 "
       "magnitudes, Sirius against Polaris, marks a factor of about 25.")


@figure("a1-04-magnitude-ratio", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def magnitude_ratio(c):
    f = ph.Frame(c, (0, 10.5), (0, 4.2))
    f.axes(r"m_{X,1} - m_{X,2}", r"F_{X,2}/F_{X,1}", "", "", xticks=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
           yticks=[0, 1, 2, 3, 4], yticklabels=["1", "10", "100", "1000", r"10^4"], over=(0.25, 0.12))
    for dec in range(4):
        for m in range(2, 10):
            c.tick(f(0, dec + math.log10(m)), (1, 0), length=1.8)
    xs = np.linspace(0, 10.5, 2)
    c.curve(f.pts(xs, 0.4 * xs))
    for dm in MARKS:
        p = f(dm, 0.4 * dm)
        c.point(p, color="ink", r=1.9)
        lab = f"{t.flux_ratio(-dm):.3f}" if dm == 1 else (r"10^4" if dm == 10 else f"{t.flux_ratio(-dm):.0f}")
        c.label(p, lab, pos="above left", gap=2.5, halo=True)
    p = f(SP, 0.4 * SP)
    c.segment(f(SP, 0), p, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(f(0, 0.4 * SP), p, color="muted", width=style.CONSTR, dash="dashed")
    c.point(p, color="accent", r=2.2)
    c.text(p, "Sirius and Polaris", pos="below right", gap=4, halo=True)

"""Q1, Chapter 11, fig:dbw-mass-year. The mass of the particles that the experiments of this chapter diffracted,
against the year of the paper: electrons (Davisson and Germer 1927), helium atoms and hydrogen molecules (Estermann
and Stern 1930), neutrons (Wollan and Shull 1948), C60 (Arndt and co-workers 1999, data/Q1/arndt1999) and
molecules beyond 25 000 u (Fein and co-workers 2019). Masses in atomic mass units: m_e/u = 5.486e-4, He 4.0026,
H2 2.0159, n 1.00866, C60 720.66 (the mean of the natural isotopes), and 25 000 for the lower bound of 2019.
"""

import math

from _q1_01 import M_E, M_U

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of the mass of a particle in atomic mass units, on a logarithmic axis from 10 to the minus 4 to 10 "
       "to the 5, against the year from 1920 to 2030. Six dots are labelled: electron in 1927, near 5 times 10 to the "
       "minus 4; helium atom and hydrogen molecule in 1930, at 4 and 2; neutron in 1948, at 1; C60 in 1999, at 720; "
       "and a molecule of 25 000 u in 2019. The dots climb by almost eight powers of ten.")

PTS = [
    (1927, M_E / M_U, "electron", "right"),
    (1930, 4.0026, "He", "above"),
    (1930, 2.0159, r"$\mathrm{H_2}$", "right"),
    (1948, 1.00866, "neutron", "below right"),
    (1999, 720.66, "C60", "left"),
    (2019, 25000.0, "25 000 u", "left"),
]
assert round(PTS[0][1], 7) == 0.0005486
assert round(math.log10(PTS[-1][1] / PTS[0][1]), 1) == 7.7


@figure("q1-11-mass-year", size=(FULL, 2.4), alt=ALT)
def mass_year(c):
    g = ph.Frame(c, (1920, 2030), (-4, 5), box=(0, 0, 5.0, 2.2))
    yt = list(range(-4, 6))
    g.axes("t", "m", "year", "u", xticks=(1920, 1940, 1960, 1980, 2000, 2020), yticks=yt,
           yticklabels=[f"10^{{{k}}}" for k in yt], grid=False)
    for t, m, name, pos in PTS:
        g.point(t, math.log10(m), color="accent", r=2.2)
        c.text(g(t, math.log10(m)), name, pos=pos, size="footnotesize", gap=4)

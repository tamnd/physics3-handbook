"""Q1, Chapter 8, fig:bhr-muonic. Three lengths on a logarithmic axis: the rms charge radius of the proton,
0.84075 fm (CODATA 2022), the first orbit of muonic hydrogen from eq:bhr-ions, a_0 m_e/mu with
mu = m_mu m_p/(m_mu + m_p), m_mu/m_e = 206.7682827 and m_p/m_e = 1836.152673426 (CODATA 2022), and the Bohr radius
a_0 of hydrogen.
"""

import math

from _q1_01 import A_0, log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A horizontal logarithmic axis of length from 0.1 to 100000 femtometres. A short bar at 0.84 fm is labelled "
       "proton. A bar at 284.7 fm is labelled muonic hydrogen, first orbit. A bar at 52918 fm is labelled hydrogen, "
       "first orbit. Arrows between the bars are labelled times 339 and times 186.")

R_P = 0.84075
MMU, MP = 206.7682827, 1836.152673426
MU = MMU * MP / (MMU + MP)
A0 = A_0 * 1e15
R_MU = A0 / MU
SIZES = [(R_P, "proton", 0.8), (R_MU, "muonic hydrogen, first orbit", 1.3), (A0, "hydrogen, first orbit", 1.8)]
assert f"{R_MU:.1f}" == "284.7" and f"{A0:.0f}" == "52918"
assert round(R_MU / R_P) == 339 and round(A0 / R_MU) == 186


@figure("q1-08-muonic", size=(FULL, 1.8), alt=ALT)
def muonic(c):
    g = ph.Frame(c, (-1, 5), (0, 2.2), box=(0, 0, 10.0, 2.6))
    c.path([g(-1, 0), g(5, 0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    log_ticks(c, g, -1, 5, 0, labels={-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10^4", 5: "10^5"})
    c.label(g(5, 0) + (0.3, 0), r"r\ (\mathrm{fm})", pos="right", gap=3)
    for v, name, h in SIZES:
        x = math.log10(v)
        c.segment(g(x, 0), g(x, h), color="accent", width=style.CURVE)
        c.text(g(x, h), name, pos="above", size="footnotesize", gap=2)
    for (a, _, _), (b, _, _) in zip(SIZES, SIZES[1:], strict=False):
        xa, xb = math.log10(a), math.log10(b)
        c.arrow(g(xa, 0.45), g(xb, 0.45), color="ink", width=style.CTRL)
        c.label(g((xa + xb) / 2, 0.45), rf"\times {round(b / a)}", pos="above", size="footnotesize", gap=2)

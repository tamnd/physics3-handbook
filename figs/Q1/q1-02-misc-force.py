"""Q1, Chapter 2, fig:fst-misc-force. An electron from rest in a uniform field of 1 MV/m: v/c against the time by
Newton (v = F t / m) and by relativity (p = F t, v/c = p c / E).

The program checks the numbers of the alt text: Newton reaches c at 1.70 ns and leaves the plot (v/c = 2) at 3.41 ns,
and relativity gives v/c = 0.986 at 10 ns.
"""

import math

from _q1_02 import C, E, MEC2

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

F = E * 1e6                                   # N, the force of 1 MV/m on an electron
MC = MEC2 * 1e6 * E / C                       # kg m/s, m_e c
T_C = MC / F                                  # s, the time at which Newton reaches c
assert f"{T_C * 1e9:.2f}" == "1.70" and f"{2 * T_C * 1e9:.2f}" == "3.41"


def beta_rel(t_ns: float) -> float:
    u = t_ns * 1e-9 / T_C
    return u / math.sqrt(1 + u * u)


assert f"{beta_rel(10):.3f}" == "0.986"

ALT = ("A plot of v over c, from 0 to 2, against the time from 0 to 10 nanoseconds, for an electron that starts "
       "from rest in a uniform field of 1 megavolt per metre. A dashed straight line from the origin, labelled "
       "Newton, crosses the dashed horizontal line v over c equal to 1 at 1.70 nanoseconds and leaves the top of "
       "the plot at 3.41 nanoseconds. A solid curve, labelled relativity, starts on the straight line, bends over "
       "and approaches the line at 1 from below, reaching 0.986 at 10 nanoseconds.")


@figure("q1-02-misc-force", size=(WIDE, 2.4), alt=ALT)
def misc_force(c):
    g = ph.Frame(c, (0, 10), (0, 2), box=(0, 0, 5.0, 2.5))
    g.axes(r"t\;(\mathrm{ns})", r"v/c", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1, 1.5, 2], grid=False)
    c.segment(g(0, 1), g(10, 1), color="muted", width=style.CTRL, dash="dashed")
    tc = T_C * 1e9
    g.curve(lambda t: t / tc, 0, 2 * tc, color="muted", width=style.VECTOR, dash="dashed")
    c.text(g(2 * tc, 2) + (0.08, -0.05), "Newton", pos="right", size="footnotesize", color="muted")
    g.curve(beta_rel, 0, 10, color="accent", n=400)
    c.text(g(6, beta_rel(6)) + (0, -0.08), "relativity", pos="below", size="footnotesize", color="accent")
    g.point(10, beta_rel(10), color="accent", r=2.2)

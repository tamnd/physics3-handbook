"""T1, Chapter 14, fig:stt-beam-law. The speeds in the oven, in the beam and behind the drum.

The curves u^2 e^(-u^2), u^3 e^(-u^2) and u^4 e^(-u^2), each divided by its top, with u = v/v_p. The tops lie at
sqrt(n/2): 1, 1.22 and 1.41, asserted here.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LAWS = [(2, "series1", "solid", "in the oven"), (3, "series2", "dashed", "in the beam"),
        (4, "series3", "dash dot", "behind the drum")]


def g(u, n):
    p = math.sqrt(n / 2)
    return (u / p) ** n * math.exp(p * p - u * u)


assert [round(math.sqrt(n / 2), 2) for n, *_ in LAWS] == [1, 1.22, 1.41]
for n in (2, 3, 4):
    assert max(g(k / 1000, n) for k in range(3001)) - 1 < 1e-9

ALT = ("Three hills of the same height 1 against the speed in units of the most likely speed, from 0 to 3. The solid "
       "one, in the oven, has its top at 1. The dashed one, in the beam, has its top at 1.22. The dash-dotted one, "
       "behind the drum, has its top at 1.41 and lies to the right of the others. A dotted line runs down from "
       "each top.")


@figure("t1-14-beam-law", size=(WIDE, 2.6), alt=ALT)
def beam_law(c):
    f = ph.Frame(c, (0, 3), (0, 1.1), box=(0, 0, 3.6, 2.0))
    f.axes(r"v/v_\mathrm{p}", "", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 0.5, 1], over=(0.12, 0.13))
    for n, col, dash, _ in LAWS:
        p = math.sqrt(n / 2)
        c.path([f(p, 0), f(p, 1)], color=col, width=style.CONSTR, dash="dotted")
        f.curve(lambda u, n=n: g(u, n), 0, 3, color=col, dash=dash)
        c.point(f(p, 1), color=col, r=1.8)
    c.text(f(0.55, g(0.55, 2)), LAWS[0][3], pos="above left", gap=2, color="series1")
    c.text(f(0.62, g(0.62, 4)), LAWS[2][3], pos="below right", gap=3, color="series3", halo=True)
    c.path([f(1.92, g(1.92, 3)), f(2.12, 0.72)], color="series2", width=style.CTRL)
    c.text(f(2.12, 0.72), LAWS[1][3], pos="right", gap=2, color="series2")

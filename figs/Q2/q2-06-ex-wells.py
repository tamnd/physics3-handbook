"""Q2, Chapter 6, fig:cmt-ex-wells. The probabilities of three wells in a row against the time.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = 10.0                             # ps, from the left well to the right one


def chances(t):
    u = math.pi * t / T / 2
    return math.cos(u) ** 4, 2 * math.sin(u) ** 2 * math.cos(u) ** 2, math.sin(u) ** 4


assert all(abs(sum(chances(t / 7)) - 1) < 1e-12 for t in range(100)) and f"{chances(5)[0]:.2f} {chances(5)[1]:.2f}" == "0.25 0.50"
STEP = 4.135667696e-15 / (2 * T * 1e-12)
assert f"{STEP * 1e4:.1f} {STEP / math.sqrt(2) * 1e4:.2f}" == "2.1 1.46"
ALT = ("Three curves against the time from 0 to 20 picoseconds. The left well starts at 1, falls to 0 at 10 and is back at 1 "
       "at 20. The right well starts at 0, reaches 1 at 10 and falls again. The middle well starts at 0, has the value one "
       "half at 5 and at 15, and is 0 at 10. At 5 the outer two have one quarter each.")


@figure("q2-06-ex-wells", size=(FULL, 2.7), alt=ALT)
def ex_wells(c):
    g = ph.Frame(c, (0, 20), (0, 1.1), box=(0, 0, 9.0, 4.0))
    for i in range(21):
        c.segment(g(i, 0), g(i, 1.1), color="light", width=style.GRID)
    for i in range(12):
        c.segment(g(0, i / 10), g(20, i / 10), color="light", width=style.GRID)
    g.axes("t", "P", "ps", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.25, 0.5, 0.75, 1], over=(0.15, 0.1))
    for k, color, dash in ((0, "accent", None), (1, "ink", "dashed"), (2, "accent", "dotted")):
        g.curve(lambda t, k=k: chances(t)[k], n=300, color=color, **({"dash": dash} if dash else {}))
    c.text(g(2.6, 0.82), "left", pos="right", size="footnotesize")
    c.text(g(5, 0.52), "middle", pos="above", size="footnotesize")
    c.text(g(10, 1.02), "right", pos="above", size="footnotesize")

"""Q2, Chapter 6, fig:cmt-ex-breathing. The spread of the place of three ions on equal springs, against the time.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H = 1 / math.sqrt(2)
IONS = {"A": (H / 2, 2 * H, 0.0), "B": (0.5, 2.0, 0.125), "C": (math.sqrt(1.5), math.sqrt(1.5), 0.0)}


def spread(q, t):
    w = 2 * math.pi * 2.0 * (t - q[2])
    return math.hypot(q[0] * math.cos(w), q[1] * math.sin(w))


assert f"{IONS['A'][0]:.2f} {IONS['A'][1]:.2f} {IONS['C'][0]:.2f}" == "0.35 1.41 1.22"
assert abs(spread(IONS["B"], 0) - 2) < 1e-12 and abs(spread(IONS["A"], 0.25) - H / 2) < 1e-9
ALT = ("The spread of the place in units of x 0, from 0 to 2.2, against the time from 0 to 0.5 microseconds, on squared "
       "paper. Curve A starts at 0.35, rises to 1.41 and is back at 0.35 at 0.25 microseconds, and repeats. Curve B starts "
       "at 2.0, falls to 0.5 at 0.125 and is back at 2.0 at 0.25. Curve C is level at 1.22.")


@figure("q2-06-ex-breathing", size=(FULL, 2.8), alt=ALT)
def breathing(c):
    g = ph.Frame(c, (0, 0.5), (0, 2.2), box=(0, 0, 9.0, 4.4))
    for i in range(21):
        c.segment(g(i / 40, 0), g(i / 40, 2.2), color="light", width=style.GRID)
    for i in range(23):
        c.segment(g(0, i / 10), g(0.5, i / 10), color="light", width=style.GRID)
    g.axes(r"t\;(\mu\mathrm{s})", r"\Delta x/x_0", "", "", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.5, 1, 1.5, 2],
           over=(0.15, 0.1))
    for name, dash, at in (("A", None, None), ("B", "dashed", None), ("C", "dotted", None)):
        g.curve(lambda t, q=IONS[name]: spread(q, t), n=500, color="accent" if name != "C" else "ink",
                **({"dash": dash} if dash else {}))
        c.text(g(0.507, spread(IONS[name], 0.5)), name, pos="right", size="footnotesize", gap=3)

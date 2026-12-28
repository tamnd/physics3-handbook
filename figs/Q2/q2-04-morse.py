"""Q2, Chapter 4, fig:qho-morse. The well of eq:qho-morse for carbon monoxide with every fifth level, and the steps
of the measured levels (huber1979) beside the line of eq:qho-shrink.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import CO  # noqa: E402
from _q2_04b import BEND, CHI, DEPTH, STEPS, morse, rung  # noqa: E402

END = 1 / (2 * CHI)
assert abs(rung(END - 0.5) - DEPTH) < 1e-9 and len(STEPS) >= 20 and f"{STEPS[19]:.0f}" == "1653"
ALT = ("Panel a: the energy of a pair of atoms against their distance beyond the bond length, from minus 45 to 230 "
       "picometres. The curve falls steeply to 0 and rises more and more gently towards a dashed line at 11 "
       "electronvolts. Level lines join its two sides. At the bottom they are 1.3 apart, near the top they crowd "
       "together. Panel b: the step in wave numbers against n plus 1 from 0 to 90. Dots go from 2143 at 1 down to "
       "1653 at 20. A solid line starts at 2170 and falls to zero at 82, and the dots lie on it. A dashed line stays "
       "at 2170.")


@figure("q2-04-morse", size=(FULL, 3.0), panels=2, alt=ALT)
def well(a, b):
    g = ph.Frame(a, (-45, 230), (0, 12.6), box=(0, 0, 4.4, 4.4))
    g.axes("x", "U", "pm", "eV", xticks=[0, 50, 100, 150, 200], yticks=[0, 2, 4, 6, 8, 10, 12], over=(0.12, 0.1))
    a.segment(g(-45, DEPTH), g(230, DEPTH), color="muted", width=style.CTRL, dash="dashed")
    for n in range(0, 80, 5):
        r = math.sqrt(rung(n) / DEPTH)
        a.segment(g(-math.log(1 + r) / BEND, rung(n)), g(min(-math.log(1 - r) / BEND, 230), rung(n)), color="accent",
                  width=style.CTRL)
    xs = [-45 + 275 * i / 500 for i in range(501)]
    a.curve([g(x, morse(x)) for x in xs if morse(x) <= 12.6], color="ink")
    h = ph.Frame(b, (0, 90), (0, 2500), box=(0, 0, 4.4, 4.4))
    h.axes("n + 1", "", "", r"\mathrm{cm}^{-1}", xticks=[0, 20, 40, 60, 80], yticks=[0, 500, 1000, 1500, 2000],
           over=(0.12, 0.1))
    b.segment(h(0, CO["w_e"]), h(90, CO["w_e"]), color="ink", width=style.CTRL, dash="dashed")
    b.segment(h(0, CO["w_e"]), h(END, 0), color="ink", width=style.VECTOR)
    for n in range(20):
        b.point(h(n + 1, STEPS[n]), color="accent", r=0.05)
    a.caption, b.caption = "the well", "the steps"

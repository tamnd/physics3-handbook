"""Q2, Chapter 4, fig:qho-states. The five lowest states of the harmonic oscillator at the heights of their energies:
the waves and the densities.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import state  # noqa: E402

assert [f"{max(state(n, i / 100) ** 2 for i in range(500)):.2f}" for n in (0, 4)] == ["0.56", "0.33"]
ALT = ("Two panels, each with a parabola and five dashed lines at the energies 0.5, 1.5, 2.5, 3.5 and 4.5 in units "
       "of h bar omega, for x from minus 4.6 to 4.6 lengths x 0. Panel a: on each line stands a wave, with one, two, "
       "three, four and five bumps from the bottom up. Panel b: on each line stands the density, with the same "
       "number of bumps, all above the line. The outer bumps are the highest. All curves run a little past the "
       "parabola.")


@figure("q2-04-states", size=(FULL, 3.4), panels=2, share=True, alt=ALT)
def states(a, b):
    for c, power, amp in ((a, 1, 0.52), (b, 2, 1.25)):
        g = ph.Frame(c, (-4.6, 4.6), (0, 5.6), box=(0, 0, 4.4, 5.2))
        g.axes("x/x_0", r"E/\hbar\omega", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1.5, 2.5, 3.5, 4.5],
               over=(0.12, 0.1))
        xs = [i / 20 for i in range(-66, 67)]
        c.path([g(x, x * x / 2) for x in xs], color="ink", width=style.VECTOR)
        for n in range(5):
            e, far = n + 0.5, math.sqrt(2 * n + 1) + 1.5
            c.segment(g(-far, e), g(far, e), color="muted", width=style.CTRL, dash="dashed")
            c.curve([g(x, e + amp * state(n, x) ** power) for x in (far * i / 150 for i in range(-150, 151))],
                    color="accent")
    a.caption, b.caption = "the waves", "the densities"

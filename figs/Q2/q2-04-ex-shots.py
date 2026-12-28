"""Q2, Chapter 4, fig:qho-ex-shots. Solutions of eq:qho-unitless that start with the height 1 and the slope 0, for
the energies 2.4, 2.5 and 2.6, by _q2_04.shot.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import shot  # noqa: E402

CASES = [("2.4", 2.4), ("2.5", 2.5), ("2.6", 2.6)]
LOW, HIGH = -1.6, 1.6
assert shot(2.4, 3.6) < LOW and abs(shot(2.5, 4.4)) < 0.01 and shot(2.6, 3.8) > HIGH
ALT = ("Three panels, each with a curve against x from 0 to 4.5 that starts at 1, falls through zero near 0.7 and "
       "has a valley near 1.6 with the depth 0.9. Panel a: from the valley the curve comes up a little and then "
       "runs away downwards. Panel b: the curve comes back to zero from below and stays there. Panel c: the curve "
       "comes back through zero and runs away upwards.")


@figure("q2-04-ex-shots", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def ex_shots(*panels):
    for c, (_, eps) in zip(panels, CASES):
        g = ph.Frame(c, (0, 4.5), (LOW, HIGH), box=(0, 0, 2.7, 3.0))
        g.axes(r"\xi", "", "", "", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1], over=(0.12, 0.1))
        xs = []
        for i in range(451):
            if not LOW <= shot(eps, i / 100) <= HIGH:
                break
            xs.append(i / 100)
        g.curve((xs, [shot(eps, x) for x in xs]), color="accent")

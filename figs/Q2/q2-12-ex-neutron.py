"""Q2, Chapter 12, fig:vwk-ex-neutron. The density of a neutron over a mirror in one of its states.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import Z0, ZEROS, bounce, height, near  # noqa: E402

DENS = bounce(5)
NODES = [Z0 * (ZEROS[4] - z) for z in ZEROS[3::-1]]
assert near(height(5), 46.6, 0.05) and near(NODES[0], 6.8, 0.05) and near(NODES[1], 14.2, 0.05)
assert near(sum(DENS(0.1 * i) for i in range(1, 700)) * 0.1, 1, 0.005) and near(math.sqrt(2 * 9.81 * 46.6e-6), 0.0302, 1e-4)
ALT = ("The density against the height from 0 to 60 micrometres. It has five humps and is zero at 0, 6.8, 14.2, 22.6 and 32.9. The humps get wider "
       "and higher to the right. The last one has its top at 41 and ends in a tail that is gone near 60.")


@figure("q2-12-ex-neutron", size=(0.9 * FULL, 2.4), alt=ALT)
def neutron(c):
    f = ph.Frame(c, (0, 60), (0, 0.06), box=(0, 0, 9.0, 3.6))
    f.axes(r"z\;(\mu\mathrm{m})", r"\lvert\psi\rvert^2", "", "", xticks=range(0, 61, 5), xticklabels=[str(i) if i % 10 == 0 else "" for i in range(0, 61, 5)], yticks=(),
           over=(0.25, 0.2))
    pts = [f(0.25 * i, DENS(0.25 * i)) for i in range(241)]
    c.region([*pts, f(60, 0), f(0, 0)], color="accent", k=0.85)
    c.curve(pts)

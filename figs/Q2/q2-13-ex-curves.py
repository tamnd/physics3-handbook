"""Q2, Chapter 13, fig:tdp-ex-curves. The probability of state 2 for three frequencies of the same push.
"""

import math
import os
import sys

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near, rabi  # noqa: E402

OM = math.pi / 4  # per microsecond
assert near(OM, 0.785, 3) and near(rabi(OM, OM, 4 / math.sqrt(2)), 0.5, 9) and near(rabi(OM, 2 * OM, 4 / math.sqrt(5)), 0.2, 9)
ALT = ("Three curves of the probability of state 2 against the time from 0 to 10 microseconds. The black curve A rises to 1 at 4 and falls to 0 at 8. "
       "The dashed curve B swings between 0 and 0.5 and has its first maximum at 2.8. The red curve C swings between 0 and 0.2, with the first maximum at 1.8.")


@figure("q2-13-ex-curves", size=(4.6, 2.8), alt=ALT)
def curves(c):
    f = ph.Frame(c, (0, 10), (0, 1.1), box=(0, 0, 8, 4.4))
    f.axes(r"t\;(\mu\mathrm{s})", "P_2", "", "", xticks=range(11), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=(0.3, 0.25))
    for d, col, dash in ((0, "ink", "solid"), (1, "ink", "dashed"), (2, "accent", "solid")):
        f.curve(lambda t, d=d: rabi(OM, d * OM, t), color=col, dash=dash, n=240)
    c.label(f(4, 1), r"\mathrm{A}", pos="above", gap=3)
    c.label(f(8.5, 0.5), r"\mathrm{B}", pos="above", gap=3)
    c.label(f(5.35, 0.2), r"\mathrm{C}", pos="above", color="accent", gap=3)

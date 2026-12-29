"""Q2, Chapter 12, fig:vwk-opening. The energy of helium from six guesses, and the measured value.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import HE, HELIUM  # noqa: E402

assert all(e > HE for _, e in HELIUM) and len(HELIUM) == 6
ALT = ("Six short bars against the energy from minus 80 to minus 74 electronvolts. From left to right they go down like stairs: minus 74.83 with no free number, "
       "minus 77.49 with one, minus 78.25 and minus 78.67 with two, minus 78.98 with three and minus 79.00 with six. A red line "
       "at minus 79.005 runs under all of them, and no bar lies below it.")


@figure("q2-12-opening", size=(FULL, 3.2), alt=ALT)
def opening(c):
    f = ph.Frame(c, (0, 6.6), (-80, -74), box=(0, 0, 11.0, 5.6))
    f.axes("", "E", "", "eV", xticks=(), yticks=range(-80, -73), over=(0.2, 0.3))
    c.segment(f(0, HE), f(6.5, HE), color="accent", width=style.CURVE)
    c.text(f(0.75, HE), "measured", pos="below", color="accent", gap=4)
    for i, (n, e) in enumerate(HELIUM):
        x = 0.35 + i
        c.segment(f(x, e), f(x + 0.8, e), color="ink", width=2.4)
        c.label(f(x + 0.4, e), f"-{-e:.2f}", pos="above", gap=4)
        c.label(f(x + 0.4, -80), str(n), pos="below", gap=5)
    c.text(f(3.25, -80), "free numbers in the guess", pos="below", gap=17)

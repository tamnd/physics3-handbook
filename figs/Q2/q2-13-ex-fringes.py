"""Q2, Chapter 13, fig:tdp-ex-fringes. Fringes of a beam of caesium, for the exercise.
"""

import math
import os
import sys

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near, turn  # noqa: E402

PULSE = 0.5e-3  # s
WAIT = 8.0e-3 - 4 / math.pi * PULSE  # so that the tops lie 125 Hz apart


def two(f):
    om, d = math.pi / 2 / PULSE, 2 * math.pi * f
    b = turn(turn(turn((1, 0), om, d, PULSE), 0, d, WAIT), om, d, PULSE)
    return abs(b[1]) ** 2


assert near(two(0), 1, 9) and two(125) > 0.98 and two(125) > max(two(122), two(128)) and two(62.5) < 0.01
ALT = ("The probability of state 2 against the difference of the frequency from minus 500 to 500 hertz. Nine even fringes: tops at zero and at "
       "plus and minus 125, 250, 375 and 500 hertz, with zeros halfway between. The outer tops are a little lower than the one in the middle.")


@figure("q2-13-ex-fringes", size=(4.8, 2.6), alt=ALT)
def fringes(c):
    f = ph.Frame(c, (-500, 500), (0, 1.1), box=(0, 0, 8.4, 4))
    f.axes("f - f_0", "P_2", "Hz", "", xticks=(-500, -250, 0, 250, 500), yticks=(0, 0.5, 1), over=(0.3, 0.25))
    f.curve(two, color="ink", n=500)

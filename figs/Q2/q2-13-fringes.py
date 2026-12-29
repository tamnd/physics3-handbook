"""Q2, Chapter 13, fig:tdp-fringes. The probability of state 2 behind two half pulses, against the detuning.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near, turn  # noqa: E402


def two(x, wait):
    """P_2 for the detuning of x hertz times the length of a pulse and a wait in units of that length."""
    om, d = math.pi / 2, 2 * math.pi * x
    b = turn(turn(turn((1, 0), om, d, 1), 0, d, wait), om, d, 1)
    return abs(b[1]) ** 2


assert near(two(0, 10), 1, 9) and near(two(0, 20), 1, 9)
ALT = ("Two graphs of the probability of state 2 against the detuning in hertz times the length of a pulse. Picture a, from minus 1.5 to 1.5: more than ten narrow fringes "
       "stand under a hill. They reach 1 in the middle and get lower to both sides, until nearly nothing is left at 0.9. Picture b, from minus 0.15 to 0.15: "
       "a black curve with tops at zero and at plus and minus 0.09, and a red curve with twice as many fringes.")


@figure("q2-13-fringes", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def fringes(a, b):
    f = ph.Frame(a, (-1.5, 1.5), (0, 1.1), box=(0, 0, 4.4, 3.2))
    f.axes(r"\delta t_\mathrm{p}/2\pi", "P_2", "", "", xticks=(-1, 0, 1), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    f.curve(lambda x: two(x, 10), color="ink", width=style.VECTOR, n=1800)
    g = ph.Frame(b, (-0.15, 0.15), (0, 1.1), box=(0, 0, 4.4, 3.2))
    g.axes(r"\delta t_\mathrm{p}/2\pi", "", "", "", xticks=(-0.1, 0, 0.1), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    g.curve(lambda x: two(x, 20), color="accent", n=240)
    g.curve(lambda x: two(x, 10), color="ink", n=240)
    a.caption, b.caption = "the whole pattern", "the middle, for two waits"

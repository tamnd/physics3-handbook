"""Q2, Chapter 12, fig:vwk-close. The WKB waves from both ends of a valley below, at and above a level.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import near  # noqa: E402

CASES = (2.2, 2.5, 2.8)  # energies in units of hbar omega


def phase(e, x):
    """The integral of p/hbar from the left turning point to x in the valley of a spring, x in units of x_0."""
    a = math.sqrt(2 * e)
    return e * (math.asin(x / a) + math.pi / 2) + x * math.sqrt(max(2 * e - x * x, 0)) / 2


def wave(e, x, side):
    ph0 = phase(e, x) if side < 0 else math.pi * e - phase(e, x)
    return math.sin(ph0 + math.pi / 4) / (2 * e - x * x) ** 0.25


assert all(near(wave(2.5, x, -1), wave(2.5, x, 1), 1e-9) for x in (-1.5, -0.4, 0, 0.9)) and near(phase(2.5, 5 ** 0.5), 2.5 * math.pi, 1e-9)
assert abs(wave(2.2, 0, -1) - wave(2.2, 0, 1)) < 1e-9 and abs(wave(2.2, 0.8, -1) - wave(2.2, 0.8, 1)) > 0.1
ALT = ("Three pictures of a wave with three humps between two dotted lines, the turning points. A black wave starts at the left end, a red one at the "
       "right end, and they overlap in the middle. In the first and the third picture they cross in the middle with different slopes. In "
       "the second picture they lie on each other.")


@figure("q2-12-close", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def close(*cs):
    for c, e, words in zip(cs, CASES, ("below the level", "at the level", "above the level"), strict=True):
        f = ph.Frame(c, (-2.8, 2.8), (-1, 1.2), box=(0, 0, 3.0, 2.2))
        a = math.sqrt(2 * e)
        c.segment(f(-2.8, 0), f(2.8, 0), color="ink", width=style.AXIS)
        for x, name in ((-a, "x_1"), (a, "x_2")):
            c.segment(f(x, -1), f(x, 1.2), color="ink", width=style.CTRL, dash="dotted")
            c.label(f(x, -1), name, pos="below", gap=3)
        xs = [-a + 0.12 + 0.02 * i for i in range(int((a + 0.78) / 0.02))]
        c.path([f(-x, wave(e, -x, 1)) for x in xs], color="accent", width=style.CURVE)
        c.path([f(x, wave(e, x, -1)) for x in xs], color="ink", width=style.CURVE, dash="dashed" if e == 2.5 else "solid")
        c.caption = words

"""Q2, Chapter 11, fig:ptb-stark-levels. The levels n = 2 and n = 1 of hydrogen against the electric field.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

EA = 5.29177e-11 * 1e7 * 1000  # e a0 E in meV, at 10^7 V/m
DOWN = 0.5 * 7.42e-41 * 1e14 / 1.602177e-19 * 1e9  # neV
assert near(3 * EA, 1.59, 5e-3) and near(DOWN, 23, 0.3)
ALT = ("Picture a: the shift of the level n equal to 2 against the field from 0 to ten million volts per metre. One line rises to 1.59 milli-electronvolts, one stays "
       "at zero and is marked two states, one falls to minus 1.59. Picture b: the level n equal to 1. A curve starts level at zero "
       "and bends down to minus 23 nano-electronvolts.")


@figure("q2-11-stark-levels", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def stark(a, b):
    g = ph.Frame(a, (0, 1), (-2, 2), box=(0, 0, 3.8, 3.2))
    g.axes("", r"\Delta E", "", "meV", xticks=(0, 0.5, 1), yticks=(-2, -1, 0, 1, 2), over=(0.2, 0.2))
    for k, words, pos in ((1, "1 state", "above left"), (0, "2 states", "above"), (-1, "1 state", "below left")):
        a.segment(g(0, 0), g(1, 3 * EA * k), color="accent" if k else "ink", width=style.CURVE)
        a.text(g(0.6, 3 * EA * k * 0.6), words, pos=pos, color="accent" if k else "ink", gap=5)
    f = ph.Frame(b, (0, 1), (-30, 10), box=(0, 0, 3.8, 3.2))
    f.axes("", r"\Delta E", "", "neV", xticks=(0, 0.5, 1), yticks=(-30, -20, -10, 0, 10), over=(0.2, 0.2))
    b.curve(f.fn(lambda x: -DOWN * x * x))
    for p, q in ((a, g(0.5, -2)), (b, f(0.5, -30))):
        p.label(q, r"\mathcal{E}\ (10^7\ \mathrm{V/m})", pos="below", gap=15)
    a.caption, b.caption = "$n = 2$", "$n = 1$"

"""F4, Chapter 1, fig:anf-log-cut. The principal logarithm and its cut.

(a) The z plane with the cut along the negative real axis (accent), the unit circle walked counterclockwise from
z = 1 (arrow), and the points -1 + 0.01i and -1 - 0.01i on either side of the cut (drawn apart for clarity), where
Im ln z = 3.13159 and -3.13159 (ex:anf-log-jump; asserted). (b) Im ln z on the walk, against the angle t walked, from
0 to 2 pi: it equals t up to pi and t - 2 pi after it, so it jumps by 2 pi at the cut (dotted), while Re ln z = ln 1
= 0 stays put.
"""

import cmath
import math

import numpy as np
from _f4_01 import zaxes

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert round(cmath.log(-1 + 0.01j).imag, 5) == 3.13159 and round(cmath.log(-1 - 0.01j).imag, 5) == -3.13159

ALT = ("(a) The z plane with a thick coloured line along the negative real axis, the cut, and the unit circle with "
       "an arrow that runs counterclockwise from 1. Two dots sit close above and close "
       "below the cut at minus 1, marked as about pi and about minus pi. "
       "(b) A graph of the imaginary part of ln z against the angle walked round the circle, from 0 to 2 pi. It "
       "rises in a straight line from 0 to pi, drops at a dotted vertical line to minus pi, and rises again to 0 at "
       "2 pi.")


@figure("f4-01-log-cut", size=(WIDE, 1.9), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def log_cut(a, b):
    a.view(-1.85, 1.75, -1.6, 1.75)
    zaxes(a, -1.6, 1.5, -1.4, 1.4, xticks=[-1, 1], yticks=[-1, 1])
    a.segment((-1.6, 0.0), (0.0, 0.0), color="accent", width=2.0)
    a.circle((0.0, 0.0), 1.0, color="ink", width=style.VECTOR)
    t = np.radians(np.linspace(20, 40, 10))
    a.path(np.stack([np.cos(t), np.sin(t)], 1), color="ink", width=style.VECTOR, arrow="->")
    a.point((-1.0, 0.12), r=1.8)
    a.point((-1.0, -0.12), r=1.8)
    a.label((-1.05, 0.12), "\\approx \\pi", pos="above left")
    a.label((-1.05, -0.12), "\\approx -\\pi", pos="below left")
    a.caption = "the walk round the origin"

    f = ph.Frame(b, (0, 2 * math.pi), (-math.pi, math.pi), box=(0, -1.0, 2.6, 1.0))
    f.axes("t", "\\operatorname{Im} \\ln z", "", "", xticks=[0, math.pi, 2 * math.pi],
           yticks=[-math.pi, math.pi], xticklabels=["0", "\\pi", "2\\pi"], yticklabels=["-\\pi", "\\pi"],
           grid=False, xat=0)
    b.path([f(0, 0), f(math.pi, math.pi)], color="accent", width=style.CURVE)
    b.path([f(math.pi, -math.pi), f(2 * math.pi, 0)], color="accent", width=style.CURVE)
    b.segment(f(math.pi, math.pi), f(math.pi, -math.pi), color="muted", width=style.CONSTR, dash="dotted")
    b.point(f(math.pi, math.pi), r=1.8, color="accent")
    b.point(f(math.pi, -math.pi), r=1.8, color="accent", hollow=True)
    b.caption = "the angle part of ln z"

"""E3, Chapter 7, fig:ifr-two-beam. The irradiance of two coherent beams against their phase difference,
I = I_1 + I_2 + 2 sqrt(I_1 I_2) cos delta, in units of I_1, for delta from 0 to 4 pi.

(a) I_2 = I_1: I runs from 4 I_1 down to 0, the visibility V = (I_max - I_min)/(I_max + I_min) = 1.
(b) I_2 = I_1/4: I runs from 2.25 I_1 down to 0.25 I_1, V = 0.8 (asserted).
A dashed line marks the mean, I_1 + I_2, in each; (b) marks I_max and I_min.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph


def irr(delta, r):
    """I / I_1 for I_2 = r I_1."""
    return 1 + r + 2 * math.sqrt(r) * np.cos(delta)


def vis(r):
    hi, lo = irr(0.0, r), irr(math.pi, r)
    return (hi - lo) / (hi + lo)


assert (irr(0.0, 1.0), irr(math.pi, 1.0), vis(1.0)) == (4.0, 0.0, 1.0)
assert (irr(0.0, 0.25), irr(math.pi, 0.25)) == (2.25, 0.25) and round(vis(0.25), 12) == 0.8

ALT = ("Two graphs of the irradiance I over I 1, from 0 to 4, against the phase difference delta, from 0 to 4 pi. "
       "(a) With I 2 equal to I 1 the curve is a cosine swinging between 4 at delta = 0, 2 pi and 4 pi and 0 at pi "
       "and 3 pi; a dashed line marks its mean, 2. The visibility is 1. (b) With I 2 a quarter of I 1 the curve swings "
       "only between I max = 2.25 and I min = 0.25 about its mean, 1.25, marked by a dashed line. The visibility is "
       "0.8.")

TICKS = [k * math.pi for k in range(5)]
TLAB = ["0", r"\pi", r"2\pi", r"3\pi", r"4\pi"]


@figure("e3-07-two-beam", size=(W(1.0), 2.0), panels=2, ratios=(1.0, 1.0), share=True, alt=ALT)
def two_beam(a, b):
    xs = np.linspace(0, 4 * math.pi, 401)
    for c, r in ((a, 1.0), (b, 0.25)):
        f = ph.Frame(c, (0, 4 * math.pi), (0, 4), box=(0, 0, 3.2, 2.0))
        f.axes("", "I/I_1", xticks=TICKS, xticklabels=TLAB, yticks=[0, 1, 2, 3, 4])
        c.label(f(4 * math.pi, 0) + (0.25, 0), r"\delta", pos="below", gap=3)
        mean = 1 + r
        c.segment(f(0, mean), f(4 * math.pi, mean), color="muted", width=style.CTRL, dash="dashed")
        f.curve((xs, irr(xs, r)), color="accent", width=style.CURVE)
        if r < 1:
            # I_max and I_min carried out to the right of the plot, past the end of the axis
            xr = f(4 * math.pi, 0)[0] + 0.42
            for d0, val, name in ((4 * math.pi, irr(0.0, r), r"I_\mathrm{max}"),
                                  (3 * math.pi, irr(math.pi, r), r"I_\mathrm{min}")):
                f.point(d0, val, color="accent", r=2.0)
                c.segment(f(d0, val), (xr, f(d0, val)[1]), color="muted", width=style.CONSTR, dash="dotted")
                c.label((xr, f(d0, val)[1]), name, pos="right", gap=2)
    a.caption = r"$I_2 = I_1$, $\mathcal{V} = 1$"
    b.caption = r"$I_2 = I_1/4$, $\mathcal{V} = 0.8$"

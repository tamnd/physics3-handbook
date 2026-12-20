"""M2, Chapter 6, fig:weq-snapshot-history. Two graphs of one harmonic wave y = A cos(omega t - k x).

(a) The snapshot: y against x at t = 0, with the wavelength lambda and the amplitude A marked, and an arrow for the
motion of the shape to +x at v. (b) The history: y against t at the place x = 0, with
the period T marked. The two graphs have the same shape; one repeats in lambda and the other in T.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A cosine wave against x at one time. An arrow labelled v shows that the shape moves to the right. A "
       "double arrow from one crest to the next is the wavelength lambda, and a double arrow "
       "from the middle line down to a trough is the amplitude A. (b) The motion of one point of the string against "
       "time, a cosine. A double arrow from one crest to the next is the period T.")

TWO_PI = 2 * math.pi


@figure("m2-06-snapshot-history", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def snapshot_history(a, b):
    f = ph.Frame(a, (0, 2.25), (-1.3, 1.6), box=(0, 0, 3.4, 1.8))
    f.axes("x", "y", xticks=(), yticks=(), grid=False, over=0.25, xat=0)
    f.curve(lambda x: math.cos(TWO_PI * x), 0, 2.25, color="ink", width=1.5)
    a.arrow(f(1.0, 1.32), f(2.0, 1.32), color="ink", both=True, width=style.CTRL)
    a.label(f(1.5, 1.32), "\\lambda", pos="above")
    ph.dimension(a, f(0.5, 0), f(0.5, -1), offset=0.0)
    a.label(f(0.5, -0.5), "A", pos="right")
    a.arrow(f(0.05, 1.2), f(0.4, 1.2), color="ink")
    a.label(f(0.4, 1.2), "v", pos="right")
    a.caption = "a snapshot"

    g = ph.Frame(b, (0, 2.25), (-1.3, 1.6), box=(0, 0, 3.4, 1.8))
    g.axes("t", "y", xticks=(), yticks=(), grid=False, over=0.25, xat=0)
    g.curve(lambda t: math.cos(TWO_PI * t), 0, 2.25, color="ink", width=1.5)
    b.arrow(g(0.0, 1.32), g(1.0, 1.32), color="ink", both=True, width=style.CTRL)
    b.label(g(0.5, 1.32), "T", pos="above")
    b.caption = "a history"

"""E1, Chapter 12, fig:mxw-cup. (a) The cup on the loop C (radius 1.4, the plates have R = 1): a flat ring from the
radius 1.4 down to s = 0.55 at x = 2.6, a tube of radius s through the left plate, and a disc of radius s in the
middle of the gap. The current spreads out in the plate from the wire. (b) The current of charges through the cup,
I(1 - u^2), and the displacement current through it, I u^2, against u = s/R; their sum is I."""

import math

import numpy as np
from _e1_12 import K, plate, ring

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A wire comes from the left to a capacitor with round plates. A loop C of a radius larger "
       "than the plates goes round the wire. A cup hangs on the loop: a flat ring that narrows to a radius s, a tube "
       "of radius s that passes through the left plate, and a small disc in the gap. Arrows on the left plate show "
       "the current spreading out from the wire. (b) A graph against s over R from 0 to 1: the current of charges "
       "through the cup falls from I to zero as one minus s squared over R squared, the displacement current rises "
       "from zero to I as s squared over R squared, and a dashed line shows that their sum stays at I.")

XC, RC, S = 2.6, 1.4, 0.55
XL, XR, R = 4.0, 4.5, 1.0
XG = 0.5 * (XL + XR + 0.06)


def oval(x, r, n=121):
    t = np.linspace(0, 2 * math.pi, n)
    return np.stack([x + K * r * np.cos(t), r * np.sin(t)], axis=1)


@figure("e1-12-cup", size=(FULL, 2.3), panels=2, ratios=(1.25, 1), share=False, aspect="auto", alt=ALT)
def cup(a, b):
    a.view(-0.2, 5.6, -1.65, 1.75)
    ph.wire(a, [(-0.1, 0), (XL, 0)])
    plate(a, XL, R, +1)
    for t in np.radians(np.arange(0, 360, 45)):
        p0 = (XL + 0.06 + K * 0.25 * math.cos(t), 0.25 * math.sin(t))
        p1 = (XL + 0.06 + K * 0.8 * math.cos(t), 0.8 * math.sin(t))
        a.path([p0, p1], color="accent", width=style.CTRL, arrow="->")
    plate(a, XR, R, -1)
    ph.wire(a, [(XR + 0.06, 0), (5.5, 0)])
    # the cup: a flat ring, a tube and a disc in the gap, seen through
    ring_pts = np.concatenate([oval(XC, RC), oval(XC, S)[::-1]])
    a.path(ring_pts, color=None, fill=tint("accent", 0.7), opacity=0.7)
    ring(a, XC, RC, color="accent", width=style.CURVE)
    ring(a, XC, S, color="accent", width=style.CTRL)
    for y in (S, -S):
        a.segment((XC, y), (XG, y), color="accent", width=style.CTRL)
    a.path(oval(XG, S), color="accent", width=style.CTRL, fill=tint("accent", 0.7), opacity=0.7)
    ph.current(a, (0.0, 0), (1.5, 0), label="I", side=1, length=0.5)
    a.label((XC - K * RC * 0.7, RC * 0.72), "C", pos="above left", color="accent")
    ph.dimension(a, (XG + 0.35, 0), (XG + 0.35, S), "s", offset=0)
    a.label((XL, -R), "R", pos="below")
    a.caption = "a cup of radius $s$"

    f = ph.Frame(b, (0, 1), (0, 1.1), box=(0, 0, 3.0, 2.4))
    f.axes(r"s/R", r"\text{current}/I", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1])
    f.curve(lambda u: 1.0, color="muted", width=style.VECTOR, dash="dashed")
    f.curve(lambda u: 1 - u * u, color="ink")
    b.label(f(0.45, 0.8), r"I(1 - s^2/R^2)", pos="below left")
    f.curve(lambda u: u * u, color="accent", label=r"I s^2/R^2", at=0.8, pos="above left")
    b.label(f(0.5, 1.0), r"\text{sum } I", pos="above", color="mutedtext")
    b.caption = "the two currents"

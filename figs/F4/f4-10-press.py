"""F4, Chapter 10, fig:bsl-press. The drum head of ex:bsl-head-tension pressed at its centre, in a cut through it.

F = 10 N, a = 15 cm, b = 8 mm, d = 2.3 mm, so S = F ln(a/b)/(2 pi d) = 2.03e3 N/m (asserted 2.0e3 to two digits) and
A = F/(2 pi S) = d/ln(a/b) = 0.785 mm. (a) u = -A ln(a/|r|) for b < |r| < a and u = -d under the finger, across the
whole cut from r = -15 to 15 cm, the depth drawn 10 times deeper than it is (the y axis is in mm, the curve at true mm
but the frame is short); the finger is a grey round end over the flat part. (b) The dip d(r) = A ln(a/r) in mm
against r on a log scale from 0.8 to 15 cm: a straight line from 2.3 mm to 0.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

F, A_, B_, D_ = 10.0, 0.15, 0.008, 2.3e-3
S = F * math.log(A_ / B_) / (2 * math.pi * D_)
AMP = D_ / math.log(A_ / B_) * 1000
assert round(S, -2) == 2000 and abs(AMP - 0.785) < 1e-3

ALT = ("(a) A cut through a drum head pressed at its centre: the line is flat at zero at the two rims, 15 "
       "centimetres out, and sinks along a funnel to a flat bottom 2.3 millimetres deep under the finger, drawn "
       "much deeper than it is. (b) The dip against the distance on a log scale: a straight line falling from 2.3 "
       "millimetres at 0.8 centimetres to zero at 15 centimetres.")

R = np.concatenate([np.linspace(-15, -0.8, 400), np.linspace(0.8, 15, 400)])


def dip(r):
    return AMP * math.log(15.0 / max(abs(r), 0.8))


@figure("f4-10-press", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def press(a, b):
    f = ph.Frame(a, (-15, 15), (-2.6, 0.6), box=(0, 0, 3.0, 1.6))
    f.axes("r", "u", "cm", "mm", xticks=[-15, 0, 15], yticks=[-2, 0], grid=False, xat=-2.6, yat=-15)
    a.path([f(-15, 0), f(15, 0)], color="light", width=style.GRID)
    xs = np.concatenate([np.linspace(-15, -0.8, 300), [-0.8, 0.8], np.linspace(0.8, 15, 300)])
    f.curve((xs, [-dip(x) for x in xs]), color="accent")
    a.circle(f(0, -2.3 + 0.55), 0.13, color="muted", width=style.CTRL, fill=tint("ink", 0.85))
    a.label(f(0, -2.3), "2.3\\,\\mathrm{mm}", pos="below right", size="small", gap=3)
    a.caption = "the dip"

    g = ph.Frame(b, (math.log10(0.8), math.log10(15)), (0, 2.6), box=(0, 0, 2.6, 1.6))
    g.axes("r", "d", "cm", "mm", xticks=[0, math.log10(2), math.log10(5), 1],
           xticklabels=["1", "2", "5", "10"], yticks=[0, 1, 2], grid=True)
    lr = np.linspace(math.log10(0.8), math.log10(15), 200)
    g.curve((lr, [dip(10 ** x) for x in lr]), color="accent")
    g.point(math.log10(0.8), 2.3, color="accent", r=1.8)
    g.point(math.log10(15), 0.0, color="accent", r=1.8)
    b.caption = "on a log scale"

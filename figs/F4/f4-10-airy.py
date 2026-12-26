"""F4, Chapter 10, fig:bsl-airy. The Airy pattern of eq:bsl-airy and two points at the Rayleigh limit.

(a) I/I_0 = (2 J_1(v)/v)^2 against v from 0 to 10 (airy() of _f4_10b), in accent, and 50 times it, thin, cut where
it leaves the frame. The dark rings at v = 3.8317 and 7.0156 are dots on the axis; the first bright ring at v = 5.1356
has 0.0175 of the centre (asserted). (b) Two such patterns, dashed, centred at v = 0 and v = 3.8317, the first zero
of J_1 (the Rayleigh limit), and their sum in accent; the sum at the midpoint is 2 I(1.9159) = 0.735 (asserted),
marked with a dot and a tick on the y axis. The moving figure interactive/bsl-airy draws the same curves against the
angle in seconds of arc; at its start (D = 0.10 m, 550 nm, separation 1.22 lambda/D) they match these.
"""

import numpy as np
from _f4_10 import zero
from _f4_10b import airy

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

J1 = zero(1, 1)
V = np.linspace(0, 10, 1001)
I50 = 50 * airy(V)
DIP = 2 * airy(J1 / 2)
assert abs(airy(5.1356) - 0.0175) < 1e-4 and abs(DIP - 0.735) < 1e-3 and abs(airy(zero(1, 2))) < 1e-12
W = np.linspace(-5, 9, 1401)

ALT = ("(a) A curve that falls from 1 at v = 0 to zero near v = 3.8, and a thin copy 50 times higher that shows two "
       "faint rings beyond, the first with its top near 0.9 on that scale, near v = 5.1. Dots mark the dark rings at "
       "3.83 and 7.02. (b) Two dashed bumps of the same shape, the second centred where the first has its first "
       "zero, and their sum, which has two peaks of height 1 and a dip to 0.735 between them, marked by a dot.")


def pieces(xs, ys, top):
    out, cur = [], []
    for x, y in zip(xs, ys, strict=True):
        if y <= top:
            cur.append((x, y))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [p for p in out if len(p) > 1]


@figure("f4-10-airy", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def airy_fig(a, b):
    f = ph.Frame(a, (0, 10), (0, 1.1), box=(0, 0, 2.5, 1.6))
    f.axes("v", "I/I_0", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1], grid=True)
    for p in pieces(V, I50, 1.1):
        xs, ys = zip(*p, strict=True)
        f.curve((xs, ys), color="ink", width=style.CTRL)
    f.curve((V, airy(V)), color="accent")
    for z in (J1, zero(1, 2)):
        f.point(z, 0.0, color="accent", r=1.5)
    a.label(f(5.1356, 50 * airy(5.1356)), "\\times 50", pos="above", size="small", gap=2)
    a.caption = "the pattern"

    g = ph.Frame(b, (-5, 9), (0, 1.1), box=(0, 0, 2.5, 1.6))
    g.axes("v", "I/I_0", "", "", xticks=[-4, 0, 4, 8], yticks=[0, 0.5, 0.735, 1], grid=True)
    g.curve((W, airy(W)), color="ink", width=style.CTRL, dash="dashed")
    g.curve((W, airy(W - J1)), color="ink", width=style.CTRL, dash="dashed")
    g.curve((W, airy(W) + airy(W - J1)), color="accent")
    g.point(J1 / 2, DIP, color="accent", r=1.6)
    b.caption = "two points"

"""F1, Chapter 12, fig:san-range. The range of a projectile on level ground, in units of v^2/g, against the angle of
launch: sin 2 theta (eq:san-range, in the accent), the formula sin theta of the student (dashed), which is not zero
at 90 degrees, and sin theta cos theta (dotted), which passes the limits and the symmetry and is too small by 2. The
two dots at 30 and 60 degrees show the symmetry theta <-> 90 - theta.
"""

import math

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame

ALT = ("A graph of the range in units of v squared over g, from 0 to 1.1 up, against the angle of launch from 0 "
       "to 90 degrees across. The curve sin 2 theta in the accent rises from 0, reaches 1 at 45 degrees and falls"
       " back to 0 at 90 degrees. Two dots on it at 30 and 60 degrees are at the same height, 0.87, joined by a "
       "thin line. A dashed curve, sin theta, rises all the way to 1 at 90 degrees. A dotted curve, sin theta cos"
       " theta, has the same shape as the accent curve but half its height, with its top at 0.5 at 45 degrees.")


def samples(fn, n=91):
    return [(90 * i / (n - 1), fn(math.radians(90 * i / (n - 1)))) for i in range(n)]


@figure("f1-12-range", size=(WIDE, 2.6), alt=ALT)
def range_(c):
    f = Frame(c, (0.0, 90.0), (0.0, 1.1), (0.45, 0.4, 3.75, 2.3))
    f.axes(xlabel=r"$\theta$ (degrees)", ylabel=r"$R/(v^{2}/g)$", xticks=[0, 15, 30, 45, 60, 75, 90],
           yticks=[0, 0.5, 1.0], yticklabels=["0", "0.5", "1"], grid=False)
    c.curve([f(x, y) for x, y in samples(lambda t: math.sin(2 * t))])
    c.path([f(x, y) for x, y in samples(math.sin)], color="ink", width=style.VECTOR, dash="dashed")
    c.path([f(x, y) for x, y in samples(lambda t: math.sin(t) * math.cos(t))], color="ink", width=style.VECTOR,
           dash="dotted")
    y30 = math.sin(math.radians(60))
    c.path([f(30, y30), f(60, y30)], color="muted", width=style.CONSTR)
    f.mark(30, y30, color="accent", r=2.2)
    f.mark(60, y30, color="accent", r=2.2)
    c.label(f(45, 1.0), r"\sin 2\theta", pos="above", color="accent", gap=3)
    c.label(f(80, math.sin(math.radians(80))), r"\sin\theta", pos="above left", gap=3)
    c.label(f(45, 0.5), r"\sin\theta\cos\theta", pos="below", gap=3)

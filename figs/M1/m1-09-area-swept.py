"""M1, Chapter 9, fig:area-swept. In a short time dt the line from O to a particle sweeps a thin triangle with the
sides r and v dt; its area is |r x v| dt / 2 = (L / 2m) dt."""

import math

from phb.figlib import WIDE, figure, style


def path(t):
    """A curved path round O: an ellipse with O near a focus."""
    return (2.6 * math.cos(t) - 1.2, 1.5 * math.sin(t))


T0, DT = 0.75, 0.32
P, Q = path(T0), path(T0 + DT)

ALT = ("A curved path passes round a point O. An arrow r goes from O to the particle on the path, and a short arrow "
       "v dt goes along the path to a nearby point. The thin triangle between O, the particle and the nearby point "
       "is shaded and labelled dA.")


@figure("m1-09-area-swept", size=(WIDE, 2.2), alt=ALT)
def swept(c):
    o = (0.0, 0.0)
    c.curve([path(-0.6 + 2.6 * k / 120) for k in range(121)], color="muted", width=style.CTRL)
    c.region([o, P, Q], color="accent", k=0.65)
    c.arrow(o, P, label=r"\mathbf{r}", pos="below right", at=0.55)
    c.arrow(P, Q, color="accent", width=style.CURVE, label=r"\mathbf{v}\,\mathrm{d}t", pos="above right")
    c.segment(o, Q, color="muted", width=style.CONSTR, dash="dashed")
    c.label(((P[0] + Q[0]) / 3 + 0.05, (P[1] + Q[1]) / 3), r"\mathrm{d}A", pos="left")
    c.point(P, r=2.4)
    c.point(o, "O", pos="below")

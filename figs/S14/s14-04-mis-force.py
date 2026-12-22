"""S14, Chapter 4, fig:ffa-mis-force. A ball thrown straight up, at five places: two on the way up, the top and two on
the way down. The places are spread to the right so that they do not overlap (a drawing).

The heights are those of a throw with the top at 1.6 units: y = 1.6 - (t - 2)^2 / 4 for t = 0.6, 1.3, 2, 2.7, 3.4, so
the velocities are -(t - 2)/2: +0.7, +0.35, 0, -0.35, -0.7. (a) The wrong idea: a "force of the throw" (dashed, it is
not a real force) points up and gets shorter on the way up, and is gone at the top; the weight is the same throughout.
(b) What the motion shows: the weight only, the same at every place, and the velocity as an open arrow.
"""

from _s14_02a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

TS = [0.6, 1.3, 2.0, 2.7, 3.4]
XS = [0.0, 0.75, 1.5, 2.25, 3.0]
R = 0.1
W = 0.45                     # the length of the weight arrow


def y_of(t):
    return 1.6 - (t - 2.0) ** 2 / 4


def v_of(t):
    return -(t - 2.0) / 2


THROW = [0.95, 0.6, 0.0, 0.0, 0.0]

ALT = ("Two drawings of a ball at five places of a throw straight up, spread from left to right: low and going up, "
       "higher and going up, at the top, lower and coming down, low and coming down. (a) The wrong idea: at the "
       "first two places a dashed arrow marked force of the throw points up, long and then shorter, and at the top "
       "and after it there is none. A weight arrow of the same length points down at every place. (b) What the "
       "motion shows: only the weight arrow, the same at every place, and an open velocity arrow beside the ball "
       "that points up and gets shorter, is absent at the top, and then points down and gets longer.")


def balls(c):
    ph.ground(c, -0.4, 3.4, y=0.0)
    for t, x in zip(TS, XS):
        ph.ball(c, (x, y_of(t)), r=R, fill="muted", k=0.6)


@figure("s14-04-mis-force", size=(4.6, 2.5), panels=2, alt=ALT)
def mis_force(a, b):
    balls(a)
    for t, x, up in zip(TS, XS, THROW):
        y = y_of(t)
        ph.force(a, (x, y), (0, -W), kind="weight")
        if up > 0:
            ph.force(a, (x, y), (0, up), color="ink", dash="dashed")
    a.text((XS[0] - 0.05, y_of(TS[0]) + THROW[0] + 0.05), "force of the throw?", pos="above right", gap=1)
    a.label((XS[4], y_of(TS[4]) - W), r"F_g", pos="right", gap=3, color="series1")
    balls(b)
    for t, x in zip(TS, XS):
        y = y_of(t)
        ph.force(b, (x, y), (0, -W), kind="weight")
        v = v_of(t)
        if abs(v) > 1e-9:
            open_arrow(b, (x + 0.2, y), (x + 0.2, y + 1.1 * v), color="ink", w=0.035, head=0.12)
    b.label((XS[0], y_of(TS[0]) - W), r"F_g", pos="left", gap=3, color="series1")
    b.label((XS[0] + 0.2, y_of(TS[0]) + 1.1 * v_of(TS[0])), r"\mathbf{v}", pos="right", gap=3)
    b.text((XS[2], y_of(TS[2]) + R), "top", pos="above", gap=3)

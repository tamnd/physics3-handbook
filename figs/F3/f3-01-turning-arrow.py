"""F3, Chapter 1, fig:vec-turning-arrow. An oscillation as the shadow of a turning arrow (@eq:vec-turning-arrow).

The arrow A e^{i(omega t - phi)} is drawn with phi = 40 degrees at the time t1 with omega t1 = 160 degrees, so at the
angle omega t1 - phi = 120 degrees; its shadow is x(t1) = A cos 120 = -A/2 (asserted). The dashed arrow is
x~ = A e^{-i phi}, the arrow at t = 0. In (b) the cosine A cos(omega t - phi) has its first crest at omega t = phi,
and the dot at omega t1 is the shadow of (a). The time axis of (b) is in units of 1/omega.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHI = math.radians(40)
U1 = math.radians(160)                      # omega t1
P1 = (math.cos(U1 - PHI), math.sin(U1 - PHI))
P0 = (math.cos(PHI), -math.sin(PHI))
assert abs(P1[0] + 0.5) < 1e-12


def x(u):
    return math.cos(u - PHI)


assert max(range(3600), key=lambda k: x(k * math.pi / 3600)) == 800   # the first crest, at omega t = phi

ALT = ("(a) The complex plane with the real axis Re and the imaginary axis Im, and a dashed circle of radius A about "
       "the origin. A dashed arrow x tilde points below the real axis at the angle minus phi; it is the arrow at t = "
       "0. A solid arrow of the same length points up to the left, at the angle omega t minus phi, with a dot at its "
       "tip. A curved arrow outside the circle shows the turn counterclockwise at the rate omega. A dashed line drops "
       "from the tip to the real axis, where a second dot marks the shadow, x of t, left of the origin. (b) A graph "
       "of x against t from 0 to beyond 2 pi over omega: a cosine between minus A and A, with its first crest at t "
       "= phi over omega, marked on the axis, and a dot on the curve at the time of (a), at minus half the "
       "height of the crest.")


@figure("f3-01-turning-arrow", size=(FULL, 2.4), panels=2, ratios=(1, 1.5), share=False, alt=ALT)
def turning(a, b):
    a.path([(-1.35, 0), (1.45, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, -1.3), (0, 1.4)], color="ink", width=style.AXIS, arrow="->")
    a.label((1.45, 0), "\\operatorname{Re}", pos="right")
    a.label((0, 1.4), "\\operatorname{Im}", pos="right")
    a.circle((0, 0), 1.0, color="muted", width=style.CONSTR, dash="dashed")
    a.arrow((0, 0), P0, color="ink", width=style.VECTOR, dash="dashed")
    a.label(P0, "\\tilde{x}", pos="below right")
    a.angle((0, 0), P0, (1, 0), label="\\varphi", r=20)
    a.arrow((0, 0), P1, color="accent", width=style.CURVE, label="A", at=0.55, pos="above right")
    a.point(P1, color="accent", r=2.2)
    a.angle((0, 0), (1, 0), P1, r=20)
    a.label((0.45 * math.cos(math.radians(55)), 0.45 * math.sin(math.radians(55))), "\\omega t - \\varphi",
            pos="right", gap=1.5)
    a.arc((0, 0), 1.16, 22, 62, color="ink", width=style.CTRL, arrow="->")
    a.label((1.16 * math.cos(math.radians(42)), 1.16 * math.sin(math.radians(42))), "\\omega", pos="above right",
            gap=2)
    a.segment(P1, (P1[0], 0), color="muted", width=style.CTRL, dash="dashed")
    a.point((P1[0], 0), color="accent", r=2.2)
    a.label((P1[0], 0), "x(t)", pos="below", gap=4)
    a.caption = "the turning arrow"

    tau = 2 * math.pi
    f = ph.Frame(b, (0, tau + 1.0), (-1.25, 1.25), box=(0, 0, 4.2, 2.4))
    f.axes("t", "x", xticks=[0, PHI, math.pi, tau],
           xticklabels=["", "\\varphi/\\omega", "\\pi/\\omega", "2\\pi/\\omega"], yticks=[-1, 0, 1],
           yticklabels=["-A", "", "A"], xat=0, grid=False)
    f.curve(x, 0, tau + 1.0, color="accent")
    b.segment(f(PHI, 0), f(PHI, 1), color="muted", width=style.CTRL, dash="dashed")
    f.point(U1, x(U1), color="accent", r=2.2)
    b.segment(f(U1, 0), f(U1, x(U1)), color="muted", width=style.CTRL, dash="dashed")
    b.label(f(PHI + 2.4, 1.0), "A\\cos(\\omega t - \\varphi)", pos="above right", color="accent", gap=1)
    b.caption = "the shadow against time"

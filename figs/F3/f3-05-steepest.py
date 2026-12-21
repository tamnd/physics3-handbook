"""F3, Chapter 5, fig:grd-steepest. The gradient at a point, the contour lines near it, and a step at an angle.

A field f that falls off with the distance from a point C above P, f = -|r - C|, so that its contour lines near P are
arcs and its gradient at P points up, toward C, with the length 1. The contour line through P is solid and the next
lines, at f_P - 0.5 and f_P + 0.5, are dashed. A step dr at theta = 50 degrees to grad f, its projection
ds cos(theta) on the gradient, and the step along the contour line, at 90 degrees, which does not change f.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

C = np.array([0.0, 4.0])                       # the point that the field rises toward
P = np.array([0.0, 0.0])
THETA = 50.0                                   # degrees, the angle of the step to the gradient
DS = 1.0                                       # the length of the step in the drawing
G = 1.15                                       # the length of the arrow of grad f in the drawing
U = np.array([math.sin(math.radians(THETA)), math.cos(math.radians(THETA))])   # the step, at THETA from +y
TIP = P + DS * U
FOOT = np.array([0.0, TIP[1]])                 # the foot of the step on the line of the gradient
assert abs(FOOT[1] - DS * math.cos(math.radians(THETA))) < 1e-12

ALT = ("A point P with an arrow grad f pointing straight up from it. A solid curve through P, bending gently down at "
       "both ends, is the contour line through P; dashed curves of the same shape above and below it are the next "
       "contour lines. A second arrow d r leaves P up and to the right, at the angle theta to grad f. A dashed line "
       "from its tip meets the arrow grad f at the height d s cos theta. A third short arrow leaves P to the left "
       "along the contour line, with a right angle mark between it and grad f, and the label d f = 0.")


def arc(r, a0, a1, n=80):
    """The arc of radius r about C, between the angles a0 and a1 (degrees, from -y)."""
    t = np.radians(np.linspace(a0, a1, n))
    return np.column_stack([C[0] + r * np.sin(t), C[1] - r * np.cos(t)])


@figure("f3-05-steepest", size=(WIDE, 2.0), alt=ALT)
def steepest(c):
    c.view(-2.3, 2.3, -0.75, 1.55)
    r0 = float(np.hypot(*(P - C)))
    for r, dash, lab in ((r0 + 0.5, "dashed", r"f_P - \Delta f"), (r0, "solid", r"f_P"),
                         (r0 - 0.5, "dashed", r"f_P + \Delta f")):
        pts = arc(r, -40, 40)
        c.path(pts, color="ink" if dash == "solid" else "muted", width=style.VECTOR if dash == "solid" else style.CTRL,
               dash=dash)
        a = math.radians(-31.0)
        c.label((C[0] + r * math.sin(a), C[1] - r * math.cos(a)), lab, pos="center", size="footnotesize",
                color="ink" if dash == "solid" else "mutedtext", halo=True)
    c.helper(TIP, FOOT)
    c.path([P, P + (0, G)], color="accent", width=style.CURVE, arrow="->")
    c.label(P + (0, G), r"\nabla f", pos="above", color="accent")
    c.arrow(P, TIP, width=style.VECTOR)
    c.label(TIP, r"\mathrm{d}\mathbf{r}", pos="right")
    c.angle(P, TIP, P + (0, 1), label=r"\theta", r=22)
    c.label(FOOT, r"\mathrm{d}s\cos\theta", pos="left", size="footnotesize")
    c.tick(FOOT, (1, 0), length=4)
    t = arc(r0, 0, -14)
    c.path([P, t[-1]], color="ink", width=style.VECTOR, arrow="->")
    c.right_angle(P, t[-1], P + (0, 1))
    c.label(t[-1], r"\mathrm{d}f = 0", pos="below", size="footnotesize")
    c.point(P, r"\mathrm{P}", pos="below right")

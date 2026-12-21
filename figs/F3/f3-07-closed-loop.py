"""F3, Chapter 7, fig:lsi-closed-loop. A closed loop in a field with a potential: the work comes back to zero.

The loop is the circle of radius 0.6 round (1, 1), run anticlockwise from S = (1.6, 1), in F = (2xy, x^2), the
gradient of phi = x^2 y. (a) The arrows of F (0.18 |F|, cut at 0.3) and the loop: where F . dl > 0 it is solid (accent),
where F . dl < 0 dashed. (b) The running work W(t) = phi(r(t)) - phi(S) against the angle t of the point on the circle:
it rises to a maximum of 0.44, falls to a minimum of -2.41, and is 0 again at t = 2 pi (asserted, with the running
integral of the quadrature).
"""

import math

import numpy as np
from _f3_05 import arrow_grid
from _f3_07 import f_grad, line_integral, phi

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C, R = (1.0, 1.0), 0.6


def path(t):
    return np.array([C[0] + R * math.cos(t), C[1] + R * math.sin(t)])


def dpath(t):
    return np.array([-R * math.sin(t), R * math.cos(t)])


TS = np.linspace(0, 2 * math.pi, 361)
RUN = np.array([phi(*path(t)) - phi(*path(0)) for t in TS])
assert abs(line_integral(f_grad, path, dpath, 0, 2 * math.pi)) < 1e-12
assert abs(line_integral(f_grad, path, dpath, 0, 1.3) - (phi(*path(1.3)) - phi(*path(0)))) < 1e-12
assert round(RUN.max(), 2) == 0.44 and round(RUN.min(), 2) == -2.41
SIGN = np.array([float(np.dot(f_grad(*path(t)), dpath(t))) for t in TS])

ALT = ("(a) Arrows of a field that grow and turn upward toward the upper right, and a circle in the middle of them, "
       "run anticlockwise from the point S on its right side. On the part where the arrows go along with the path "
       "the circle is drawn solid, and on the part where they go against it, dashed. (b) A graph of the work so far "
       "against the angle round the circle, from 0 to 2 pi. It rises a little, to about 0.4, falls to about "
       "minus 2.4, and comes back to exactly zero at 2 pi.")


@figure("f3-07-closed-loop", size=(FULL, 2.4), panels=2, ratios=(0.9, 1.1), share=False, alt=ALT)
def closed_loop(a, b):
    a.view(0.1, 2.0, 0.1, 2.0)
    arrow_grid(a, f_grad, np.arange(0.25, 1.91, 0.33), np.arange(0.25, 1.91, 0.33), scale=0.18, cap=0.3,
               least=0.05, color="muted", skip=lambda x, y: abs(math.hypot(x - 1, y - 1) - R) < 0.1)
    k0 = 0
    for k in range(1, len(TS)):
        if k == len(TS) - 1 or (SIGN[k] > 0) != (SIGN[k0] > 0):
            pts = [path(t) for t in TS[k0:k + 1]]
            a.path(pts, color="accent" if SIGN[k0] > 0 else "ink", width=style.CURVE,
                   dash="solid" if SIGN[k0] > 0 else "dashed")
            k0 = k
    a.path([path(0.75), path(0.8)], color="accent", width=style.CURVE, arrow="->")
    a.point(path(0), "S", pos="right")
    a.caption = "the loop in the field"

    f = ph.Frame(b, (0, 2 * math.pi), (-2.6, 0.8), box=(0, 0, 2.8, 2.0))
    f.axes("t", "W", xticks=[0, math.pi, 2 * math.pi], xticklabels=["0", r"\pi", r"2\pi"],
           yticks=[-2, -1, 0])
    b.path([f(0, 0), f(2 * math.pi, 0)], color="muted", width=style.CONSTR)
    f.curve((TS, RUN), color="accent", width=style.CURVE)
    f.point(2 * math.pi, 0.0, color="accent")
    b.caption = "the work so far"

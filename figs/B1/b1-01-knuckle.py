"""B1, Chapter 1, fig:kck-knuckle. A model of the knuckleball, seen from above: the sideways shift y of a football
with no spin under a side force that changes its sign along the path, F = (1/2) rho A v^2 C sin(2 pi x/lambda + phi),
with the zigzag length lambda = 13.5 m of Texier et al. (2016) for a football, a constant speed, and the amplitude
C = 0.06 chosen so that the shift after 30 m is near one diameter of the ball, the size that Texier et al. found in
their model of a football. The four curves are four phases phi; a real knuckleball has a force that changes at random.
The asserts check the size of the shifts."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, RHO, area  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, _, _ = BALLS["football"]
LAM, C, X1, N = 13.5, 0.06, 30.0, 600
K = RHO * area(D) / (2 * M) * C          # y'' = K sin(2 pi x/lambda + phi), per metre
PHASES = [(0.0, "series1"), (0.5 * math.pi, "series2"), (math.pi, "series3"), (1.5 * math.pi, "series4")]


def shift(phi):
    """y(x) with y = 0 and dy/dx = 0 at x = 0, by integrating y'' twice."""
    q = 2 * math.pi / LAM
    return [(x, 100 * K * (-math.sin(q * x + phi) / q ** 2 + x * math.cos(phi) / q + math.sin(phi) / q ** 2))
            for x in [X1 * k / N for k in range(N + 1)]]


CURVES = {phi: shift(phi) for phi, _ in PHASES}
YMAX = max(abs(y) for pts in CURVES.values() for _, y in pts)
assert 15 < YMAX < 30, YMAX                         # centimetres: about one diameter, 22 cm

ALT = ("A graph of the sideways shift in centimetres, from minus 30 to 30, against the distance along the kick in "
       "metres, from 0 to 30. Four wavy curves start at zero. Each one bends back and forth with a wavelength of "
       "about 13.5 metres while it drifts to one side or the other, and they end between about minus 25 and 25 "
       "centimetres. Vertical lines mark 13.5 and 27 metres.")


@figure("b1-01-knuckle", size=(4.4, 2.4), aspect="auto", alt=ALT)
def knuckle(c):
    ph.plot_frame(c, 0, X1, -30, 30, x="x", xunit="m", y="y", yunit="cm", xticks=[0, 10, 20, 30],
                  yticks=[-30, -20, -10, 0, 10, 20, 30])
    for x in (LAM, 2 * LAM):
        c.segment((x, -30), (x, 30), color="muted", width=0.5, dash="dashed")
    c.text((LAM, 30), r"$\lambda$", pos="above")
    c.text((2 * LAM, 30), r"$2\lambda$", pos="above")
    for phi, col in PHASES:
        c.curve(CURVES[phi], color=col)

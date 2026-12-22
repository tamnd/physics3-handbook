"""Q1, Chapter 1, fig:cri-three-rays. A magnetic field into the page separates the rays from a radioactive sample
in a lead block. With v up and B into the page, q v x B points left for a positive charge: alpha bends a little to
the left, beta strongly to the right, gamma goes straight. A sketch: real alpha rays bend far less."""

import math

import numpy as np

from phb.figlib import figure, style

ALT = ("A sketch of a lead block with a narrow hole and a radioactive sample at the bottom. Rays come up out of "
       "the hole into a magnetic field drawn as crosses, pointing into the page. One beam bends a little to the "
       "left, labelled alpha, positive. One beam bends strongly to the right, labelled beta, negative. One beam "
       "goes straight up, labelled gamma, no charge.")

TOP = 1.0
R_ALPHA, R_BETA = 6.0, 1.0

# The force on a positive charge moving up (+y) in a field into the page (-z) points to -x (left).
assert np.cross([0, 1, 0], [0, 0, -1])[0] < 0


def arc(xc, r, a0, a1, n=60):
    return [(xc + r * math.cos(a), TOP + r * math.sin(a)) for a in np.linspace(a0, a1, n)]


@figure("q1-01-three-rays", size=(3.1, 2.6), alt=ALT)
def rays(c):
    for x in np.arange(-1.6, 2.01, 0.4):
        for y in np.arange(1.3, 3.01, 0.4):
            c.label((x, y), r"\times", pos="center", color="muted", gap=0)
    c.polygon([(-0.6, 0.0), (-0.07, 0.0), (-0.07, TOP), (-0.6, TOP)], fill="muted!40", color="ink",
              width=style.CTRL)
    c.polygon([(0.07, 0.0), (0.6, 0.0), (0.6, TOP), (0.07, TOP)], fill="muted!40", color="ink", width=style.CTRL)
    c.polygon([(-0.07, 0.0), (0.07, 0.0), (0.07, 0.3), (-0.07, 0.3)], fill="muted!40", color="ink",
              width=style.CTRL)
    c.point((0.0, 0.38), color="ink", r=2.4)
    c.text((-0.6, 0.5), "lead", pos="left")
    a = arc(-R_ALPHA, R_ALPHA, 0.0, math.asin(2.0 / R_ALPHA))
    c.path(a, color="series1", width=style.CURVE)
    c.arrow(a[-2], a[-1], color="series1", width=style.CURVE)
    c.label(a[-1], r"$\alpha$, positive", pos="above left", color="series1")
    b = arc(R_BETA, R_BETA, math.pi, math.radians(25))
    c.path(b, color="series2", width=style.CURVE)
    c.arrow(b[-2], b[-1], color="series2", width=style.CURVE)
    c.label(b[-1], r"$\beta$, negative", pos="right", color="series2")
    c.arrow((0.0, TOP), (0.0, 3.0), color="series3", width=style.CURVE)
    c.label((0.0, 3.0), r"$\gamma$, no charge", pos="above right", color="series3")
    c.label((2.2, 0.6), r"$\mathbf{B}$ into the page", pos="left", color="muted")

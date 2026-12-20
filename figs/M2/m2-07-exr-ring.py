"""M2, Chapter 7, fig:trw-exr-ring, for exr:trw-ring-mass.

A string along x < 0 ends at a ring of mass m that slides on a smooth vertical pole at x = 0. The string pulls the ring
along the string, with the tension F_T; its part across the pole, -F_T dy/dx, is the only force on the ring along y.
The string is drawn with a small slope at the ring so that the pull has a part along y.
"""

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("A vertical pole on the right with a small ring on it. A string comes from the left, rising gently, and ends "
       "at the ring. An arrow at the ring points back along the string, down and to the left, marked F T. The ring "
       "is marked m, the string Z, and the axes x and y are drawn at the lower left.")


@figure("m2-07-exr-ring", size=(FULL * 0.6, 2.0), alt=ALT)
def ring(c):
    c.view(-2.3, 0.75, -0.75, 1.15)
    c.segment((0, -0.7), (0, 1.1), color="muted", width=3.0)
    xs = np.linspace(-2.2, 0, 200)
    ys = 0.1 + 0.3 * ((xs + 2.2) / 2.2) ** 1.5
    c.path(list(zip(xs, ys)), color="ink", width=1.0)
    yr = float(ys[-1])
    c.path([(-0.06, yr - 0.09), (0.06, yr - 0.09), (0.06, yr + 0.09), (-0.06, yr + 0.09)], closed=True,
           color="ink", width=style.VECTOR, fill="white")
    c.label((0.06, yr), "m", pos="right", gap=4)
    d = np.array([xs[-20] - xs[-1], ys[-20] - ys[-1]])
    d = 0.8 * d / np.linalg.norm(d)
    c.arrow((0, yr), (d[0], yr + d[1]), color="accent", label="F_\\mathrm{T}", pos="below")
    c.label((-1.6, float(ys[40])), "Z", pos="above", gap=3)
    c.text((0, 1.1), "smooth pole", pos="above", gap=2)
    c.arrow((-2.2, -0.6), (-1.8, -0.6), width=style.CTRL, label="x", pos="right")
    c.arrow((-2.2, -0.6), (-2.2, -0.2), width=style.CTRL, label="y", pos="above")

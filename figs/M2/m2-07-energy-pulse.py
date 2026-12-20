"""M2, Chapter 7, fig:trw-energy-pulse. The energy of a pulse moves with the pulse.

A pulse y = f(x - vt) of Gaussian shape at four times (ink), and under each, on its own base line, the energy per length u = u_K + u_U =
F_T f'^2 (eq:trw-energy-equal), shaded. The energy sits on the two sides of the bump, where the string is tilted
and moving; it is zero at the top of the bump and far from it. It moves at the speed v and keeps its shape, so the
power that crosses a point is v u (eq:trw-power-u).
"""

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Four rows, time growing downward. In each row a bump on a string, and under it, on a separate base line, a shaded area that shows the "
       "energy per length: two humps, one on each side of the bump, and nothing under its top. From row to row the "
       "bump and the two humps of energy move to the right together by the same distance.")

H, W, ROW, STEP = 0.32, 0.4, 0.82, 1.0


@figure("m2-07-energy-pulse", size=(FULL, 3.2), alt=ALT)
def energy_pulse(c):
    xs = np.linspace(-0.4, 5.0, 600)
    for i in range(4):
        y0 = -i * ROW
        x0 = 0.8 + STEP * i
        s = (xs - x0) / W
        y = H * np.exp(-s ** 2)
        u = (2 * s * np.exp(-s ** 2)) ** 2 / (4 * 0.5 * np.exp(-1))      # largest value 1
        c.path(list(zip(xs, y0 + y)), color="ink", width=1.4)
        base = y0 - 0.34
        c.segment((xs[0], base), (xs[-1], base), color="muted", width=style.CONSTR)
        pts = [(x, base + 0.24 * v) for x, v in zip(xs, u)]
        c.region([(xs[0], base)] + pts + [(xs[-1], base)], color="series1")
        c.path(pts, color="series1", width=0.6)
        c.label((-0.5, y0), "t_{%d}" % (i + 1), pos="left")
    c.text((0.8, 0.40), "string", pos="above")
    c.label((0.8 + STEP * 3 + 0.55, -3 * ROW - 0.2), "u", pos="right", color="series1")
    for i in range(3):
        c.segment((0.8 + STEP * i, -i * ROW + 0.36), (0.8 + STEP * i, -i * ROW - 0.34), color="muted",
                  width=style.CONSTR, dash="dotted")

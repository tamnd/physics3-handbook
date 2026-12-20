"""M2, Chapter 7, fig:trw-exr-middle, for exr:trw-middle.

A long light string (mu) with a heavy piece (9 mu) of length L = 0.50 m in its middle, under one tension, and a short
pulse that comes from the left. A sketch, not to scale in height.
"""

import numpy as np

from phb.figlib import FULL, figure, style

L = 0.5

ALT = ("A long thin string with a short thick piece of length L in its middle. The thin parts are marked mu and "
       "the thick piece 9 mu. On the thin string at the left an upward pulse moves to the right, toward the thick "
       "piece.")


@figure("m2-07-exr-middle", size=(FULL, 1.3), alt=ALT)
def middle(c):
    c.view(-2.1, 2.1, -0.35, 0.5)
    xs = np.linspace(-2.0, 0, 300)
    c.path([(x, 0.3 * np.exp(-((x + 1.2) / 0.12) ** 2)) for x in xs], color="ink", width=1.0)
    c.segment((0, 0), (L, 0), color="ink", width=2.6)
    c.segment((L, 0), (2.0, 0), color="ink", width=1.0)
    c.point((0, 0), r=1.8, color="ink")
    c.point((L, 0), r=1.8, color="ink")
    c.arrow((-1.0, 0.3), (-0.6, 0.3))
    c.label((-0.4, 0), "\\mu", pos="above", gap=3)
    c.label((1.3, 0), "\\mu", pos="above", gap=3)
    c.label((L / 2, 0), "9\\mu", pos="above", gap=4)
    c.segment((0, -0.15), (L, -0.15), color="ink", width=style.CTRL, arrow="<->")
    c.label((L / 2, -0.15), "L", pos="below", gap=2)

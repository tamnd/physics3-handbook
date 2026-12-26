"""Q2, Chapter 1, fig:wfn-plane-wave. The real part of a wave train cos(kx) e^(-(x/L)^2) with its envelope, and of the
plane wave with the same k and the height of the middle of the train, at t = 0. Lengths in units of the wavelength.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("Two waves one above the other along x. The upper one is a wave train of about fifteen crests that swells "
       "from nothing to its full height in the middle and dies away again, between two dashed envelope curves. The "
       "lower one has the same wavelength and the same height everywhere and runs on past both edges, between two "
       "dashed level lines.")


def env(x):
    return math.exp(-(x / 5.5) ** 2)


@figure("q2-01-plane-wave", size=(WIDE, 2.5), alt=ALT)
def plane_wave(c):
    for y, e, name in ((3.1, env, "(a)"), (0, lambda x: 1.0, "(b)")):
        g = ph.Frame(c, (-12, 12), (-1, 1), box=(0, y, 9.0, y + 2.0))
        c.arrow(g(-12, 0), g(12, 0) + (0.35, 0), color="ink", width=style.AXIS)
        c.label(g(12, 0) + (0.35, 0), "x", pos="right")
        g.curve(lambda x, e=e: e(x) * math.cos(2 * math.pi * x), n=1200, color="accent", width=style.VECTOR)
        for s in (1, -1):
            g.curve(lambda x, e=e, s=s: s * e(x), color="ink", dash="dashed", width=style.CTRL)
        c.label(g(-12, 0), name, pos="left", math=False, gap=4)
        c.label(g(12, 1), r"\mathrm{Re}\,\Psi", pos="above left", color="accent", gap=2)

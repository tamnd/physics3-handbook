"""Q2, Chapter 11, fig:ptb-inner-field. The magnetic field that the electron feels: seen from the proton, seen from the electron, and the two settings of the spin.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

A, B = 1.7, 0.55
ALT = ("Picture a: a proton in the middle of a flat ellipse, an electron on it with an arrow to the right for its velocity, and an arrow L upwards from the middle. "
       "Picture b: the electron in the middle, the proton on the ellipse with an arrow to the right, and a red arrow B upwards "
       "from the middle. Picture c: two electrons, each beside a red arrow B upwards. The black arrow of the spin points up at the higher one and down "
       "at the lower one.")


def ring(t):
    return A * math.cos(math.radians(t)), B * math.sin(math.radians(t))


assert near(ring(-90)[1], -B, 1e-12) and ring(-89)[0] > 0  # in front the motion goes to the right: the turn is against the clock from above


@figure("q2-11-inner-field", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def inner(a, b, c):
    for p, mid, out, name in ((a, "p", "e", "from the proton"), (b, "e", "p", "from the electron")):
        p.path([ring(t) for t in range(0, 181, 5)], color="muted", width=style.CTRL)
        p.path([ring(t) for t in range(180, 361, 5)], color="ink", width=style.AXIS)
        q = ring(-110)
        p.arrow(q, (q[0] + 1.15, q[1] - 0.06), color="ink", width=style.VECTOR)
        for at, who in (((0, 0), mid), (q, out)):
            p.circle(at, 0.24, color="ink", width=style.AXIS, fill="white" if who == "e" else "ink!22", layer=3)
            p.label(at, r"\mathrm{e}" if who == "e" else r"\mathrm{p}", pos="center")
        up, color = (r"\mathbf{L}", "ink") if p is a else (r"\mathbf{B}", "accent")
        p.arrow((0, 0.26), (0, 1.75), color=color, width=style.CURVE)
        p.label((0, 1.6), up, pos="right", color=color, gap=5)
        p.caption = name
    for x, s, word in ((-1.0, 1, "higher"), (1.0, -1, "lower")):
        c.arrow((x + 0.55, -0.6), (x + 0.55, 1.2), color="accent", width=style.CURVE)
        c.arrow((x - 0.1, 0.3 - 0.8 * s), (x - 0.1, 0.3 + 0.85 * s), color="ink", width=style.CURVE)
        c.circle((x - 0.1, 0.3), 0.24, color="ink", width=style.AXIS, fill="white", layer=3)
        c.label((x - 0.1, 0.3), r"\mathrm{e}", pos="center")
        c.label((x + 0.55, 1.2), r"\mathbf{B}", pos="above", color="accent", gap=3)
        c.text((x + 0.2, -0.95), word, pos="below", gap=2)
    c.caption = "two settings of the spin"
    for p in (a, b, c):
        p.view(-2.0, 2.0, -1.45, 2.0)

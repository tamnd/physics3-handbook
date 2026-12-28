"""Q2, Chapter 9, fig:spn-precession. A spin that turns around the field, and two of its means against time.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import mean, near, page, spin  # noqa: E402

T = math.radians(50)
UP, SIDE = math.cos(T), math.sin(T)
assert near(UP, 0.643, 3) and near(SIDE, 0.766, 3) and near(mean(spin(50))[0], SIDE, 9) and near(mean(spin(50))[2], UP, 9)
ALT = ("Picture a: the field is an arrow that points up. A red arrow starts at its foot and leans away from it by 50 degrees. Its tip "
       "lies on a circle around the field, with twelve dots at equal distances. A small arrow shows the sense. Picture b: "
       "two curves against the number of turns, from 0 to 2. The mean along x swings between 0.77 and minus 0.77 and "
       "starts at its highest value. The mean along z stays at 0.64.")


@figure("q2-09-precession", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def precession(a, b):
    def tip(f, r=1.0):
        f = math.radians(f)
        return page((r * SIDE * math.cos(f), r * SIDE * math.sin(f), r * UP))
    a.arrow((0, 0), page((0, 0, 1.25)), color="muted", width=style.CURVE)
    a.label(page((0, 0, 1.25)), r"\mathbf{B}", pos="above", size="footnotesize", gap=3)
    a.path([tip(f) for f in range(0, 361, 4)], color="muted", width=style.AXIS)
    for k in range(12):
        a.point(tip(30 * k), color="ink", r=1.3)
    a.arrow((0, 0), tip(60), color="accent", width=style.CURVE)
    arc = [(0.4 * math.sin(math.radians(k)), 0.4 * math.cos(math.radians(k))) for k in range(0, 51, 5)]
    a.path([page((0.5 * r, 0.866 * r, z)) for r, z in arc], color="ink", width=style.AXIS)
    a.label(page((0.17, 0.16, 0.52)), r"\theta", pos="center", size="footnotesize")
    a.path([tip(f, 1.18) for f in range(72, 118, 4)], color="ink", width=style.VECTOR, arrow="->")
    a.view(-1.2, 1.4, -0.35, 1.55)
    g = ph.Frame(b, (0, 2), (-1, 1), box=(0, 0, 4.4, 2.9))
    g.axes(r"\omega_\mathrm{L}t/2\pi", r"2\langle S\rangle/\hbar", "", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-1, -0.5, 0, 0.5, 1],
           over=(0.12, 0.1))
    g.curve(lambda x: SIDE * math.cos(2 * math.pi * x), n=160, color="accent")
    g.curve(lambda x: UP, n=2, color="ink")
    b.label(g(0.62, -0.58), "S_x", pos="right", size="footnotesize", gap=3, color="accent")
    b.label(g(0.5, UP), "S_z", pos="above", size="footnotesize", gap=4)
    a.caption, b.caption = "around the field", "two means"

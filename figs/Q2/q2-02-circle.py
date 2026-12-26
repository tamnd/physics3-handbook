"""Q2, Chapter 2, fig:sst-circle. The branches zeta = z tan z and -z cot z of eq:sst-branches with the circles of three
wells of 0.5 nm, 1, 10 and 20 eV deep (z_0 = 1.281, 4.050 and 5.728) and their crossings.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import radius, zeros  # noqa: E402

RADII = [radius(u, 0.5) for u in (1, 10, 20)]
assert [f"{r:.3f}" for r in RADII] == ["1.281", "4.050", "5.728"]
assert [len(zeros(r)) for r in RADII] == [1, 3, 4]
ALT = ("A plane with z to the right and zeta upwards. Solid curves rise from the points 0 and pi on the axis, dashed "
       "curves from one half pi and three halves pi, each to a steep line. Three quarter circles around the origin "
       "have the radii 1.28, 4.05 and 5.73. The small circle crosses one branch, the middle one three and the large "
       "one four. A dot marks each crossing.")


def branch(n, top=6.2):
    """The branch number n, from its start on the axis up to zeta = top."""
    out, lo = [], (n - 1) * math.pi / 2
    for i in range(1, 400):
        z = lo + math.pi / 2 * i / 400
        y = z * math.tan(z) if n % 2 else -z / math.tan(z)
        if y > top:
            break
        out.append((z, y))
    return [(lo, 0)] + out


@figure("q2-02-circle", size=(WIDE, 3.5), alt=ALT)
def circle(c):
    g = ph.Frame(c, (0, 6.4), (0, 6.2), box=(0, 0, 6.4, 6.2))
    g.axes("z", r"\zeta", "", "", xticks=[0, math.pi / 2, math.pi, 1.5 * math.pi], yticks=[0, 2, 4, 6],
           xticklabels=["0", r"\pi/2", r"\pi", r"3\pi/2"], over=(0.3, 0.2))
    for n in range(1, 5):
        pts = branch(n)
        c.path([g(*p) for p in pts], color="ink", width=style.CURVE, dash="solid" if n % 2 else "dashed")
        x, y = pts[-1]
        c.label(g(x, 6.2), f"n = {n}", pos="above", size="footnotesize", gap=2)
    for r, u in zip(RADII, (1, 10, 20)):
        c.path([g(r * math.cos(t * math.pi / 180), r * math.sin(t * math.pi / 180)) for t in range(91)],
               color="accent", width=style.CURVE)
        for z in zeros(r):
            c.point(g(z, math.sqrt(r * r - z * z)), color="accent", r=2.4)
        c.label(g(r * math.cos(1.35), r * math.sin(1.35)), rf"{u}\,\mathrm{{eV}}", pos="above", color="accent",
                size="footnotesize", gap=3)

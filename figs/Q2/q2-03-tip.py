"""Q2, Chapter 3, fig:tnl-tip. The energy of an electron across a gap of 0.6 nm between two metals with 4.5 eV of work
function and a voltage of 0.6 V, and the atoms at the end of a tip above a row of atoms. The next atoms of the tip
are 0.2 nm farther away, and exp(-2 kappa 0.2 nm) = 1/77.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import ONE  # noqa: E402

PHI, V, GAP = 4.5, 0.6, 0.6
assert f"{math.exp(2 * ONE * math.sqrt(PHI) * 0.2):.0f}" == "77"
ALT = ("Panel a: two metals with a gap s between them. In each metal the levels are filled up to an edge, drawn in "
       "grey. The edge on the right is lower by e V. Over the gap the potential energy stands as a block with a "
       "sloping top, phi above the filled levels on the left. An arrow leads from the edge of the filled levels on "
       "the left through the gap to the right. Panel b: a row of round atoms, the surface. Above it hangs a tip "
       "whose last atom comes closest, marked 1. The two atoms next to it in the layer above are marked 1/77. Dotted "
       "lines lead down.")


@figure("q2-03-tip", size=(FULL, 2.5), panels=2, alt=ALT)
def tip(a, b):
    g = ph.Frame(a, (-0.8, 1.4), (-3, 5.5), box=(0, 0, 4.6, 4.0))
    a.region([g(-0.8, -3), g(0, -3), g(0, 0), g(-0.8, 0)], color="muted", k=0.65)
    a.region([g(GAP, -3), g(1.4, -3), g(1.4, -V), g(GAP, -V)], color="muted", k=0.65)
    a.path([g(-0.8, 0), g(0, 0)], color="ink", width=style.VECTOR)
    a.path([g(GAP, -V), g(1.4, -V)], color="ink", width=style.VECTOR)
    a.path([g(0, -3), g(0, PHI), g(GAP, PHI - V), g(GAP, -3)], color="accent", width=style.CURVE)
    a.arrow(g(-0.1, -0.25), g(0.95, -0.25), color="ink", width=style.VECTOR)
    a.segment(g(-0.45, PHI), g(0, PHI), color="muted", width=style.AXIS, dash="dashed")
    a.arrow(g(-0.35, 0), g(-0.35, PHI), color="ink", width=style.AXIS)
    a.label(g(-0.35, PHI / 2), r"\phi", pos="left", gap=4)
    ph.dimension(a, g(0, -2.2), g(GAP, -2.2), "s", offset=0)
    a.segment(g(0.95, 0), g(1.4, 0), color="muted", width=style.AXIS, dash="dashed")
    a.label(g(1.2, 0), "eV", pos="above", gap=4)
    r = 0.42
    for i in range(6):
        b.circle((r + 2 * r * i, r), r, fill="muted!50", color="ink", width=style.AXIS)
    x0, y0 = 6 * r, 2 * r + 0.6 / 0.288 * 2 * r * 0.7 + r
    up = 0.2 / 0.288 * 2 * r
    for dx, dy, col in ((0, 0, "accent!60"), (-2 * r * 0.72, up, "accent!25"), (2 * r * 0.72, up, "accent!25"),
                        (-2 * r * 1.45, 2 * up, "accent!10"), (0, 2 * up, "accent!10"),
                        (2 * r * 1.45, 2 * up, "accent!10")):
        b.circle((x0 + dx, y0 + dy), r, fill=col, color="ink", width=style.AXIS)
    b.label((x0, y0), "1", pos="center")
    for s in (-1, 1):
        b.label((x0 + s * 2 * r * 0.72, y0 + up), r"\frac{1}{77}", pos="center")
    b.segment((x0, 2 * r), (x0, y0 - r), color="ink", width=style.AXIS, dash="dotted")
    b.text((0, y0 + 2 * up), "tip", pos="right", size="footnotesize")
    b.text((0, 2 * r), "surface", pos="above right", size="footnotesize", gap=4)
    a.caption, b.caption = "the energy", "the atoms"

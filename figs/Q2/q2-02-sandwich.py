"""Q2, Chapter 2, fig:sst-sandwich. The edges of the two wells of a layer of 14 nm, for the free electron (above) and
for the hole (below), with the levels from the circle and the light that joins levels with the same number. The gap is
cut short; the wells and the levels share one scale of energy.
"""

import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, "figs/Q2")
from _q2_02b import layer  # noqa: E402

ELEC, HOLE = layer(14)
assert len(ELEC) == 3 and len(HOLE) == 5
# units of the drawing per eV; the faces of the layer; the floor of the upper well
K, X0, X1, Y = 11.0, 3.0, 6.6, 2.9
ALT = ("The energy upward against the place across a layer. The upper line runs high on the left, drops at the "
       "first face of the layer to a lower floor, and rises again at the second face. The lower line is low on "
       "the left, rises at the first face and falls at the second, so it is a well upside down. Three levels lie "
       "in the upper well and three are drawn in the lower one. Two arrows lead up, from the first level below "
       "to the first above and from the second below to the second above. A dimension arrow in the gap marks the "
       "energy E g.")


@figure("q2-02-sandwich", size=(FULL, 2.8), alt=ALT)
def sandwich(c):
    top, low = Y + 0.155 * K, -0.095 * K
    c.region([(X0, low - 0.3), (X1, low - 0.3), (X1, top + 0.35), (X0, top + 0.35)], color="muted", k=0.85)
    c.path([(0.2, top), (X0, top), (X0, Y), (X1, Y), (X1, top), (9.4, top)], color="ink", width=style.CURVE)
    c.path([(0.2, low), (X0, low), (X0, 0), (X1, 0), (X1, low), (9.4, low)], color="ink", width=style.CURVE)
    for n in range(3):
        c.segment((X0, Y + K * ELEC[n]), (X1, Y + K * ELEC[n]), color="accent", width=style.VECTOR)
        c.segment((X0, -K * HOLE[n]), (X1, -K * HOLE[n]), color="accent", width=style.VECTOR)
        c.label((X1, Y + K * ELEC[n] - 0.05 * n), rf"E_{n + 1}^\mathrm{{e}}", pos="right", size="footnotesize", gap=4)
    for n, x in ((0, 4.6), (1, 5.6)):
        c.arrow((x, -K * HOLE[n]), (x, Y + K * ELEC[n]), color="accent", width=style.CURVE)
        c.label((x, Y / 2), f"n = {n + 1}", pos="right", size="footnotesize", gap=3)
    c.segment((X0 - 0.75, Y), (X0, Y), color="muted", width=style.CTRL, dash="dashed")
    c.segment((X0 - 0.75, 0), (X0, 0), color="muted", width=style.CTRL, dash="dashed")
    c.arrow((X0 - 0.5, Y / 2), (X0 - 0.5, Y), color="ink", width=style.AXIS)
    c.arrow((X0 - 0.5, Y / 2), (X0 - 0.5, 0), color="ink", width=style.AXIS)
    c.label((X0 - 0.5, Y / 2), r"E_\mathrm{g}", pos="left", gap=4)
    c.text(((X0 + X1) / 2, top + 0.35), "GaAs", pos="above", size="footnotesize")
    for x in (1.4, 8.1):
        c.text((x, top + 0.35), "AlGaAs", pos="above", size="footnotesize")
    c.arrow((-0.2, low - 0.3), (-0.2, top + 0.45), color="ink", width=style.AXIS)
    c.label((-0.2, top + 0.45), "E", pos="above", gap=3)
    c.arrow((-0.2, low - 0.3), (9.7, low - 0.3), color="ink", width=style.AXIS)
    c.label((9.7, low - 0.3), "x", pos="right", gap=3)

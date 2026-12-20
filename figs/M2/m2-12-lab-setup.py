"""M2, Chapter 12, fig:itf-lab-setup. The set-up of lab:itf-two-speakers from above, to scale in metres (see
_m2_12f). The speakers S1 (at y = +d/2) and S2 (at y = -d/2) stand on a table, d = 0.50 m apart; the rope is the
line x = L = 2.00 m in front of them, with O' straight in front of the middle. The dashed curves are the quiet lines
r2 - r1 = +-(n + 1/2) lambda, n = 0, 1, 2, for lambda = 0.1715 m (hyperbolas with the speakers as foci, eq:itf-
hyperbola); each crosses the rope at a quiet place, marked by a ring. Drawing axes: across the page the position y
along the rope, up the page the distance x from the line of the speakers."""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_12f import D, L, LAM, PRED

ALT = ("A drawing from above, to scale. Two speakers S1 and S2 stand on a table, 0.50 metres apart. A rope runs "
       "parallel to them, 2.00 metres in front, with the point O prime on it straight in front of the middle. Six "
       "dashed curves start between the speakers and bend outward as they go up the page. They are the quiet "
       "lines, three on each side. Each crosses the rope at a ring: at 0.35, 1.21 and 3.34 metres on each side "
       "of O prime.")

XTOP = 2.45
YMAX = 3.85


def quiet_line(dl, side):
    """The points (y, x) of the quiet line r2 - r1 = side * dl for 0 <= x <= XTOP, as drawing points."""
    a = dl / 2
    b2 = D * D / 4 - a * a
    pts = []
    for i in range(121):
        x = XTOP * i / 120
        y = a * math.sqrt(1 + x * x / b2)
        pts.append((side * y, x))
    return pts


@figure("m2-12-lab-setup", size=(FULL, 2.2), alt=ALT)
def setup(c):
    c.polygon([(-0.45, -0.22), (0.45, -0.22), (0.45, 0.06), (-0.45, 0.06)], fill=tint("muted", 0.8), color="ink",
              width=style.CTRL)
    c.text((0.78, -0.08), "table", pos="center")
    for s, name in ((1, "S_1"), (-1, "S_2")):
        y = s * D / 2
        c.polygon([(y - 0.07, -0.08), (y + 0.07, -0.08), (y + 0.07, 0.04), (y - 0.07, 0.04)],
                  fill=tint("accent", 0.4), color="ink", width=style.CTRL)
        c.label((y, -0.08), name, pos="below", gap=3)
    c.path([(-YMAX, L), (YMAX, L)], color="ink", width=style.VECTOR)
    c.text((-2.25, L - 0.18), "rope", pos="center", halo=True)
    c.point((0, L), r=2.0)
    c.label((0, L), "O'", pos="above", gap=4, halo=True)
    for n in range(3):
        dl = (n + 0.5) * LAM
        for s in (1, -1):
            c.path(quiet_line(dl, s), color="ink", width=style.CTRL, dash="dashed")
            c.point((s * PRED[n], L), hollow=True, r=2.6)
    for n in range(3):
        c.label((PRED[n], L), "%.2f" % PRED[n], pos="below right", gap=3, halo=True)
    ph.dimension(c, (-D / 2, 0.04), (D / 2, 0.04), "d", offset=0.14)
    ph.dimension(c, (-1.2, 0.0), (-1.2, L), "L")
    c.arrow((0.0, L + 0.3), (0.8, L + 0.3), color="ink", width=style.CTRL)
    c.label((0.8, L + 0.3), "y", pos="right", gap=3)
    assert [round(p, 2) for p in PRED] == [0.35, 1.21, 3.34]

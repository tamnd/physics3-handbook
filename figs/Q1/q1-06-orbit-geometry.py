"""Q1, Chapter 6, fig:rth-orbit-geometry. One orbit of eq:rth-orbit, drawn for theta = 60 degrees: b = (d/2) cot 30
degrees = 0.866 d, e = 2, r_min = 1.5 d. The asymptotes cross at the centre of the hyperbola, at (-d/2, b) from the
nucleus; the axis from the nucleus through the centre to the nearest point of the path makes the angle phi_infinity =
90 - theta/2 degrees with each asymptote."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06 import orbit  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A scheme of one curved path that comes in from the left along a horizontal line, bends around a dot "
       "labelled nucleus, and leaves upwards to the right. Two dashed straight lines, the asymptotes, extend the "
       "incoming and outgoing parts and cross at a point to the left of the nucleus. The distance from the nucleus "
       "to the incoming line is marked b. The angle between the incoming direction and the outgoing direction is "
       "marked theta. A dotted line from the nucleus to the nearest point of the path passes through the crossing "
       "point and is marked r min. The angle between this line and the outgoing asymptote, at the crossing point, is "
       "marked phi infinity.")

D, TH = 1.6, math.radians(60)
B = D / 2 / math.tan(TH / 2)
E = 1 / math.sin(TH / 2)
CEN = (-D / 2, B)
RMIN = D / 2 * (1 + E)
AX = math.pi / 2 + TH / 2
VERT = (RMIN * math.cos(AX), RMIN * math.sin(AX))
assert f"{B / D:.3f}" == "0.866" and f"{E:.3f}" == "2.000" and f"{RMIN / D:.2f}" == "1.50"
assert abs(math.hypot(*CEN) - D / 2 * E) < 1e-12


@figure("q1-06-orbit-geometry", size=(FULL, 2.9), alt=ALT)
def orbit_geometry(c):
    pts = orbit(B, D, rmax=5.2, n=500)
    c.path(pts[:-1], color="accent", width=style.CURVE)
    c.arrow(pts[-2], pts[-1], color="accent", width=style.CURVE)
    c.arrow(pts[0], (pts[0][0] + 0.8, pts[0][1]), color="accent", width=style.CURVE)
    u = (math.cos(TH), math.sin(TH))
    c.segment(CEN, (2.2, B), color="ink", width=style.CTRL, dash="dashed")
    c.segment((CEN[0] - 1.3 * u[0], CEN[1] - 1.3 * u[1]), (CEN[0] + 4.4 * u[0], CEN[1] + 4.4 * u[1]), color="ink",
              width=style.CTRL, dash="dashed")
    c.segment((0, 0), VERT, color="ink", width=style.CTRL, dash="dotted")
    c.point((0, 0), "", color="ink", r=2.4)
    c.text((0, 0), "nucleus", pos="below", gap=4)
    ph.dimension(c, (0, 0), (0, B), "b", offset=-0.35)
    c.angle(CEN, (2.0, B), (CEN[0] + u[0], CEN[1] + u[1]), label=r"\theta", r=30)
    c.angle(CEN, (CEN[0] + u[0], CEN[1] + u[1]), VERT, label=r"\varphi_\infty", r=16)
    m = (0.25 * VERT[0], 0.25 * VERT[1])
    c.label(m, r"r_\mathrm{min}", pos="left", gap=3)

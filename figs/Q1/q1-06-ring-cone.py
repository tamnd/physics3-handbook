"""Q1, Chapter 6, fig:rth-ring-cone. The ring and the cone, a scheme in perspective: the ring of impact parameters
from b to b + db around the axis of the beam, and the cone of directions from theta to theta + d theta that it feeds,
which cuts the band d Omega = 2 pi sin(theta) d theta out of a sphere around the nucleus (eq:rth-solid-angle). Drawn
with theta = 40 degrees and d theta = 8 degrees."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A scheme in perspective. On the left a thin ring, drawn as an ellipse with two edges, lies in a plane across"
       " a horizontal axis. Its inner radius is marked b and its width d b. Lines from the ring go to the right "
       "towards a dot on the axis. A thin line joins the dot to its label, nucleus, below it. From the nucleus a "
       "thin cone opens to the right around the axis. Its half angle is marked theta and its width d theta. Where "
       "the cone meets a sphere drawn around the nucleus it cuts a thin band, labelled d Omega.")

RING, B0, DB = -3.4, 0.9, 0.22          # the centre of the ring on the axis, its inner radius and its width
RS, TH, DTH = 2.0, 40.0, 8.0            # the radius of the sphere, theta and d theta in degrees
FLAT = 0.2                              # the ratio of the axes of an ellipse seen in perspective


def pol(r: float, deg: float):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


@figure("q1-06-ring-cone", size=(FULL, 2.4), alt=ALT)
def ring_cone(c):
    c.segment((-4.4, 0), (2.9, 0), color="muted", width=style.CONSTR, dash="dashed")
    # the ring
    for r in (B0, B0 + DB):
        ph.ellipse(c, (RING, 0), FLAT * r, r, color="accent", width=style.VECTOR)
    c.segment((RING, 0), (RING, B0), color="ink", width=style.CTRL)
    c.label((RING, B0 / 2), "b", pos="left", gap=14)
    c.brace((RING, B0 + DB), (RING, B0))
    c.label((RING + 0.06, B0 + DB), r"\mathrm{d}b", pos="above right", gap=3)
    for s in (-1, 1):
        c.segment((RING, s * (B0 + DB / 2)), (-0.05, s * 0.03), color="muted", width=style.CONSTR)
    # the sphere and the nucleus
    c.circle((0, 0), RS, color="muted", width=style.CONSTR)
    c.point((0, 0), color="ink", r=2.4)
    c.segment((-0.2, -0.72), (-0.03, -0.06), color="muted", width=style.CONSTR)
    c.text((-0.25, -0.72), "nucleus", pos="below", gap=2)
    # the cone and the band
    for a in (TH, TH + DTH):
        for s in (-1, 1):
            c.segment((0, 0), pol(RS, s * a), color="accent", width=style.VECTOR)
        x, y = pol(RS, a)
        ph.ellipse(c, (x, 0), FLAT * y, y, color="accent", width=style.VECTOR)
    c.angle((0, 0), (1, 0), pol(1, TH), label=r"\theta", r=34)
    c.label(pol(RS * 0.8, TH + DTH / 2), r"\mathrm{d}\theta", pos=TH + DTH / 2 + 90, gap=3)
    c.label(pol(RS, TH + DTH / 2), r"\mathrm{d}\Omega", pos="above right", gap=3)

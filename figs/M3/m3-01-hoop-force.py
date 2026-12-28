"""M3, Chapter 1, fig:cns-hoop-force. The push of the wire on a bead let go at rest from the top of a smooth hoop, in
units of the weight, F_N/mg = 2 + 3 cos theta, against the angle theta from the lowest point; positive is toward the
centre. Dots mark the top (-1), the zero at cos theta = -2/3 (131.8 degrees, 48.2 from the top), the side (2) and the
bottom (5)."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ZERO = math.degrees(math.acos(-2 / 3))
assert abs(180 - ZERO - 48.2) < 0.05

ALT = ("A graph of the push of the wire in units of the weight against the angle from the lowest point, from 0 to "
       "180 degrees. The curve starts at 5 at 0 degrees, passes 2 at 90 degrees, crosses zero at about 132 "
       "degrees, and ends at minus 1 at 180 degrees, the top. Above zero the push is toward the centre, below "
       "zero outward.")


@figure("m3-01-hoop-force", size=(0.75 * FULL, 2.4), alt=ALT)
def force(c):
    f = ph.Frame(c, (0, 180), (-1.5, 5.5), box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", r"F_\mathrm{N}/mg", xunit=r"^\circ", xticks=[0, 45, 90, 135, 180],
           yticks=[-1, 0, 1, 2, 3, 4, 5])
    c.segment(f(0, 0), f(180, 0), color="muted", width=style.CTRL)
    f.curve(lambda d: 2 + 3 * math.cos(math.radians(d)), 0, 180, color="accent")
    for d, val, name, pos in ((0, 5, "bottom", "above right"), (90, 2, "side", "above right"),
                              (ZERO, 0, r"$48.2^\circ$ from the top", "below left"),
                              (180, -1, "top", "above right")):
        f.point(d, val, color="accent")
        c.text(f(d, val), name, pos=pos, gap=3, halo=True)
    c.text(f(25, -0.7), "outward", pos="right", color="muted")
    c.text(f(25, 0.7), "inward", pos="right", color="muted")

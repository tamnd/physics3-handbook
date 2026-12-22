"""Q1, Chapter 4, fig:pho-phototube. A phototube in its circuit, a scheme not to scale: light through the glass
falls on the cathode and frees electrons, which fly to the anode; a source of variable voltage sets the potential V
of the anode with respect to the cathode, and a meter reads the current I."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A scheme of a glass vacuum tube with a metal plate on the left, the cathode, and a metal plate on the "
       "right, the anode. Wavy lines of light come down from the upper left through the glass and fall on the "
       "cathode. Three electrons leave the cathode and fly to the anode. Below the tube a wire joins the cathode "
       "through a current meter, labelled I, and a source of variable voltage, labelled V, to the anode.")

CATH_X, AN_X, WIRE_Y = -1.3, 1.3, -1.75


@figure("q1-04-phototube", size=(WIDE, 2.5), alt=ALT)
def phototube(c):
    c.rounded_rect(-2.1, -0.95, 2.1, 0.95, 0.45, color="ink", width=style.VECTOR)
    c.text((1.6, 0.95), "vacuum", pos="above")
    for k in range(3):
        p1 = (CATH_X - 0.15, 0.4 - 0.4 * k)
        p0 = (p1[0] - 1.9, p1[1] + 1.7)
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        ln = math.hypot(dx, dy)
        pts = [(p0[0] + dx * s / 40 - 0.05 * dy / ln * math.sin(2 * math.pi * 5 * s / 40),
                p0[1] + dy * s / 40 + 0.05 * dx / ln * math.sin(2 * math.pi * 5 * s / 40)) for s in range(41)]
        c.path(pts[:-4], color="accent", width=style.CTRL)
        c.arrow(pts[-5], p1, color="accent", width=style.CTRL)
    c.text((CATH_X - 2.05, 2.1), "light", pos="above")
    c.polygon([(CATH_X - 0.08, -0.6), (CATH_X + 0.08, -0.6), (CATH_X + 0.08, 0.6), (CATH_X - 0.08, 0.6)],
              fill="ink", color="ink", width=style.CTRL)
    c.polygon([(AN_X - 0.08, -0.6), (AN_X + 0.08, -0.6), (AN_X + 0.08, 0.6), (AN_X - 0.08, 0.6)],
              fill="muted", color="ink", width=style.CTRL)
    c.text((CATH_X + 0.05, -0.62), "cathode", pos="below right")
    c.text((AN_X - 0.05, -0.62), "anode", pos="below left")
    for y0, y1 in ((-0.3, -0.4), (0.0, 0.05), (0.3, 0.42)):
        c.point((CATH_X + 0.3, y0), color="ink", r=1.8)
        c.arrow((CATH_X + 0.42, y0), (AN_X - 0.25, y1), color="ink", width=style.CTRL)
    c.text((0.0, 0.62), "electrons", pos="center")
    ph.wire(c, [(CATH_X, -0.6), (CATH_X, WIRE_Y), (-0.9, WIRE_Y)])
    ph.meter(c, (-0.9, WIRE_Y), (-0.25, WIRE_Y), kind="A", label="I")
    ph.battery(c, (0.35, WIRE_Y), (0.95, WIRE_Y), label="V")
    c.arrow((0.3, WIRE_Y - 0.32), (1.0, WIRE_Y + 0.32), color="ink", width=style.CTRL)
    ph.wire(c, [(-0.25, WIRE_Y), (0.35, WIRE_Y)])
    ph.wire(c, [(0.95, WIRE_Y), (AN_X, WIRE_Y), (AN_X, -0.6)])

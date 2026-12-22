"""T1, Chapter 4, fig:cal-two-heatings. One gas heated in two ways: at a fixed volume and at a fixed pressure.

(a) Pins lock the piston, so the volume stays fixed, no work is done and the heat Q = C_V dT all goes into the internal
energy. (b) The piston is free and carries a weight, so the pressure stays fixed. The gas expands, lifts the piston
and does the work W' = p dV, so it needs the larger heat Q = C_p dT. A sketch, with no data.
"""

from phb.figlib import FULL, figure, style, tint

ALT = ("A sketch in two panels. Each shows a gas in a cylinder on a hot plate, with an arrow labelled Q going up "
       "into the gas. (a) Two pins lock the piston, so the volume stays fixed. The label reads Q equals C V delta T, "
       "and W equals 0. (b) The piston is free and carries a weight. It has risen from its old place, shown dashed, "
       "and the gas has done the work W prime equals p delta V. The label reads Q equals C p delta T.")

X0, X1, YB = 0.9, 2.1, 0.45  # the inner walls of the cylinder and its inner bottom


def cylinder(c, yp, top=2.6):
    """A cylinder on a hot plate, with the gas up to the lower face yp of the piston."""
    c.polygon([(0.6, 0.0), (2.4, 0.0), (2.4, 0.3), (0.6, 0.3)], fill=tint("accent", 0.35), color="ink",
              width=style.VECTOR)
    c.polygon([(X0, YB), (X1, YB), (X1, yp), (X0, yp)], fill=tint("accent", 0.85), color=tint("accent", 0.85),
              width=style.CTRL)
    c.path([(X0 - 0.08, top), (X0 - 0.08, 0.3), (X1 + 0.08, 0.3), (X1 + 0.08, top)], color="ink", width=style.CURVE)
    c.path([(X0, top), (X0, YB), (X1, YB), (X1, top)], color="ink", width=style.CTRL)
    c.polygon([(X0, yp), (X1, yp), (X1, yp + 0.2), (X0, yp + 0.2)], fill=tint("muted", 0.55), color="ink",
              width=style.VECTOR)
    c.arrow((1.5, 0.08), (1.5, 0.8), color="ink", width=style.CURVE, label="Q", pos="right")


@figure("t1-04-two-heatings", size=(FULL, 2.5), panels=2, alt=ALT)
def two_heatings(a, b):
    # (a) the piston locked by two pins
    cylinder(a, 1.4)
    for x0, x1 in ((X0 - 0.2, X0 + 0.12), (X1 - 0.12, X1 + 0.2)):
        a.polygon([(x0, 1.62), (x1, 1.62), (x1, 1.72), (x0, 1.72)], fill="ink", color="ink", width=style.CTRL)
    a.text((X1 + 0.25, 1.67), "pins", pos="right", size="footnotesize")
    a.label((1.5, 2.75), r"Q = C_V\,\Delta T,\ W = 0", pos="above", size="footnotesize")
    a.caption = "fixed volume"
    # (b) the free piston with a weight, risen from its old place
    cylinder(b, 1.75)
    b.path([(X0, 1.4), (X1, 1.4)], color="ink", width=style.CTRL, dash="dashed")
    b.polygon([(1.2, 1.95), (1.8, 1.95), (1.8, 2.35), (1.2, 2.35)], fill=tint("muted", 0.3), color="ink",
              width=style.VECTOR)
    b.path([(1.8, 2.15), (X1 + 0.12, 2.15)], color="ink", width=style.CTRL)
    b.text((X1 + 0.15, 2.15), "weight", pos="right", size="footnotesize")
    b.arrow((X1 + 0.3, 1.4), (X1 + 0.3, 1.75), color="ink", width=style.VECTOR)
    b.label((X1 + 0.35, 1.57), r"W' = p\,\Delta V", pos="right", size="footnotesize")
    b.label((1.5, 2.75), r"Q = C_p\,\Delta T", pos="above", size="footnotesize")
    b.caption = "fixed pressure"

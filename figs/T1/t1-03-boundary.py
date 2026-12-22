"""T1, Chapter 3, fig:hwk-boundary. A system, its boundary, and the two ways for energy to cross it.

A gas in a cylinder under a piston stands on a hot plate. The dashed line around the gas is the boundary of the
system. The heat Q crosses the bottom of the cylinder from the hot plate, and the work W comes from the force that
pushes the piston in. A sketch, with no data.
"""

from phb.figlib import WIDE, figure, style, tint

ALT = ("A sketch. A gas in a cylinder under a piston stands on a hot plate. A dashed line around the gas marks the "
       "boundary of the system, the gas. Everything outside it is the surroundings. An arrow labelled Q goes up from "
       "the hot plate through the bottom of the cylinder into the gas. An arrow labelled W pushes down on the "
       "piston.")

X0, X1 = 1.2, 2.6  # the inner walls of the cylinder
YB, YP = 0.45, 1.55  # the inner bottom and the lower face of the piston


@figure("t1-03-boundary", size=(WIDE * 0.8, 2.6), alt=ALT)
def boundary(c):
    # the hot plate
    c.polygon([(0.9, 0.0), (2.9, 0.0), (2.9, 0.3), (0.9, 0.3)], fill=tint("accent", 0.35), color="ink",
              width=style.VECTOR)
    c.text((0.9, 0.15), "hot plate", pos="left", gap=4)
    # the gas, then the cylinder
    c.polygon([(X0, YB), (X1, YB), (X1, YP), (X0, YP)], fill=tint("accent", 0.85), color=tint("accent", 0.85),
              width=style.CTRL)
    c.path([(X0 - 0.08, 2.45), (X0 - 0.08, 0.3), (X1 + 0.08, 0.3), (X1 + 0.08, 2.45)], color="ink",
           width=style.CURVE)
    c.path([(X0, 2.45), (X0, YB), (X1, YB), (X1, 2.45)], color="ink", width=style.CTRL)
    # the piston and its rod
    c.polygon([(X0, YP), (X1, YP), (X1, YP + 0.22), (X0, YP + 0.22)], fill=tint("muted", 0.55), color="ink",
              width=style.VECTOR)
    c.polygon([(1.84, YP + 0.22), (1.96, YP + 0.22), (1.96, 2.7), (1.84, 2.7)], fill=tint("muted", 0.55),
              color="ink", width=style.CTRL)
    # the boundary of the system
    c.rounded_rect(X0 + 0.07, YB + 0.07, X1 - 0.07, YP - 0.06, 0.08, color="ink", width=style.VECTOR,
                   dash="dashed")
    c.text((1.9, 1.2), "system", pos="center")
    c.text((X1 + 0.35, 0.75), "boundary", pos="right", gap=2)
    c.path([(X1 + 0.33, 0.75), (X1 - 0.07, 0.75)], color="muted", width=style.CONSTR)
    c.text((3.0, 2.2), "surroundings", pos="right", gap=2)
    # heat in through the bottom, work in through the piston
    c.arrow((1.55, 0.08), (1.55, 0.85), color="ink", width=style.CURVE, label="Q", pos="right")
    c.arrow((2.25, 2.65), (2.25, YP + 0.3), color="ink", width=style.CURVE, label="W", pos="right")

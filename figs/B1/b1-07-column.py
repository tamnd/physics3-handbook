"""B1, Chapter 7, fig:bol-column, Section 1 (the weight of the air). A column of air over one square metre of the
ground, shaded darker near the ground where the air is denser. The ground holds up the weight mg of the air with
the force p_0 A. A thin layer of thickness dz at the height z has the pressure p under it and p + dp over it
(eq:bol-hydrostatic). The drawing is not to scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A tall rectangle stands on the ground, a column of air, shaded darker at the bottom and fading toward the "
       "top. An arrow mg points down inside the column, and an arrow p_0 A points up from under the ground into "
       "its base. The top of the column is labelled A = 1 m². A thin layer is drawn across the column at the "
       "height z, with the thickness dz. An arrow from above presses down on the layer with p + dp, and an arrow "
       "from below pushes up on it with p.")

X0, X1, TOP = 0.8, 2.4, 4.4
ZL, DZ = 2.0, 0.35


@figure("b1-07-column", size=(3.0, 3.2), alt=ALT)
def column(c):
    n = 22
    for k in range(n):
        y0, y1 = TOP * k / n, TOP * (k + 1) / n
        c.region([(X0, y0), (X1, y0), (X1, y1), (X0, y1)], color="accent", k=0.55 + 0.43 * k / n)
    c.segment((X0, 0), (X0, TOP), color="ink", width=0.8)
    c.segment((X1, 0), (X1, TOP), color="ink", width=0.8)
    c.segment((X0, TOP), (X1, TOP), color="muted", width=0.5, dash="dotted")
    c.region([(-1.2, -0.25), (4.4, -0.25), (4.4, 0), (-1.2, 0)], color="muted", k=0.7)
    c.segment((-1.2, 0), (4.4, 0), color="ink", width=1.0)
    c.region([(X0, ZL), (X1, ZL), (X1, ZL + DZ), (X0, ZL + DZ)], color="white", k=0.0, edge="ink", width=0.8)
    c.arrow((1.95, ZL + DZ + 0.75), (1.95, ZL + DZ), color="ink", width=1.0, label=r"p + \mathrm{d}p", pos="left",
            at=0.0)
    c.arrow((1.95, ZL - 0.7), (1.95, ZL), color="ink", width=1.0, label="p", pos="right", at=0.0)
    c.arrow((1.15, 1.5), (1.15, 0.55), color="ink", width=1.2, label="mg", pos="right", at=0.5)
    c.arrow((1.6, -0.85), (1.6, 0), color="ink", width=1.2, label="p_0 A", pos="right", at=0.0)
    ph.dimension(c, (X1, 0), (X1, ZL), "z", offset=-0.5)
    ph.dimension(c, (X1, ZL), (X1, ZL + DZ), r"\mathrm{d}z", offset=-0.5)
    c.label(((X0 + X1) / 2, TOP), r"A = 1\,\mathrm{m^2}", pos="above")
    c.view(-1.2, 4.4, -1.0, 4.9)

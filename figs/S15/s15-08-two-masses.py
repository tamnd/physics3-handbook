"""S15, Chapter 8, fig:cmo-two-masses (the still of the moving figure cmo-two-masses). A mass of 1.0 kg at x = 0.20 m
and a mass of 3.0 kg at x = 1.00 m on a light rod 1.2 m long, the origin O at the left end of the rod and the x
axis to the right. The centre of mass is at 0.80 m (_s15_08a.TM_X), 0.60 m from the small mass and 0.20 m from the
large one; a pivot under it holds the rod up.
"""

from _s15_08a import TM_X, TM_X1, TM_X2

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

S = 4.0                        # drawing units for each metre
L = 1.2                        # the length of the rod, m
YA = -0.72                     # the height of the x axis

ALT = ("A horizontal rod with a small block near its left end, marked 1.0 kg below it, and a larger block near "
       "its right end, marked 3.0 kg below it. A small triangle under the rod holds it up, and the sign of a "
       "centre of mass, a circle in four quarters, sits on the rod above the triangle, marked x cm. Above the "
       "rod, the distance from the small block to the sign is marked 0.60 m, and from the sign to the large "
       "block 0.20 m. Below, an x axis starts at O, the left end of the rod, with ticks every 0.20 m up to 1.20 "
       "m.")


@figure("s15-08-two-masses", size=(4.2, 1.75), alt=ALT)
def two_masses(c):
    xc, x1, x2 = S * TM_X, S * TM_X1, S * TM_X2
    c.path([(0, 0), (S * L, 0)], color="ink", width=1.6)
    ph.block(c, (x1, 0), 0.26, 0.26)
    ph.block(c, (x2, 0), 0.38, 0.38)
    c.label((x1, -0.13), r"1.0\,\mathrm{kg}", pos="below", gap=3)
    c.label((x2, -0.19), r"3.0\,\mathrm{kg}", pos="below", gap=3)
    c.polygon([(xc, -0.03), (xc - 0.17, -0.34), (xc + 0.17, -0.34)], fill="light", color="ink", width=style.VECTOR)
    ph.cm_mark(c, (xc, 0), r=0.09)
    c.label((xc - 0.2, -0.06), r"x_\text{cm}", pos="below left", gap=2)
    ph.dimension(c, (x1, 0.13), (xc, 0.13), r"0.60\,\mathrm{m}", offset=0.42)
    ph.dimension(c, (xc, 0.19), (x2, 0.19), r"0.20\,\mathrm{m}", offset=0.36)
    c.path([(-0.15, YA), (S * L + 0.45, YA)], color="ink", width=style.AXIS, arrow="->")
    c.label((S * L + 0.45, YA), "x", pos="right")
    for i in range(7):
        x = 0.2 * i
        c.tick((S * x, YA), length=3.0)
        c.label((S * x, YA), "O" if i == 0 else f"{x:.2f}", pos="below", tick=True, math=i != 0)
    c.label((S * L + 0.45, YA), r"(\mathrm{m})", pos="below", tick=True)

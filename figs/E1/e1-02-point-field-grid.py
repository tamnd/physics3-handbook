"""E1, Chapter 2, fig:efl-point-field-grid. The field of (a) a positive and (b) a negative point charge as arrows on a
grid. Each arrow starts at its grid point; its length is in proportion to E = kq/r^2, cut to a fixed largest length
near the charge. The arrows point away from +q and toward -q, and they shrink as 1/r^2."""

from _e1_02 import arrow_grid, charge

from phb.figlib import WIDE, figure

ALT = ("Two square grids of arrows. In the first, a positive charge sits at the centre and every arrow points straight "
       "away from it; in the second, a negative charge sits at the centre and every arrow points toward it. In both, "
       "the arrows are long near the charge and short far from it.")

XS = [-3, -2, -1, 0, 1, 2, 3]


@figure("e1-02-point-field-grid", size=(WIDE, 2.1), panels=2, alt=ALT)
def grid(a, b):
    for c, q in ((a, 1), (b, -1)):
        c.view(-3.6, 3.6, -3.6, 3.6)
        arrow_grid(c, [(q, (0.0, 0.0))], XS, XS, scale=0.9, cap=0.75, skip=0.5, width=0.7)
        charge(c, (0.0, 0.0), q, r=0.3)

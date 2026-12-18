"""E1, Chapter 1, fig:chg-coulomb-data. Coulomb's three trials of 1785 on log scales.

The twist of the wire (degrees) against the separation of the balls on the scale (degrees): 36 at 36, 144 at 18 and
575.5 at 8.5 [@coulomb1785]. The line of slope -2 goes through the first two points; at 8.5 degrees it gives 645.8,
above the third point. The error bars are an assumed reading uncertainty of 0.5 degree on the separation (Coulomb gave
none). The least-squares slope of log(twist) against log(separation) is -1.92.
"""

import math

from _e1_01 import Frame

from phb.figlib import WIDE, figure, style

SEP = [36.0, 18.0, 8.5]
TWIST = [36.0, 144.0, 575.5]
U = 0.5                          # the assumed reading uncertainty of a separation, in degrees


def line(x):
    return 36.0 * (36.0 / x) ** 2


def slope():
    lx = [math.log10(a) for a in SEP]
    ly = [math.log10(b) for b in TWIST]
    mx, my = sum(lx) / 3, sum(ly) / 3
    return sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)


assert abs(line(18) - 144) < 1e-9 and line(8.5) > 575.5 and abs(line(8.5) - 645.8) < 0.1
assert round(slope(), 2) == -1.92
assert round(575.5 / 36, 1) == 16.0 and round(36 / 8.5, 2) == 4.24 and round((36 / 8.5) ** 2, 1) == 17.9

L = math.log10
XT = [5, 10, 20, 50]
YT = [20, 50, 100, 200, 500, 1000]

ALT = ("A log-log plot of the twist angle in degrees against the separation in degrees for Coulomb's three trials. "
       "The points at 36, 18 and 8.5 degrees have twists of 36, 144 and 575.5 degrees. A straight line of slope minus "
       "2 passes through the first two points and a little above the third. Horizontal error bars of half a degree "
       "show an assumed reading uncertainty.")


@figure("e1-01-coulomb-data", size=(WIDE, 2.7), alt=ALT)
def coulomb_data(c):
    f = Frame(c, (L(4), L(60)), (L(20), L(1000)), (0, 0, 6.0, 4.4))
    f.axes(xticks=[L(x) for x in XT], yticks=[L(y) for y in YT], xticklabels=[str(x) for x in XT],
           yticklabels=[str(y) for y in YT], box=True)
    x0, y0 = f((L(4) + L(60)) / 2, L(20))
    c.text((x0, y0 - 0.42), "separation (degrees)", pos="below", size="small")
    c.text(f(L(4), L(1000)), "twist (degrees)", pos="above", size="small")
    ends = (36.0 * math.sqrt(36.0 / 1000), 36.0 * math.sqrt(36.0 / 20))      # where the line leaves the frame
    c.curve(f.pts([L(x) for x in ends], [L(line(x)) for x in ends]), color="series1",
            width=style.VECTOR)
    c.text(f(L(14), L(330)), "slope $-2$", pos="right", size="footnotesize")
    for x, y in zip(SEP, TWIST):
        p, q = f(L(x - U), L(y)), f(L(x + U), L(y))
        c.segment(p, q, color="ink", width=style.CTRL)
        c.tick(p, (0, 1), length=2.2)
        c.tick(q, (0, 1), length=2.2)
        c.point(f(L(x), L(y)), r=1.9)
        if x < 10:     # left of the error bar, away from the line
            c.label(f(L(x - U), L(y)), f"{x:g}^\\circ,\\ {y:g}^\\circ", pos="below left", size="footnotesize")
        else:
            c.label(f(L(x), L(y)), f"{x:g}^\\circ,\\ {y:g}^\\circ", pos="below left", size="footnotesize")

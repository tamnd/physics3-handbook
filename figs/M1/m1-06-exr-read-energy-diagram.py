"""M1, Chapter 6, fig:exr-read-energy-diagram. The potential energy of exr:read-energy-diagram, in J against x in m:
U = 1 + 4 (1 - sin(pi x / 3)) for 0 <= x <= 1.5 (a wall that falls to the well at 1.5 m), then cosine steps through
the knots (1.5, 1), (3, 3), (4.5, 0), (6.5, 4), and U = 4 J for x >= 6.5 m. Energy lines at 2.0 J and 3.5 J."""

import math

from _m1_06 import Frame, roots

from phb.figlib import FULL, figure, style

KNOTS = [(1.5, 1.0), (3.0, 3.0), (4.5, 0.0), (6.5, 4.0)]


def U(x):
    if x <= 1.5:
        return 1 + 4 * (1 - math.sin(math.pi * x / 3))
    for (x0, y0), (x1, y1) in zip(KNOTS, KNOTS[1:]):
        if x0 <= x <= x1:
            s = (x - x0) / (x1 - x0)
            return y0 + (y1 - y0) * (1 - math.cos(math.pi * s)) / 2
    return 4.0


R2 = roots(lambda x: U(x) - 2.0, 3.0, 8.0)
R35 = roots(lambda x: U(x) - 3.5, 0.0, 8.0)
assert [round(r, 1) for r in R2] == [3.6, 5.5], R2
assert len(R35) == 2 and round(R35[0], 1) == 0.4 and round(R35[1], 1) == 6.0, R35
assert abs(math.sqrt(2 * (2.0 - U(4.5)) / 2.0) - 1.41) < 0.01

ALT = ("A graph of potential energy in joules, 0 to 5, against x in metres, 0 to 8. The curve starts at 5 J at "
       "x = 0, falls to a well with its bottom at 1 J at x = 1.5 m, rises to a hill of 3 J at 3 m, falls to a "
       "deeper well at 0 J at 4.5 m, rises to 4 J at 6.5 m and stays flat at 4 J to the right. Two dashed "
       "horizontal lines mark 2.0 J and 3.5 J.")


@figure("m1-06-exr-read-energy-diagram", size=(FULL * 0.8, 2.5), alt=ALT)
def diagram(c):
    f = Frame(c, (0, 8), (0, 5.5), (0, 0, 6.6, 3.5))
    f.axes(xlabel=r"x\ (\mathrm{m})", ylabel=r"U\ (\mathrm{J})", xticks=(1, 2, 3, 4, 5, 6, 7, 8),
           yticks=(1, 2, 3, 4, 5), xat=0, yat=0)
    c.curve(f.fn(U, 0, 8, 800), color="accent")
    for E in (2.0, 3.5):
        c.segment(f(0, E), f(8, E), color="ink", width=style.CTRL, dash="dashed")
        c.label(f(8, E), rf"E = {E:.1f}\ \mathrm{{J}}", pos="right", size="footnotesize")

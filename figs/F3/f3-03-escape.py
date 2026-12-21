"""F3, Chapter 3, fig:itg-escape. The pull of the Earth on 1000 kg against r/R, and the work to escape as an area.

GM = \\const{GM_E}, R = \\const{R_E_mean}: the pull at the ground is GMm/R^2 = 9.82 kN (asserted). The whole area from
r = R on is GMm/R = 6.256e10 J; the area beyond r1 = 2R is half of it (asserted), which the figure shades darker.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

GM, R, M = 3.986004e14, 6.3710087714e6, 1000.0
F0 = GM * M / R ** 2 / 1e3
assert abs(F0 - 9.82) < 0.005 and abs(GM * M / R - 6.256e10) < 5e6
R1 = 2.0
assert abs((1 / R1) - 0.5) < 1e-12

ALT = ("A graph of the pull F of the Earth in kilonewtons, from 0 to 10, on a payload of 1000 kilograms, against "
       "the distance r from the centre of the Earth, from 0 to 10 times its radius R. The curve starts at "
       "about 9.8 kilonewtons at r = R and falls as one over r squared toward zero. The area under it from R to the "
       "right edge is shaded; the part beyond r 1 = 2 R is shaded darker, and it goes on past the edge of the graph.")


@figure("f3-03-escape", size=(WIDE, 2.3), alt=ALT)
def escape(c):
    f = ph.Frame(c, (0, 10), (0, 10.5), box=(0, 0, 3.0, 1.7))
    f.axes("r", "F", "", "kN", xticks=[0, 1, 2, 4, 6, 8, 10], yticks=[0, 5, 10],
           xticklabels=["0", "R", "2R", "4R", "6R", "8R", "10R"], grid=False)
    pull = lambda r: F0 / r ** 2  # noqa: E731
    c.region([f(1, 0), *f.fn(pull, 1, R1, 80), f(R1, 0)])
    c.region([f(R1, 0), *f.fn(pull, R1, 10), f(10, 0)], k=style.REGION_STRONG)
    f.curve(pull, 1, 10, label="\\frac{GMm}{r^2}", at=0.12, pos="right")
    c.helper(f(1, 0), f(1, F0))
    c.helper(f(R1, 0), f(R1, pull(R1) + 1.2))
    c.label(f(R1, pull(R1) + 1.2), "r_1", pos="above")

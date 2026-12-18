"""E1, Chapter 1, fig:chg-exponent-bounds. Upper bounds on |epsilon| in 1/r^(2+epsilon), against the year.

Values from the review of Tu, Luo and Gillies [@tu2005]: Cavendish 1773, 1/50 = 0.02; Maxwell 1879, 1/21600 = 4.6e-5;
Plimpton and Lawton 1936, 2e-9; Bartlett, Goldhagen and Phillips 1970, 1.3e-13; Williams, Faller and Hill 1971,
(2.7 +- 3.1)e-16, drawn at the result plus its uncertainty, 5.8e-16 (about 6e-16). Each point is an upper bound, so it
carries an arrow pointing down.
"""

import math

from _e1_01 import Frame

from phb.figlib import figure, style

L = math.log10
DATA = [("Cavendish", 1773, 1 / 50), ("Maxwell", 1879, 1 / 21600), ("Plimpton and Lawton", 1936, 2e-9),
        ("Bartlett and others", 1970, 1.3e-13), ("Williams and others", 1971, (2.7 + 3.1) * 1e-16)]
assert round(1 / 21600 * 1e5, 1) == 4.6 and round((2.7 + 3.1), 0) == 6
assert round(L(DATA[0][2] / DATA[-1][2])) == 14 and abs((DATA[-1][1] - DATA[0][1]) - 200) < 5

ALT = ("A plot of the upper bound on the absolute value of epsilon, on a log scale from 1 down to 10 to the minus 17, "
       "against the year from 1760 to 1980. Points: Cavendish 1773 at 0.02, Maxwell 1879 at 4.6 times 10 to the minus "
       "5, Plimpton and Lawton 1936 at 2 times 10 to the minus 9, Bartlett and others 1970 at 1.3 times 10 to the "
       "minus 13, and Williams and others 1971 at 6 times 10 to the minus 16. The bounds fall by fourteen powers of "
       "ten in two hundred years.")

POSN = ["right", "right", "left", "left", "left"]


@figure("e1-01-exponent-bounds", size=(4.5, 2.9), alt=ALT)
def exponent_bounds(c):
    f = Frame(c, (1760, 1980), (-17, 0), (0, 0, 5.6, 3.5))
    f.axes(xticks=[1800, 1850, 1900, 1950], yticks=[0, -4, -8, -12, -16],
           yticklabels=["1", "10^{-4}", "10^{-8}", "10^{-12}", "10^{-16}"], box=True)
    x0, y0 = f(1870, -17)
    c.text((x0, y0 - 0.42), "year", pos="below", size="small")
    c.text(f(1760, 0), "upper bound on $|\\epsilon|$", pos="above", size="small")
    for (name, year, eps), pos in zip(DATA, POSN):
        p = f(year, L(eps))
        c.arrow(p, f(year, L(eps) - 0.9), color="series1", width=style.CTRL)
        c.point(p, color="series1", r=2.0)
        c.text(p, name, pos=pos, size="footnotesize")

"""Q3, Chapter 1, fig:sym-sugar-line. The simulated readings of the sugar lab with the best line, and the turning number of cane sugar against the wavelength.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import near  # noqa: E402

AREA = math.pi * 6.6 ** 2 / 4
DATA = [(m / AREA, b) for m, b in ((0, 0.5), (30, 6.5), (60, 12.5), (90, 20.0), (120, 26.5))]
MORE = (120 / AREA, 26.0)
xm, ym = sum(x for x, _ in DATA) / 5, sum(y for _, y in DATA) / 5
SLOPE = sum((x - xm) * (y - ym) for x, y in DATA) / sum((x - xm) ** 2 for x, _ in DATA)
START = ym - SLOPE * xm
assert near(AREA, 34.2, 1) and near(SLOPE, 7.47, 2) and near(DATA[1][0], 0.877, 3) and near(MORE[0], 3.508, 3)


def alpha(nm):
    return 21.648 / ((nm / 1000) ** 2 - 0.0213)


assert near(alpha(589.44), 66.4, 0) and near(alpha(546.2), 78.2, 0)
ALT = ("Picture a: angle beta from 0 to 30 degrees against the mass over the area from 0 to 4 grams per square centimetre. Five dark points lie close to a rising red line. An open circle lies just below the last one. "
       "Picture b: the number alpha from 40 to 140 against the wavelength from 430 to 670 nanometres. A red curve falls from 132 to 51. Four points on it are marked blue, green, yellow and red.")


@figure("q3-01-sugar-line", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def line(a, b):
    f = ph.Frame(a, (0, 4), (0, 30), box=(0, 0, 4.2, 3.6))
    f.axes("m/A", r"\beta", "g/cm^2", "", xticks=range(0, 5), yticks=[0, 10, 20, 30], yticklabels=["0", r"10^\circ", r"20^\circ", r"30^\circ"], over=(0.1, 0.2))
    f.curve(lambda x: START + SLOPE * x, 0, 3.8, n=2, color="accent")
    a.point(f(*MORE), color="ink", hollow=True, r=3.0)
    for x, y in DATA:
        a.point(f(x, y), color="ink", r=2.2)
    g = ph.Frame(b, (430, 670), (40, 140), box=(0, 0, 4.2, 3.6))
    g.axes(r"\lambda", r"[\alpha]", "nm", "", xticks=[450, 500, 550, 600, 650], yticks=range(40, 141, 20), over=(0.1, 0.2))
    g.curve(alpha, 430, 670, color="accent")
    for nm, words in ((450, "blue"), (525, "green"), (589, "yellow"), (635, "red")):
        b.point(g(nm, alpha(nm)), color="ink", r=2.2)
        b.text(g(nm, alpha(nm)), words, pos="above right", size="footnotesize", gap=3)
    a.caption, b.caption = "the readings", "the colour of the light"

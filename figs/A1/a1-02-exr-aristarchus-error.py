"""A1, Chapter 2, fig:ems-exr-aristarchus-error. The ratio d_sun/d_M = 1/cos E (eq:ems-aristarchus) for E from 89.6
to 89.99 degrees on a log scale, with the band 89.853 +- 0.1 degrees shaded and the ratios at its edges and its
middle marked (exr:ems-aristarchus-error).

The program checks the answer of the exercise: 232 at 89.753, 390 at 89.853 and 1219 at 89.953 degrees.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

E_T, HALF = 89.853, 0.1


def ratio(E: float) -> float:
    return 1 / math.cos(math.radians(E))


MARKS = [(E_T - HALF, 232), (E_T, 390), (E_T + HALF, 1219)]
for E, r in MARKS:
    assert round(ratio(E)) == r
assert 2.9 < ratio(E_T + HALF) / ratio(E_T) < 3.2 and 1.6 < ratio(E_T) / ratio(E_T - HALF) < 1.7

X0, X1 = 89.6, 90.0
ES = np.linspace(X0, 89.99, 400)
L = math.log10

ALT = ("A graph of the ratio of the distances of the Sun and the Moon, one over cos E, on a log scale from 100 to "
       "10 000, against the elongation E from 89.6 to 90 degrees. The curve rises from 143 at 89.6 degrees to 5730 "
       "at 89.99 degrees. A shaded band covers 89.853 degrees plus or minus 0.1 degree, and three points on the "
       "curve mark the ratio at its lower edge, 232, at its middle, 390, and at its upper edge, 1219.")


@figure("a1-02-exr-aristarchus-error", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def exr_aristarchus_error(c):
    f = ph.Frame(c, (X0, X1), (2, 4))
    c.region([f(E_T - HALF, 2), f(E_T + HALF, 2), f(E_T + HALF, 4), f(E_T - HALF, 4)], color="muted", k=0.8)
    f.axes("E", r"d_\odot/d_M", r"^\circ", "", xticks=[89.6, 89.7, 89.8, 89.9, 90.0],
           xticklabels=["89.6", "89.7", "89.8", "89.9", "90"], yticks=[2, 3, 4],
           yticklabels=["100", "1000", "10\\,000"], over=(0.012, 0.1))
    for dec in (2, 3):
        for m in range(2, 10):
            c.tick(f(X0, dec + L(m)), (1, 0), length=1.8)
    c.curve(f.pts(ES, [L(ratio(e)) for e in ES]))
    for (E, r), pos in zip(MARKS, ("right", "right", "left")):
        p = f(E, L(ratio(E)))
        c.point(p, color="accent", r=2.2)
        c.label(p, str(r), pos=pos, gap=3.5, halo=True)
    c.label(f(E_T, 3.85), r"89.853^\circ \pm 0.1^\circ", pos="center", halo=True)

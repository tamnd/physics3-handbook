"""A1, Chapter 2, fig:ems-aristarchus-ratio. The ratio d_sun/d_M = 1/cos E (eq:ems-aristarchus) against the elongation
E at half Moon, from 80 to 89.9 degrees, on a log scale, with the value of Aristarchus (87 degrees, 19.1) and the
true value (89.853 degrees, 390) marked. The top scale gives the time from the true half Moon at the motion of the
Moon against the Sun, 12.19 degrees a day: E = 89.853 + 12.19 t/24 with t in hours.

The program checks the numbers of the text: 19.1 at 87, 29 at 88, 57 at 89, 390 at 89.853, and 5.6 hours from 87 to
89.853 degrees.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

E_A, E_T, RATE = 87.0, 89.853, 12.19          # degrees; degrees a day


def ratio(E: float) -> float:
    return 1 / math.cos(math.radians(E))


def hours(E: float) -> float:
    """The time in hours from the true half Moon at which the elongation is E."""
    return (E - E_T) / RATE * 24


assert round(ratio(87), 1) == 19.1 and round(ratio(88)) == 29 and round(ratio(89)) == 57
assert abs(ratio(E_T) - 390) < 1
assert round(-hours(E_A), 1) == 5.6

X0, X1 = 80.0, 90.0
ES = np.linspace(X0, 89.9, 400)
HOURS = [-15, -10, -5, 0]

ALT = ("A graph of the ratio of the distances of the Sun and the Moon, one over cos E, on a log scale from 1 to "
       "1000, against the elongation E at half Moon from 80 to 90 degrees. The curve rises slowly from 5.8 at 80 "
       "degrees and then steeply as E nears 90 degrees. Two points are marked: 19.1 at 87 degrees, the value of "
       "Aristarchus, and 390 at 89.853 degrees, the true value. A scale along the top gives the hours from the true "
       "half Moon, at 12.19 degrees a day: the value of Aristarchus is 5.6 hours before it.")


@figure("a1-02-aristarchus-ratio", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def aristarchus_ratio(c):
    f = ph.Frame(c, (X0, X1), (0, 3))
    f.axes("E", r"d_\odot/d_M", r"^\circ", "", xticks=[80, 82, 84, 86, 88, 90], yticks=[0, 1, 2, 3],
           yticklabels=["1", "10", "100", "1000"], over=(0.25, 0.12))
    for dec in range(3):
        for m in range(2, 10):
            c.tick(f(X0, dec + math.log10(m)), (1, 0), length=1.8)
    # the top scale: hours from the true half Moon
    c.path([f(X0, 3), f(X1, 3)], color="ink", width=style.AXIS)
    for h in HOURS:
        x = E_T + RATE * h / 24
        c.tick(f(x, 3), (0, 1), length=3)
        c.label(f(x, 3), f"{h}" if h else "0", pos="above", size="footnotesize", gap=2.4, tick=True)
    c.text(f(85.5, 3) + (0, 0.36), "hours from the true half Moon", pos="center", color="mutedtext")
    c.curve(f.pts(ES, [math.log10(ratio(e)) for e in ES]))
    for E, lab, pos in ((E_A, "Aristarchus, 19.1", "above left"), (E_T, "true value, 390", "left")):
        p = f(E, math.log10(ratio(E)))
        c.segment(f(E, 0), p, color="muted", width=style.CONSTR, dash="dashed")
        c.point(p, color="accent", r=2.2)
        c.text(p, lab, pos=pos, gap=3.5, halo=True)

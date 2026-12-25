"""F4, Chapter 10, fig:bsl-lab-ratios. The modes (1, 1) to (5, 1) over (1, 1): ideal, frame drum, kettle drum, harmonics.

Top row: j_{n,1}/j_{1,1} for n = 1 to 5, 1, 1.340, 1.665, 1.980, 2.289 (asserted), as open circles. Second row: a
frame drum 40 cm across with a skin of 0.50 kg/m^2, estimated with the air load 2 rho/q on the skin, q = j_{n,1}/a and
rho = 1.2 kg/m^3: f is j_{n,1} times 1/sqrt(sigma + 2 rho a/j_{n,1}), giving 1, 1.376, 1.736, 2.087, 2.430 (asserted),
as grey dots. Third row: a kettle drum 66 cm across, measured by Christian et al. (1984) as quoted by Scott and
Morrison (2022), 1, 1.50, 1.98, 2.44, 2.91, as accent dots. Bottom row: the harmonic ratios 1, 1.5, 2, 2.5, 3 as
short grey lines, with faint lines through all four rows to compare. An x axis alone (xaxis() of _f4_10b) carries
f/f_11.
"""

from math import sqrt

from _f4_10 import zero
from _f4_10b import xaxis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

IDEAL = [zero(n, 1) / zero(1, 1) for n in range(1, 6)]
SIGMA, RHO, A = 0.50, 1.2, 0.20


def loaded(n):
    """The frequency of mode (n, 1) with the air of both sides on the skin, up to a common factor."""
    z = zero(n, 1)
    return z / sqrt(SIGMA + 2 * RHO * A / z)


FRAME = [loaded(n) / loaded(1) for n in range(1, 6)]
KETTLE = [1.0, 1.50, 1.98, 2.44, 2.91]
HARM = [1.0, 1.5, 2.0, 2.5, 3.0]
assert [round(v, 3) for v in IDEAL] == [1.0, 1.34, 1.665, 1.98, 2.289]
assert [round(v, 3) for v in FRAME] == [1.0, 1.376, 1.736, 2.087, 2.43]
ROWS = {"ideal": 2.8, "frame": 2.0, "kettle": 1.2, "harm": 0.4}

ALT = ("Four rows of five marks along an axis from 0.9 to 3.1. Top row, open circles, an ideal drum head: 1, 1.34, "
       "1.67, 1.98 and 2.29, bunching together. Second row, grey dots, a frame drum, estimated: 1, 1.38, 1.74, "
       "2.09 and 2.43, a little to the right of the ideal. Third row, filled dots, a kettle drum: 1, 1.50, 1.98, "
       "2.44 and 2.91. Bottom row, short grey lines, the harmonics 1, 1.5, 2, 2.5 and 3. Faint vertical lines "
       "through the harmonics show that the kettle drum lies close to them and the ideal head does not.")


@figure("f4-10-lab-ratios", size=(FULL, 2.0), alt=ALT)
def lab_ratios(c):
    f = ph.Frame(c, (0.9, 3.1), (0, 3.2), box=(0, 0, 4.0, 1.7))
    xaxis(c, f, 0.9, 3.1, [1, 1.5, 2, 2.5, 3], "f/f_{11}")
    for h in HARM:
        c.path([f(h, 0.15), f(h, 3.1)], color="light", width=style.GRID)
        c.path([f(h, ROWS["harm"] - 0.15), f(h, ROWS["harm"] + 0.15)], color="muted", width=style.VECTOR)
    for v in IDEAL:
        f.point(v, ROWS["ideal"], color="ink", hollow=True, r=1.9)
    for v in FRAME:
        f.point(v, ROWS["frame"], color="muted", r=1.9)
    for v in KETTLE:
        f.point(v, ROWS["kettle"], color="accent", r=1.9)
    c.text(f(0.9, ROWS["ideal"]), "ideal head", pos="left", size="small")
    c.text(f(0.9, ROWS["frame"]), "frame drum, estimated", pos="left", size="small")
    c.text(f(0.9, ROWS["kettle"]), "kettle drum", pos="left", size="small")
    c.text(f(0.9, ROWS["harm"]), "harmonics", pos="left", size="small")

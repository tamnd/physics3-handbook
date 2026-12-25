"""F4, Chapter 10, fig:bsl-lab-ratios. The modes (1, 1) to (5, 1) over (1, 1): ideal head, kettle drum, harmonics.

Top row: j_{n,1}/j_{1,1} for n = 1 to 5, 1, 1.340, 1.665, 1.980, 2.289 (asserted), as open circles. Middle row: a
kettle drum 66 cm across, measured by Christian et al. (1984) as quoted by Scott and Morrison (2022), 1, 1.50, 1.98,
2.44, 2.91, as accent dots. Bottom row: the harmonic ratios 1, 1.5, 2, 2.5, 3 as short grey lines, with faint lines
through all three rows to compare. An x axis alone (xaxis() of _f4_10b) carries f/f_11.
"""

from _f4_10 import zero
from _f4_10b import xaxis

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

IDEAL = [zero(n, 1) / zero(1, 1) for n in range(1, 6)]
KETTLE = [1.0, 1.50, 1.98, 2.44, 2.91]
HARM = [1.0, 1.5, 2.0, 2.5, 3.0]
assert [round(v, 3) for v in IDEAL] == [1.0, 1.34, 1.665, 1.98, 2.289]
ROWS = {"ideal": 2.0, "kettle": 1.2, "harm": 0.4}

ALT = ("Three rows of five marks along an axis from 0.9 to 3.1. Top row, open circles, an ideal drum head: 1, 1.34, "
       "1.67, 1.98 and 2.29, bunching together. Middle row, filled dots, a kettle drum: 1, 1.50, 1.98, 2.44 and "
       "2.91. Bottom row, short grey lines, the harmonics 1, 1.5, 2, 2.5 and 3. Faint vertical lines through the "
       "harmonics show that the kettle drum lies close to them and the ideal head does not.")


@figure("f4-10-lab-ratios", size=(FULL, 1.6), alt=ALT)
def lab_ratios(c):
    f = ph.Frame(c, (0.9, 3.1), (0, 2.4), box=(0, 0, 4.0, 1.3))
    xaxis(c, f, 0.9, 3.1, [1, 1.5, 2, 2.5, 3], "f/f_{11}")
    for h in HARM:
        c.path([f(h, 0.15), f(h, 2.3)], color="light", width=style.GRID)
        c.path([f(h, ROWS["harm"] - 0.15), f(h, ROWS["harm"] + 0.15)], color="muted", width=style.VECTOR)
    for v in IDEAL:
        f.point(v, ROWS["ideal"], color="ink", hollow=True, r=1.9)
    for v in KETTLE:
        f.point(v, ROWS["kettle"], color="accent", r=1.9)
    c.text(f(0.9, ROWS["ideal"]), "ideal head", pos="left", size="small")
    c.text(f(0.9, ROWS["kettle"]), "kettle drum", pos="left", size="small")
    c.text(f(0.9, ROWS["harm"]), "harmonics", pos="left", size="small")

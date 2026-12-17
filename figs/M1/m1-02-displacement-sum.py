"""M1, Chapter 2, fig:displacement-sum.

A drone flies 30 m east, then 40 m north, then climbs 12 m. The three legs, drawn head to tail, add to one
displacement of size sqrt(30^2 + 40^2 + 12^2) = 51.4 m, while the distance travelled is 82 m.
"""

import math

from phb.figlib import HALF, figure

LEGS = [(30.0, 0.0, 0.0), (0.0, 40.0, 0.0), (0.0, 0.0, 12.0)]
END = tuple(sum(v[k] for v in LEGS) for k in range(3))
assert abs(math.sqrt(sum(e * e for e in END)) - 51.42) < 0.01
assert sum(math.sqrt(sum(e * e for e in v)) for v in LEGS) == 82.0

ALT = ("Three arrows in space go head to tail: 30 m along x (east), 40 m along y (north), 12 m up along z. One "
       "longer arrow goes from the start to the end of the third arrow: the displacement of the whole trip.")


@figure("m1-02-displacement-sum", size=(HALF + 0.6, 2.4), view=(-60, 22), alt=ALT)
def displacement_sum(c):
    c.axes3((38.0, 48.0, 18.0), labels=(r"x\ \mathrm{(east)}", r"y\ \mathrm{(north)}", "z"))
    p = (0.0, 0.0, 0.0)
    names = [r"30\ \mathrm{m}", r"40\ \mathrm{m}", r"12\ \mathrm{m}"]
    pos = ["below", "below right", "right"]
    for v, name, ps in zip(LEGS, names, pos):
        q = tuple(p[k] + v[k] for k in range(3))
        c.segment3(p, q, color="ink", width=0.9, arrow=True)
        c.label(tuple((p[k] + q[k]) / 2 for k in range(3)), name, pos=ps, size="footnotesize")
        p = q
    c.segment3((0, 0, 0), END, color="accent", width=1.3, arrow=True)
    c.label(tuple(e * 0.5 for e in END), r"\Delta\mathbf{r}", pos="above left", color="accent")
    c.point((0, 0, 0), None)

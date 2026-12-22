"""T1, Chapter 3, fig:hwk-two-paths. Two paths between the same two states, with different work.

State 1 is at 1.0 L and 100 kPa, state 2 at 2.0 L and 200 kPa. (a) Up at 1.0 L to 200 kPa, then out at 200 kPa: the
gas does 200 J. (b) Out at 100 kPa to 2.0 L, then up: the gas does 100 J. The other path is dashed in each panel.
For a monatomic ideal gas the change of U is (3/2)(400 - 100) J = 450 J on both. Asserted: the areas and the change
of U.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S1, S2 = (1.0, 100.0), (2.0, 200.0)
UP, RIGHT = (1.0, 200.0), (2.0, 100.0)
assert (S2[0] - S1[0]) * UP[1] == 200.0 and (S2[0] - S1[0]) * RIGHT[1] == 100.0
assert 1.5 * (S2[0] * S2[1] - S1[0] * S1[1]) == 450.0

ALT = ("Two graphs of pressure in kilopascals, from 0 to 250, against volume in litres, from 0 to 2.5, each with "
       "state 1 at 1.0 litre and 100 kilopascals and state 2 at 2.0 litres and 200 kilopascals. (a) The path goes up "
       "from 1 to 200 kilopascals, then right to 2. The rectangle under its level part is tinted and marked 200 "
       "joules. (b) The path goes right from 1 to 2.0 litres, then up to 2. The rectangle under its level part is "
       "tinted and marked 100 joules. In each graph the other path is dashed.")


def panel(c, corner, other, work, h):
    f = ph.Frame(c, (0, 2.5), (0, 250), box=(0, 0, 2.2, 1.7))
    f.axes("V", "p", "L", "kPa", xticks=[0, 1, 2], yticks=[0, 100, 200], xticklabels=["0", "1.0", "2.0"],
           over=0.15)
    c.region([f(S1[0], 0), f(S1[0], corner[1]), f(S2[0], corner[1]), f(S2[0], 0)], color="accent")
    c.path([f(*S1), f(*other), f(*S2)], color="muted", width=style.CTRL, dash="dashed")
    c.path([f(*S1), f(*corner), f(*S2)], color="accent", width=style.CURVE)
    mid1 = [(a + b) / 2 for a, b in zip(S1, corner)]
    mid2 = [(a + b) / 2 for a, b in zip(corner, S2)]
    for m, p, q in ((mid1, S1, corner), (mid2, corner, S2)):
        d = [(b - a) * 0.08 for a, b in zip(p, q)]
        c.arrow(f(m[0] - d[0], m[1] - d[1]), f(m[0] + d[0], m[1] + d[1]), color="accent", width=style.CURVE)
    for (v, p), name, pos in ((S1, "1", "left"), (S2, "2", "above right")):
        f.point(v, p, color="ink", r=2.4)
        c.label(f(v, p), name, pos=pos, gap=3)
    c.label(f(1.5, h), work, pos="center")


@figure("t1-03-two-paths", size=(FULL, 2.3), panels=2, alt=ALT)
def two_paths(a, b):
    panel(a, UP, RIGHT, r"200\ \mathrm{J}", 150)
    a.caption = "up, then right"
    panel(b, RIGHT, UP, r"100\ \mathrm{J}", 50)
    b.caption = "right, then up"

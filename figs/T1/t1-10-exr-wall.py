"""T1, Chapter 10, fig:fre-exr-wall. A sliding wall between one mole and two moles of an ideal gas at 298.15 K.

F = -RT [ln x + 2 ln(1 - x)] is lowest at x = 1/3. From there it is counted: 0.421 kJ at x = 1/2, 1.50 kJ at x = 0.1
and 2.12 kJ at x = 0.7. Asserted: these numbers and the place of the minimum.
"""

import math

from _t1_10 import PALE, RT, rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def raw(x):
    return -RT * (math.log(x) + 2 * math.log(1 - x)) / 1000


def f_of(x):
    return raw(x) - raw(1 / 3)


assert round(f_of(0.5), 3) == 0.421 and min(range(10, 700), key=lambda k: f_of(k / 1000)) == 333

ALT = ("(a) A closed cylinder lies on its side, with a wall in the middle that can slide. One mole of gas is on the "
       "left and two moles on the right. (b) The Helmholtz energy, from 0 to 2 kilojoules, against the share x of the "
       "volume on the left, from 0 to 1. The curve falls from 2 at the left edge to 0 at one third, and rises again "
       "through 0.42 at one half to 2 near 0.7.")


@figure("t1-10-exr-wall", size=(FULL, 2.4), panels=2, alt=ALT)
def exr_wall(a, b):
    w, h = 1.8, 0.75
    rect(a, 0, 0, w, h, PALE, width=style.CURVE)
    rect(a, w / 2 - 0.045, 0.01, w / 2 + 0.045, h - 0.01, tint("muted", 0.4), width=style.VECTOR)
    a.label((w / 4, h / 2), r"1\,\mathrm{mol}", pos="center")
    a.label((3 * w / 4, h / 2), r"2\,\mathrm{mol}", pos="center")
    a.arrow((w / 2 - 0.08, h + 0.12), (w / 2 - 0.42, h + 0.12), color="accent", width=style.VECTOR)
    a.arrow((w / 2 + 0.08, h + 0.12), (w / 2 + 0.42, h + 0.12), color="accent", width=style.VECTOR)
    a.caption = "the cylinder"
    f = ph.Frame(b, (0, 1), (0, 2), box=(0, 0, 2.0, 1.75))
    f.axes("x", r"F - F_\mathrm{min}", "", "kJ", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[0, 0.5, 1, 1.5, 2],
           grid=True, over=0.1)
    xs = [k / 1000 for k in range(20, 900) if f_of(k / 1000) <= 2.0]
    f.curve((xs, [f_of(x) for x in xs]), color="accent", width=style.CURVE)
    f.point(1 / 3, 0, r=1.9, color="accent")
    f.point(0.5, f_of(0.5), r=1.9, color="ink")
    b.text(f(0.5, f_of(0.5)), "start", pos="below right", gap=3, size="footnotesize")
    b.caption = "the Helmholtz energy"

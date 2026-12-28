"""R1, Chapter 6, fig:twn-trip, ex:twn-ages and interactive/twn-trip. The trip on the diagram of the Earth, in years and
light years.

The twin at home rests on the ct axis from 0 to 10, with a dot at each of its years. The star is dashed at x = 4. The
traveller goes out at 0.8c to the turn (4, 5) and back to the meeting (0, 10) (traveller of _r1_06), with a dot at each
of its years, numbered 1 to 5; its year 6 is the meeting. The years of the traveller are 2.13 times as far apart on the
paper as those at home, yet there are only 6 of them.
"""

from _r1_05 import axes_st, ticks_st
from _r1_06 import CT_MEET, D, traveller

from phb.figlib import figure, style

TOP = CT_MEET + 0.6

ALT = ("A spacetime diagram of the Earth, with x across from 0 to 4 light years and c t up from 0 to 10 years. The "
       "world line of the twin at home runs up the time axis, with a dot at each year from 1 to 10. A dashed "
       "upright line at x equal to 4 is the star. The world line of the traveller leans out to the star at 5 years "
       "and back to the time axis at 10 years. Dots on it, numbered 1 to 5, mark the years of the traveller; they "
       "are farther apart than the dots at home, and the meeting is the sixth.")


@figure("r1-06-trip", size=(3.0, 3.6), alt=ALT)
def trip(c):
    c.view(-2.0, 8.0, -1.2, TOP + 1.0)
    axes_st(c, -0.4, 4.8, -0.4, TOP, xname="", yname="")
    c.text((5.05, 0.0), "$x$ (light years)", pos="right", gap=3)
    c.text((0.0, TOP + 0.25), "$ct$ (years)", pos="right", gap=4)
    ticks_st(c, xs=(1, 2, 3, 4), ys=(2, 4, 6, 8, 10))
    c.path([(D, -0.2), (D, TOP)], color="ink", width=style.CTRL, dash="dashed")
    c.text((D, TOP), "star", pos="above", gap=2)
    c.path([(0.0, 0.0), (0.0, CT_MEET)], color="ink", width=style.VECTOR)
    c.path([traveller(0), traveller(3), traveller(6)], color="accent", width=style.VECTOR)
    for k in range(1, 11):
        c.point((0.0, float(k)), color="ink", r=1.7)
    for k in range(1, 6):
        p = traveller(k)
        c.point(p, color="accent", r=2.2)
        c.label(p, str(k), pos="below right" if k <= 3 else "above right", color="accent", gap=3)
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.point((0.0, CT_MEET), color="ink", r=2.2)
    c.text((D, 5.0), "traveller", pos="above right", color="accent", gap=5)
    c.text((0.0, 9.0), "Earth", pos="left", gap=4)

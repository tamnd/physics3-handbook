"""R1, Chapter 6, fig:twn-jump and der:twn-jump. The lines of simultaneity of the traveller on the diagram of the Earth,
in years and light years.

The trip of fig:twn-trip. From each year k of the traveller a dashed line of one time of the frame of that leg runs back
to the time axis (home_now of _r1_06): slope 0.8 on the way out, reaching 0.6, 1.2 and 1.8 years; slope -0.8 on the
way back, reaching 8.2, 8.8 and 9.4 years, and 10 at the meeting. Both lines pass the turn (4, 5), where the reading
swings from 1.8 to 8.2 years. A double arrow left of the axis spans the 6.4 years between them. The readings are
written left of the axis, so the axis carries no tick numbers apart from those of x.
"""

from _r1_05 import axes_st, ticks_st
from _r1_06 import BETA, CT_MEET, CT_TURN, D, home_now, traveller

from phb.figlib import figure, style

TOP = CT_MEET + 0.6
OUT = (1, 2, 2.999999)
BACK = (3, 4, 5)
assert abs(home_now(BACK[0]) - home_now(OUT[-1]) - 2 * BETA * D) < 1e-5

ALT = ("A spacetime diagram of the Earth, with x across from 0 to 4 light years and c t up from 0 to 10 years, "
       "showing the trip of the twins. From each year of the traveller a dashed line runs back to the time axis. "
       "On the way out the lines fall to the left and reach the axis at 0.6, 1.2 and 1.8 years. On the way back "
       "they rise to the left and reach it at 8.2, 8.8 and 9.4 years. Two dashed lines leave the turn at 4 light "
       "years and 5 years, one down to 1.8 and one up to 8.2. A double arrow beside the axis spans the gap between "
       "1.8 and 8.2 and is labelled 6.4 years.")


@figure("r1-06-jump", size=(3.0, 3.6), alt=ALT)
def jump(c):
    c.view(-4.8, 7.0, -1.2, TOP + 1.0)
    axes_st(c, -0.4, 4.6, -0.4, TOP, xname="", yname="")
    c.text((4.85, 0.0), "$x$ (light years)", pos="right", gap=3)
    c.text((0.0, TOP + 0.25), "$ct$ (years)", pos="right", gap=4)
    ticks_st(c, xs=(1, 2, 3, 4), ys=())
    c.path([(0.0, 0.0), (0.0, CT_MEET)], color="ink", width=style.VECTOR)
    c.path([traveller(0), traveller(3), traveller(6)], color="accent", width=style.VECTOR)
    for k in OUT + BACK:
        p = traveller(k)
        t = home_now(k)
        c.path([p, (0.0, t)], color="accent", width=style.CTRL, dash="dashed")
        c.point(p, color="accent", r=2.0)
        c.tick((0.0, t), (1, 0))
        c.label((0.0, t), f"{t:.1f}", pos="left", size="footnotesize", gap=2.6)
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.point((0.0, CT_MEET), color="ink", r=2.2)
    c.label((0.0, CT_MEET), "10", pos="left", size="footnotesize", gap=2.6)
    lo, hi = home_now(OUT[-1]), home_now(BACK[0])
    c.path([(-1.9, lo), (-1.9, hi)], color="ink", width=style.CTRL, arrow="<->")
    c.text((-1.9, 0.5 * (lo + hi)), "6.4 years", pos="left", gap=3)
    c.text(traveller(4.5), "traveller", pos="above right", color="accent", gap=4)

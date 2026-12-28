"""R1, Chapter 6, fig:twn-opening. Two drawings of the trip of the twins, in years and light years.

(a) The diagram of the Earth (D, BETA, CT_TURN, CT_MEET of _r1_06): the twin at home on the ct axis from 0 to 10, the
star dashed at x = 4, and the traveller out to the turn (4, 5) and back to the meeting (0, 10). The clocks read 10 and
6 years at the meeting.
(b) The drawing that the traveller would make if the traveller were at rest all the way: (a) reflected, with the
traveller on the time axis and the Earth bent out to x = -4 and back. It would give the readings the other way round.
Both panels have one scale on both axes.
"""

from _r1_05 import axes_st, ticks_st
from _r1_06 import BETA, CT_MEET, CT_TURN, D

from phb.figlib import FULL, figure, style

TOP = CT_MEET + 0.6
assert abs(BETA * 1.5 - 1.2) < 1e-12 and abs(BETA * (CT_MEET - 8.5) - 1.2) < 1e-12

ALT = ("Two spacetime diagrams side by side, in years and light years. In the first, the diagram of the Earth, the "
       "world line of the twin at home runs straight up the time axis from 0 to 10 years. A dashed upright line at "
       "x equal to 4 is the star. The world line of the traveller leaves the origin, leans to the right up to the "
       "star at 5 years, and leans back to meet the twin at home at 10 years. The straight line is labelled 10 "
       "years and the bent line 6 years. The second drawing is the mirror image: the traveller runs straight up "
       "the time axis and is labelled 10 years, while the world line of the Earth leans out to the left to x "
       "equal to minus 4 and back, and is labelled 6 years.")


@figure("r1-06-opening", size=(FULL, 3.3), panels=2, alt=ALT)
def opening(a, b):
    for c, s in ((a, 1.0), (b, -1.0)):
        if s > 0:
            c.view(-2.0, 8.6, -1.2, TOP + 1.0)
            axes_st(c, -0.4, 4.6, -0.4, TOP, xname="", yname="")
            c.text((4.85, 0.0), "$x$ (light years)", pos="right", gap=3)
            ticks_st(c, xs=(2, 4), ys=(2, 4, 6, 8, 10))
        else:
            c.view(-5.4, 5.2, -1.2, TOP + 1.0)
            axes_st(c, -4.6, 0.4, -0.4, TOP, xname="", yname="")
            c.text((0.65, 0.0), "$x$ (light years)", pos="right", gap=3)
            ticks_st(c, xs=(-4, -2), ys=(2, 4, 6, 8, 10), ylabels=False)
        c.text((0.0, TOP + 0.25), "$ct$ (years)", pos="right", gap=4)
        home = "ink" if s > 0 else "accent"
        away = "accent" if s > 0 else "ink"
        c.path([(0.0, 0.0), (0.0, CT_MEET)], color=home, width=style.VECTOR)
        c.path([(0.0, 0.0), (s * D, CT_TURN), (0.0, CT_MEET)], color=away, width=style.VECTOR)
        if s > 0:
            c.path([(D, -0.2), (D, TOP)], color="ink", width=style.CTRL, dash="dashed")
            c.text((D, TOP), "star", pos="above", gap=2)
        c.point((0.0, 0.0), color="ink", r=2.2)
        c.point((0.0, CT_MEET), color="ink", r=2.2)
        if s > 0:
            c.text((D, CT_TURN), "traveller", pos="right", color=away, gap=5)
        else:
            c.text((s * 1.2, 1.5), "Earth", pos="below left", color=away, gap=3)
        c.text((s * 1.2, 8.5), "6 years", pos="above right" if s > 0 else "above left", color=away, gap=3)
        c.text((0.0, 0.7 * CT_MEET), "10 years", pos="left" if s > 0 else "right", color=home, gap=4)
        c.text((0.0, 0.3 * CT_MEET), "Earth" if s > 0 else "traveller", pos="left" if s > 0 else "right",
               color=home, gap=4)
    a.caption = "the diagram of the Earth"
    b.caption = "the traveller at rest"

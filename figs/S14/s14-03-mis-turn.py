"""S14, Chapter 3, fig:acc-mis-turn. A ball rolled up a straight ramp and back (made up; _s14_03b.TURN).

The axis x points up the ramp. v0 = +1.2 m/s and a = -0.4 m/s^2 for 6 s, so v = 1.2 m/s - (0.4 m/s^2) t. The ball
slows down for 3 s, stops for an instant at 3 s, and then speeds up down the ramp. The slope of the graph, the
acceleration, is -0.4 m/s^2 the whole time, also at the instant when v = 0.
"""

from _s14_03b import TURN_A, TURN_T, TURN_V0

from phb.figlib import figure, style
from phb.figlib import physics as ph

T_TURN = round(-TURN_V0 / TURN_A, 9)
assert T_TURN == 3.0

ALT = ("A graph of velocity v from -1.2 to 1.2 m/s against time t from 0 to 6 s. A straight line falls from 1.2 m/s "
       "at 0 s through zero at 3 s to -1.2 m/s at 6 s. An open dot at 3 s is marked v = 0 and slope -0.4 m/s "
       "squared. The part from 0 to 3 s is marked v > 0, a < 0: slows down. The part from 3 s to 6 s is marked "
       "v < 0, a < 0: speeds up. A small triangle on the line from 5 s to 6 s shows a fall of 0.4 m/s in 1 s.")


@figure("s14-03-mis-turn", size=(4.6, 2.1), aspect="auto", alt=ALT)
def turn(c):
    f = ph.Frame(c, (0, 6.6), (-1.5, 1.5))
    f.axes("t", "v", "s", "m/s", xticks=range(7), yticks=[-1.2, -0.8, -0.4, 0, 0.4, 0.8, 1.2],
           xticklabels=["", "1", "2", "3", "4", "5", "6"],
           yticklabels=["-1.2", "-0.8", "-0.4", "0", "0.4", "0.8", "1.2"], xat=0, over=(0.15, 0.1))
    f.curve(lambda t: TURN_V0 + TURN_A * t, 0, TURN_T, color="accent")
    # the slope triangle from 5 s to 6 s
    c.path([f(5, TURN_V0 + 5 * TURN_A), f(6, TURN_V0 + 5 * TURN_A), f(6, TURN_V0 + 6 * TURN_A)], color="ink",
           width=style.CTRL)
    c.label(f(5.5, TURN_V0 + 5 * TURN_A), r"1\,\mathrm{s}", pos="above", gap=2)
    c.label(f(6, TURN_V0 + 5.5 * TURN_A), r"-0.4\,\mathrm{m/s}", pos="right", gap=3)
    f.point(T_TURN, 0, hollow=True, r=2.2)
    c.label(f(T_TURN, 0), r"v = 0,\ \text{slope } {-0.4}\,\mathrm{m/s^2}", pos="above right", gap=4)
    c.text(f(1.5, TURN_V0 + 1.5 * TURN_A), r"$v > 0$, $a < 0$: slows down", pos="above right", gap=4)
    c.text(f(4.5, TURN_V0 + 4.5 * TURN_A), r"$v < 0$, $a < 0$: speeds up", pos="below left", gap=4)

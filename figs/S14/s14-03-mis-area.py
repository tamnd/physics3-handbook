"""S14, Chapter 3, fig:acc-mis-area. A walk to a shop and back (made up; _s14_03b.WALK).

The velocity is +1.5 m/s for 40 s and then -1.5 m/s for 40 s; the change of direction is drawn as a sudden jump. The
area above the time axis is +60 m and the area below it is -60 m. The displacement is the sum with signs, 0 m; the
distance travelled is the sum of the sizes, 120 m.
"""

from _s14_03b import WALK_OUT, WALK_T, WALK_V

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of velocity v from -2 to 2 m/s against time t from 0 to 80 s. The line is flat at 1.5 m/s from 0 to "
       "40 s, drops at 40 s, and is flat at -1.5 m/s from 40 s to 80 s. The rectangle above the time axis is shaded "
       "and marked +60 m. The rectangle below it is grey and marked -60 m. Words beside the graph give the "
       "displacement as 60 m - 60 m = 0 and the distance as 60 m + 60 m = 120 m.")


@figure("s14-03-mis-area", size=(4.6, 1.9), aspect="auto", alt=ALT)
def area(c):
    f = ph.Frame(c, (0, 86), (-2, 2))
    f.axes("t", "v", "s", "m/s", xticks=[0, 20, 40, 60, 80], xticklabels=["", "20", "40", "60", "80"], yticks=[-1.5, 0, 1.5],
           yticklabels=["-1.5", "0", "1.5"], xat=0, over=(3, 0.15))
    t1, t2 = WALK_T, 2 * WALK_T
    c.region([f(0, 0), f(t1, 0), f(t1, WALK_V), f(0, WALK_V)], color="accent", k=0.6)
    c.region([f(t1, 0), f(t2, 0), f(t2, -WALK_V), f(t1, -WALK_V)], color="muted", k=0.55)
    f.curve(([0, t1, t1, t2], [WALK_V, WALK_V, -WALK_V, -WALK_V]), color="accent")
    c.label(f(t1 / 2, WALK_V / 2), rf"+{WALK_OUT:.0f}\,\mathrm{{m}}", pos="center")
    c.label(f(1.5 * t1, -WALK_V / 2), rf"-{WALK_OUT:.0f}\,\mathrm{{m}}", pos="center")
    c.text(f(97, 1.0), r"displacement:", pos="right")
    c.label(f(97, 0.45), r"60\,\mathrm{m} - 60\,\mathrm{m} = 0", pos="right")
    c.text(f(97, -0.45), r"distance:", pos="right")
    c.label(f(97, -1.0), r"60\,\mathrm{m} + 60\,\mathrm{m} = 120\,\mathrm{m}", pos="right")

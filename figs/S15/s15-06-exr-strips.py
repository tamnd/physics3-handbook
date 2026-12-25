"""S15, Chapter 6, fig:imp-exr-strips (exr:imp-strips), from data/M1/nhtsa-crash-pulse (NHTSA test 10146), with
forward positive. The acceleration of the right primary sensor (the channel of fig:imp-crash-pulse) from 0 to
0.100 s: the readings every 1 ms as a thin grey line, and the ten means over strips of 10 ms (MEANS of _s15_06c.py)
as shaded bars that hang down from zero. The x axis is at the bottom of the range, so that the tick numbers meet
no bar; a thin line marks a = 0. No grid.
"""

from _s15_06c import A_MS, MEANS, T_MS

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert MEANS[6] == -370 and len(MEANS) == 10 and len(T_MS) == 101

ALT = ("A graph of the acceleration a in metres per second squared, from minus 400 to 0, against time t in "
       "seconds, from 0 to 0.1. A thin grey line wiggles down from zero to a lowest point near minus 390 at about "
       "0.066 seconds and comes back near zero at 0.1 seconds. Ten shaded bars, each 0.01 seconds wide, hang down "
       "from zero and follow the line; the deepest bar is from 0.06 to 0.07 seconds, and the last bar is "
       "short.")


@figure("s15-06-exr-strips", size=(3.5, 1.9), alt=ALT)
def strips(c):
    f = ph.Frame(c, (0, 0.1), (-420, 40), box=(0, 0, 2.9, 1.5))
    f.axes("t", "a", xunit="s", yunit="m/s^2", xticks=[0, 0.02, 0.04, 0.06, 0.08, 0.1],
           yticks=[-400, -300, -200, -100, 0], grid=False)
    for k, m in enumerate(MEANS):
        bar = [f(0.01 * k, 0), f(0.01 * (k + 1), 0), f(0.01 * (k + 1), m), f(0.01 * k, m)]
        c.region(bar, color="accent", k=0.75)
        c.path(bar, color="accent", width=style.CTRL, closed=True)
    c.path([f(0, 0), f(0.1, 0)], color="ink", width=style.CONSTR)
    f.curve(([t / 1000 for t in T_MS], A_MS), color="muted", width=style.CTRL)

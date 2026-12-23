"""S14, Chapter 9, fig:wgt-exr-lab-down (exr:wgt-lab-down, SIMULATED). The record of a phone that lies flat, screen up,
on the floor of a lift that rides down six floors of 3.0 m (DOWN of _s14_09c, default_rng(919)). (a) The 500 readings
of the acceleration against the time, joined by a thin line, with the numbers 1 to 5 of the stages: at rest, the dip
of the speeding up downward, steady, the bump of the slowing, at rest. (b) The 20 readings of the air pressure, each a
mean over one second, drawn at the middle of its second.
"""

from _s14_09c import DOWN_A, DOWN_END, DOWN_P, DOWN_TA, DOWN_WIN

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert len(DOWN_TA) == 500 and len(DOWN_P) == 20 and -1.2 < DOWN_A.min() and DOWN_A.max() < 1.2
assert 100895 < DOWN_P.min() and DOWN_P.max() < 101125

ALT = ("Two graphs, one above the other, against the time in seconds from 0 to 20. (a) The acceleration in metres "
       "per second squared, from minus 1.2 to 1.2. A thin jagged line stays near 0 until 3 seconds, dips to a flat "
       "bottom near minus 0.85, comes back to near 0 at about 6 seconds, stays near 0 until about 13 seconds, rises "
       "to a flat top near 0.8, and comes back to near 0 at about 16 seconds. The five parts are numbered 1 to 5. "
       "(b) The air pressure in pascals, from 100880 to 101140. Twenty dots stay at 100905 for 3 seconds, rise along "
       "a nearly straight line, and level off near 101117 after about 15 seconds.")

STAGES = [("rest", 0.45), ("first", 0.35), ("steady", 0.45), ("last", -0.42), ("after", 0.45)]


@figure("s14-09-exr-lab-down", size=(4.8, 3.4), panels=2, cols=1, aspect="auto", share=False, alt=ALT)
def lab_down(a, b):
    for p in (a, b):
        p.view(-0.55, 4.65, -0.32, 1.47)       # one window for both panels, so that the time axes line up
    f = ph.Frame(a, (0, DOWN_END + 0.5), (-1.2, 1.2), box=(0.0, 0.0, 3.9, 1.2))
    f.axes("t", "a", "s", "m/s^2", xticks=range(0, 21, 2), yticks=[-1, -0.5, 0, 0.5, 1], over=(0.05, 0.08))
    a.path([f(t, v) for t, v in zip(DOWN_TA, DOWN_A)], color="ink!45", width=style.CONSTR)
    for i, (k, y) in enumerate(STAGES, 1):
        t0, t1 = DOWN_WIN[k]
        a.text(f((t0 + t1) / 2, y), str(i), pos="center")

    g = ph.Frame(b, (0, DOWN_END + 0.5), (100880, 101140), box=(0.0, 0.0, 3.9, 1.2))
    g.axes("t", "p", "s", "Pa", xticks=range(0, 21, 2), yticks=[100900, 101000, 101100], over=(0.05, 0.08))
    for k, p in enumerate(DOWN_P):
        b.point(g(k + 0.5, p), color="accent", r=1.9)

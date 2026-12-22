"""S14, Chapter 7, fig:snd-bolt-speed. Bolt in the 100 m final in Berlin in 2009 (data/S14/berlin-2009-100m, Graubner
and Nixdorf 2011): the mean speed of each of the first six 10 m stretches (10 m over its time, the first from the
push at 0.146 s), plotted at the middle of its time from the gun. Error bars from 0.02 s on each split time (0.02 s
for the first stretch, where the push time is known to 0.001 s; 0.04 s for the others). The line is the model of
ex:snd-bolt: a constant acceleration of 6.652 m/s^2 from rest at the push to the 10 m mark at 1.88 s, where it
reaches 11.53 m/s (in the accent). Speeds in m/s against the time in s.
"""

from _s14_07b import BOLT_A, BOLT_EV, BOLT_MID, BOLT_REACT, BOLT_SPLITS, BOLT_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

N = 6
T10 = BOLT_SPLITS[0]
assert f"{BOLT_A * (T10 - BOLT_REACT):.2f}" == "11.53"

ALT = ("A graph of the speed v in metres per second, from 0 to 14, against the time t from the gun in seconds, from "
       "0 to 6. Six dots with error bars: near 5.8 at about 1 s, 10.0 at about 2.4 s, then 11.1, 11.6, 12.1 and "
       "12.2, rising more and more slowly. A straight line starts at zero speed at 0.15 s and rises through the "
       "first dot to 11.5 at 1.88 s, marked constant a. A dashed vertical line at 1.88 s is marked 10 m. The second "
       "dot lies well below the top of the line.")


@figure("s14-07-bolt-speed", size=(4.6, 2.3), aspect="auto", alt=ALT)
def bolt_speed(c):
    f = ph.Frame(c, (0, 6), (0, 14), box=(0.0, 0.0, 3.6, 1.9))
    f.axes("t", "v", "s", "m/s", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 2, 4, 6, 8, 10, 12, 14],
           over=(0.1, 0.08))
    c.path([f(T10, 0), f(T10, 14)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(T10, 1.0), "10 m", pos="right", gap=3)
    f.curve(lambda t: BOLT_A * (t - BOLT_REACT), BOLT_REACT, T10, color="accent", width=style.CURVE)
    f.errorbars(BOLT_MID[:N], BOLT_V[:N], yerr=BOLT_EV[:N], r=1.8)
    c.text(f(1.55, 12.5), "constant $a$", pos="left", gap=4, color="accent")

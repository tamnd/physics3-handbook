"""S15, Chapter 10, fig:rot-exr-spin-data (exr:rot-spin-data). Simulated readings of the angular velocity of a
bicycle wheel that runs down, every 2.0 s from 0 to 10 s, as points with no line. The time axis runs on to 30 s so
that a reader can draw the line on to the stop (about 26 s for the fit of _s15_10c).
"""

from _s15_10c import SPN_STOP, SPN_T, SPN_W

from phb.figlib import figure
from phb.figlib import physics as ph

assert SPN_T == (0.0, 2.0, 4.0, 6.0, 8.0, 10.0) and SPN_W == (12.1, 11.0, 10.2, 9.3, 8.3, 7.5)
assert 25 < SPN_STOP < 28     # the stop lies inside the time axis

ALT = ("A graph of the angular velocity omega in radians per second, from 0 to 14, against the time t in seconds, "
       "from 0 to 30. Six points fall from 12.1 at time 0 to 7.5 at 10 seconds, at 11.0, 10.2, 9.3 and 8.3 between, "
       "close to a straight line. No line is drawn, and the rest of the graph, from 10 to 30 seconds, is empty.")


@figure("s15-10-exr-spin-data", size=(3.6, 1.9), alt=ALT)
def spin_data(c):
    f = ph.Frame(c, (0, 30), (0, 14), box=(0, 0, 2.9, 1.45))
    f.axes("t", r"\omega", "s", "rad/s", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 4, 8, 12],
           over=(0.15, 0.12))
    for t, w in zip(SPN_T, SPN_W):
        f.point(t, w, r=2.0)

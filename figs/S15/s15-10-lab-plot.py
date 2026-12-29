"""S15, Chapter 10, fig:rot-lab-plot (sec:rot-gyroscope-lab). The simulated readings of tbl:rot-lab-readings, the
angular velocity of a lazy Susan that slows down by itself, as points every 2.0 s from 0 to 18 s, with the
least-squares line of _s15_10d drawn from the let-go to its stop at 21.0 s.
"""

from _s15_10d import LAB_A, LAB_B, LAB_STOP, LAB_T, LAB_W

from phb.figlib import figure
from phb.figlib import physics as ph

assert len(LAB_T) == 10 and LAB_T[-1] == 18.0 and LAB_W[0] == 4.17 and LAB_W[-1] == 0.57
assert 20.9 < LAB_STOP < 21.1 and -0.201 < LAB_A < -0.199

ALT = ("A graph of the angular velocity omega z in radians per second, from 0 to 5, against the time t in seconds, "
       "from 0 to 24. Ten simulated readings fall from 4.17 at time 0 to 0.57 at 18 seconds, one every 2 seconds. A straight "
       "line runs through them, from 4.20 at time 0 down to zero at 21.0 seconds.")


@figure("s15-10-lab-plot", size=(3.6, 1.9), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (0, 24), (0, 5), box=(0, 0, 2.9, 1.45))
    f.axes("t", r"\omega_z", "s", "rad/s", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[0, 1, 2, 3, 4, 5],
           over=(0.15, 0.12))
    f.curve(lambda t: LAB_B + LAB_A * t, 0, LAB_STOP, color="accent")
    for t, w in zip(LAB_T, LAB_W):
        f.point(t, w, r=2.0)

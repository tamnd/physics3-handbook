"""M2, Chapter 3, fig:rsn-lab-ring. The ring-down of the glass after a tap: simulated readings, not a measurement.

ln a of the 31 readings of data/M2/rsn-glass-resonance/extract/ring.csv, every 0.05 s from 0 to 1.50 s, and the
straight line fitted to the 21 points with t <= 1.00 s (each with the error 0.02): slope -2.812 1/s, intercept -0.007.
The open dots after 1.00 s are left out of the fit: the noise of the room (0.004 in the model) adds a few per cent to
them. A fit of all 31 points gives the slope -2.809 1/s. Q = pi f0/|slope| = pi x 810.0 Hz/(2.812 1/s) = 905.
"""

import numpy as np
from _m2_03b import A_RING, FIT_RING, T_S

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Simulated readings. A graph of the natural logarithm of the amplitude, from minus 5 to 0.5, against the "
       "time after the tap, from 0 to 1.5 seconds. Twenty-one filled dots up to 1 second lie on a falling "
       "straight line from 0 to about minus 2.8. Ten open dots after 1 second, left out of the fit, lie close to "
       "the line drawn on to 1.5 seconds.")


@figure("m2-03-lab-ring", size=(FULL, 2.5), alt=ALT)
def lab_ring(c):
    f = ph.Frame(c, (0, 1.5), (-5, 0.5), box=(0, 0, 8.4, 3.0))
    f.axes(r"t", r"\ln a", xunit="s", xticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5], yticks=[-5, -4, -3, -2, -1, 0],
           over=0.2)
    f.fit_line(FIT_RING, 0, 1.5, color="muted", width=style.CTRL)
    for t, a in zip(T_S, A_RING, strict=True):
        f.point(t, float(np.log(a)), color="accent", r=1.8, hollow=t > 1.0001)
    c.label(f(0.55, FIT_RING(0.55)), r"\text{slope } {-2.81}\ \mathrm{s^{-1}}", pos="above right", gap=6)

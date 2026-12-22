"""S14, Chapter 6, fig:fst-exr-air-track. The glider of exr:fst-air-track: its velocity against the time, every
0.25 s from 0 to 2.0 s, with error bars of 0.003 m/s (SIMULATED readings, simulate_glider of _s14_06c: a true
acceleration of -0.012 m/s^2 from 0.452 m/s, a normal scatter of 0.003 m/s, default_rng(637)). The velocity axis runs
from 0.42 to 0.46 m/s, not from zero, so that the slow fall shows. No line: the problem asks the reader to lay one.
"""

from _s14_06c import GLIDE_SD, GLIDE_T, GLIDE_V

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the velocity v in m/s, from 0.42 to 0.46, against the time t in s, from 0 to 2.0. Nine dots with "
       "short error bars, every 0.25 s. They start near 0.451 and fall slowly and not quite evenly to near 0.429 at "
       "2.0 s.")


@figure("s14-06-exr-air-track", size=(4.6, 2.2), aspect="auto", alt=ALT)
def air_track(c):
    f = ph.Frame(c, (0, 2.0), (0.42, 0.46), box=(0.0, 0.0, 3.4, 1.8))
    f.axes("t", "v", "s", "m/s", xticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0],
           xticklabels=["0", "", "0.5", "", "1.0", "", "1.5", "", "2.0"],
           yticks=[0.42, 0.43, 0.44, 0.45, 0.46], over=(0.12, 0.1))
    f.errorbars(GLIDE_T, GLIDE_V, yerr=GLIDE_SD, color="accent", r=1.8, cap=3.0)

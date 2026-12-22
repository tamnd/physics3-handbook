"""E3, Chapter 1, fig:lit-io-delay. How late the eclipses of Io come across one synodic period of Jupiter.

The extra light time from Jupiter to the Earth, (d(t) - 4.203 au)/c, t days after Jupiter is opposite the Sun, for
circular orbits (_e3_01.io_delay): zero at opposition, 16.6 min at conjunction, 199 days later, and zero again after the
synodic period of 398.9 d (asserted in _e3_01). The steepest slope, 13.9 s per orbit of Io (the distance grows at 27.3 km/s), comes 87 days after opposition.
The shaded weeks round conjunction, when Jupiter is too close to the Sun in the sky, have no eclipses to time.
"""

import numpy as np

from _e3_01 import T_SYN, io_delay
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

T = np.linspace(0.0, T_SYN, 400)
SLOPE = np.max(np.gradient(io_delay(T), T)) * 1.769
assert round(SLOPE, 1) == 13.9                     # seconds per orbit of Io (ex:lit-io)

ALT = ("A graph of the delay of the eclipses of Io in minutes against the days since Jupiter was opposite the Sun, "
       "from 0 to 400. The curve starts at zero, rises along an S shape to 16.6 minutes at about day 200 and falls "
       "back to zero at day 399. A shaded band round day 200 marks the weeks when Jupiter is too near the Sun to see.")


@figure("e3-01-io-delay", size=(FULL * 0.8, 2.2), alt=ALT)
def delay(c):
    f = ph.Frame(c, (0.0, 400.0), (0.0, 18.0), box=(0.0, 0.0, 7.0, 3.4))
    f.axes("t", r"\Delta t", "d", "min", xticks=[0, 100, 200, 300, 400], yticks=[0, 5, 10, 15])
    c.region([f(T_SYN / 2 - 30, 0), f(T_SYN / 2 + 30, 0), f(T_SYN / 2 + 30, 18), f(T_SYN / 2 - 30, 18)],
             color="muted", k=0.85)
    f.curve((T, io_delay(T) / 60))
    f.point(T_SYN / 2, io_delay(T_SYN / 2) / 60, r"16.6\ \mathrm{min}", pos="above right", color="accent")

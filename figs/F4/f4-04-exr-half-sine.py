"""F4, Chapter 4, fig:dlt-exr-half-sine. How short a push must be to count as a kick.

The factor |F~(omega_0)|/J = |cos(omega_0 tau/2)|/|1 - (omega_0 tau/pi)^2| of exr:dlt-half-sine-ring for half a sine
of the length tau on the mode at 880 Hz (ink), for tau from 0 to 2.5 ms. The dots (accent) mark tau = 0.10, 0.30
and 1.0 ms, where it is 0.99278, 0.93638 and 0.44326 (asserted); the hollow dot marks tau = 1.5/880 Hz = 1.705 ms,
where it is zero.
"""

import numpy as np
from _f4_04 import halfsine_spec

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

NU = 880.0
TAU = np.linspace(0, 2.5e-3, 1001)
DOTS = (0.1e-3, 0.3e-3, 1.0e-3)
for tau, want in zip(DOTS, (0.99278, 0.93638, 0.44326), strict=True):
    assert round(float(halfsine_spec(NU, tau)), 5) == want
ZERO = 1.5 / NU
assert round(ZERO * 1e3, 3) == 1.705 and float(halfsine_spec(NU, ZERO)) < 1e-12

ALT = ("A curve against the length of the push from 0 to 2.5 milliseconds. It starts at 1, stays near 1 for "
       "pushes much shorter than a period, falls through 0.44 at 1 millisecond to zero at 1.705 milliseconds, then "
       "rises a little to about 0.07. Dots mark the pushes of 0.1, 0.3 and 1 millisecond.")


@figure("f4-04-exr-half-sine", size=(WIDE, 1.8), alt=ALT)
def exr_half_sine(c):
    f = ph.Frame(c, (0, 2.5), (0, 1.1), box=(0, 0, 3.6, 1.6))
    f.axes("\\tau", "|\\tilde{F}(\\omega_0)|/J", xunit="ms", xticks=[0, 0.5, 1, 1.5, 2, 2.5],
           xticklabels=["0", "", "1", "", "2", ""], yticks=[0, 0.25, 0.5, 0.75, 1],
           yticklabels=["0", "", "0.5", "", "1"], grid=False)
    f.curve((TAU * 1e3, halfsine_spec(NU, TAU)), color="ink", width=style.CURVE)
    for tau in DOTS:
        f.point(tau * 1e3, float(halfsine_spec(NU, tau)), r=1.8, hollow=False, color="accent")
    f.point(ZERO * 1e3, 0.0, r=1.8, hollow=True, color="ink")
    c.label(f(ZERO * 1e3, 0.0), "1.705", pos="above", size="small")

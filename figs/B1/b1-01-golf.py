"""B1, Chapter 1, fig:kck-golf. A golf drive at 70 m/s and 10 degrees, computed by RK4 with the equations of motion
of the text, with backspin (C_D = 0.256, C_L = 0.164, the values that Crabill et al. (2018) computed at a spin
parameter of 0.15) and with no spin (C_D = 0.247, their value for a ball with no spin). The coefficients are held fixed
along the path, a model: on a real drive they change as the ball slows. The ball is m = 0.0459 kg and d = 0.04267 m.
The asserts check the ranges and heights of the text."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import fly, kick_rhs, start  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, V0, EL = 0.0459, 0.04267, 70.0, 10.0
SPIN = fly(kick_rhs(M, D, 0.256, 0.164, spin_axis=(0.0, -1.0, 0.0)), start(V0, EL), h=2e-3)
NONE = fly(kick_rhs(M, D, 0.247, 0.0), start(V0, EL), h=2e-3)
assert abs(SPIN[-1, 0] - 206) < 1 and abs(SPIN[:, 2].max() - 20.5) < 0.2, (SPIN[-1, 0], SPIN[:, 2].max())
assert abs(NONE[-1, 0] - 116) < 1 and abs(NONE[:, 2].max() - 6.1) < 0.1, (NONE[-1, 0], NONE[:, 2].max())

ALT = ("A side view of two golf drives: the height in metres, from 0 to 25, against the distance in metres, from 0 "
       "to 220. Both leave the origin at the same angle. The drive with backspin, solid, climbs to about 20 metres "
       "and lands near 206 metres. The drive with no spin, dashed, rises only to about 6 metres and lands near 116 "
       "metres.")


@figure("b1-01-golf", size=(4.4, 2.0), aspect="auto", alt=ALT)
def golf(c):
    ph.plot_frame(c, 0, 220, 0, 25, x="x", xunit="m", y="z", yunit="m", xticks=[0, 50, 100, 150, 200],
                  yticks=[0, 10, 20])
    c.curve([(p[0], p[2]) for p in SPIN], color="series1")
    c.curve([(p[0], p[2]) for p in NONE], color="series2", dash="dashed")
    c.text((120, 21), "backspin", pos="above")
    c.text((60, 6), "no spin", pos="above")

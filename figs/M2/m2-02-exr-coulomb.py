"""M2, Chapter 2, fig:dmp-exr-coulomb. A record of dry friction to read (exr:dmp-coulomb-record).

m = 0.20 kg, k = 8.0 N/m, mu_k = 0.030, released from rest at 8.0 cm: x_f = mu_k m g/k = 0.7358 cm, omega0 =
sqrt(k/m) = 6.32 rad/s, T = 0.993 s. The turning points are 8.00, -6.53, 5.06, -3.59, 2.11 and -0.64 cm; the last
is inside the dead zone, so the block stops there after five half swings, at t = 2.48 s.
"""

import math

import numpy as np
from _m2_02 import G
from _m2_02_friction import coulomb_motion, coulomb_turns

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K, MU, X0 = 0.20, 8.0, 0.030, 8.0
XF = MU * M * G / K * 100
W0 = math.sqrt(K / M)
T = 2 * math.pi / W0
TURNS = coulomb_turns(X0, XF)
assert [round(x, 2) for x in TURNS] == [8.0, -6.53, 5.06, -3.59, 2.11, -0.64]
assert round(5 * T / 2, 2) == 2.48

ALT = ("A graph of position in centimetres, from minus 8 to 8, against time in seconds, from 0 to 4, on a fine "
       "grid. The curve starts at 8 centimetres and swings to minus 6.5, then to 5.1, minus 3.6 and 2.1, with a "
       "dot at each turning point. At about 2.5 seconds it reaches minus 0.64 centimetres and stays there.")


@figure("m2-02-exr-coulomb", size=(FULL, 2.3), alt=ALT)
def exr_coulomb(c):
    f = ph.Frame(c, (0, 4), (-8.8, 8.8), box=(0, -1.1, 8.0, 1.1))
    f.axes("t", "x", "s", "cm", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4], yticks=list(range(-8, 9, 2)),
           xat=0, over=0.2)
    t = np.linspace(0, 4, 1600)
    x, _ = coulomb_motion(t, X0, XF, W0)
    f.curve((t, x), color="accent", width=style.VECTOR)
    for j, xj in enumerate(TURNS):
        f.point(j * T / 2, xj, color="ink", r=1.7)

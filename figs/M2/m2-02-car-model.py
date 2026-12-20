"""M2, Chapter 2, fig:dmp-car-model. A car on its springs and dampers, and its bounce.

(a) The quarter-car model: a quarter of the body, of mass m = 300 kg, sits on a spring k and a damper b side by
side above one wheel. For the whole car, 1200 kg on four springs of 20 kN/m, the springs act together as k =
80 kN/m (ex:dmp-car-critical). (b) The bounce test: push the body down by x0 and let go. With b/b_c = 0.3, as in
passenger cars [slaski2011], gamma = 4.90 1/s and omega0 = 8.165 rad/s: the body overshoots by 37 % of x0 after
half a period of T_d = 0.807 s and settles in about one bounce. With critical damping, b = b_c, it returns without
overshoot.
"""

import math

import numpy as np
from _m2_02 import CAR_GAMMA, CAR_W0, dashpot, from_rest, omega_d

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TD = 2 * math.pi / omega_d(CAR_W0, CAR_GAMMA)
T = np.linspace(0, 2.0, 801)
X = from_rest(T, CAR_W0, CAR_GAMMA)
OVER = -float(from_rest(np.array([TD / 2]), CAR_W0, CAR_GAMMA)[0])
assert round(CAR_GAMMA, 2) == 4.90 and round(TD, 3) == 0.807 and round(OVER, 2) == 0.37
assert abs(OVER - math.exp(-math.pi * 0.3 / math.sqrt(1 - 0.09))) < 1e-9

ALT = ("Two panels. The first shows a block, a quarter of a car body, held above a wheel on the road by a coil "
       "spring and a damper side by side. The second is a graph of the displacement of the body against time from "
       "0 to 2 seconds after it is pushed down and let go. For the real car the curve passes zero, overshoots to "
       "minus 0.37 at 0.4 seconds, and settles after one bounce. For critical damping it returns to zero without "
       "crossing.")


@figure("m2-02-car-model", size=(FULL, 2.4), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def car_model(a, b):
    ph.ground(a, -1.0, 1.0, -0.6)
    a.circle((0, -0.25), 0.35, color="ink", width=1.0, fill="white")
    a.circle((0, -0.25), 0.12, color="ink", width=1.0)
    a.path([(-0.55, 0.1), (0.55, 0.1)], color="ink", width=1.6)
    ph.spring(a, (-0.3, 0.1), (-0.3, 1.25), coils=6, width=0.22, label="k", pos="left")
    dashpot(a, (0.3, 1.25), (0.3, 0.1), width=0.2, label="b", pos="right")
    ph.block(a, (0, 1.55), 1.3, 0.6, label="m")
    a.view(-1.1, 1.1, -0.8, 1.95)
    a.caption = "a quarter of the car"
    f = ph.Frame(b, (0, 2.0), (-0.5, 1.05), box=(0, -0.5 * 1.4, 3.6, 1.05 * 1.4))
    f.axes("t", r"x/x_0", "s", "", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[-0.5, 0, 0.5, 1], xat=0, over=0.15)
    f.curve((T, from_rest(T, CAR_W0, 2 * CAR_W0)), color="series2", dash="dashed")
    f.curve((T, X), color="series1")
    f.point(TD / 2, -OVER, color="series1", r=2.0)
    b.label(f(TD / 2, -OVER), r"-0.37", pos="below right", color="series1")
    b.text(f(0.3, 0.42), "critical", pos="right", size="small", color="series2")
    b.label(f(1.0, -0.25), r"b/b_\mathrm{c} = 0.3", pos="right", color="series1")
    b.caption = "the bounce test"

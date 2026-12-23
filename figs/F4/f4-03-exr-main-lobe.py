"""F4, Chapter 3, fig:ftr-exr-main-lobe. The integrand of exr:ftr-main-lobe.

sinc^2 x against x/pi from 0 to 3 (ink); the central lobe 0 < x < pi shaded; the seven points of Simpson's rule on
six strips, x = k pi/6 (dots), with the values 1, 0.911891, 0.683918, 0.405285, 0.170979, 0.036476, 0 (asserted).
The side lobes peak at 0.047190 and 0.016480 (asserted).
"""

import math

import numpy as np
from _f4_03 import bracket, sinc

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

XS = np.array([k * math.pi / 6 for k in range(7)])
YS = sinc(XS) ** 2
assert [round(float(y), 6) for y in YS] == [1, 0.911891, 0.683918, 0.405285, 0.170979, 0.036476, 0]
P1 = bracket(lambda x: math.tan(x) - x, 4.0, 4.7)
P2 = bracket(lambda x: math.tan(x) - x, 7.0, 7.85)
assert round((math.sin(P1) / P1) ** 2, 6) == 0.047190 and round((math.sin(P2) / P2) ** 2, 6) == 0.016480

ALT = ("A graph of the square of the sinc function against x over pi from 0 to 3. It falls from 1 at 0 to zero at "
       "1, with the area under this central lobe shaded and seven dots on it, then rises to two small humps that "
       "touch zero at 2 and 3.")


@figure("f4-03-exr-main-lobe", size=(WIDE, 1.8), alt=ALT)
def exr_main_lobe(c):
    f = ph.Frame(c, (0, 3), (0, 1.1), box=(0, 0, 3.6, 1.8))
    f.axes("x/\\pi", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    u = np.linspace(0, 1, 301)
    c.region([f(0, 0)] + [f(x, float(sinc(np.array([math.pi * x]))[0] ** 2)) for x in u] + [f(1, 0)],
             color="muted", k=0.8)
    x = np.linspace(0, 3, 1201)
    f.curve((x, sinc(math.pi * x) ** 2), color="ink", width=style.CURVE)
    for xi, yi in zip(XS / math.pi, YS):
        f.point(float(xi), float(yi), r=1.8)

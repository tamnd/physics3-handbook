"""F2, Chapter 1, fig:msr-exr-g-latitude. The normal gravity of the WGS 84 model at sea level against the latitude.

The curve is the formula of Somigliana with the constants of WGS 84 (NIMA TR8350.2, 2000): gamma = gamma_e (1 + k
sin^2 phi) / sqrt(1 - e^2 sin^2 phi), with gamma_e = 9.7803253359 m/s^2, k = 0.00193185265241 and e^2 =
0.00669437999013. The program checks the two ends, 9.780 m/s^2 at the equator and 9.832 m/s^2 at the poles, and that
the slope is steepest within a degree of 45 degrees.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

GE, KS, E2 = 9.7803253359, 0.00193185265241, 0.00669437999013


def gamma(phi):
    s2 = math.sin(math.radians(phi)) ** 2
    return GE * (1 + KS * s2) / math.sqrt(1 - E2 * s2)


assert round(gamma(0), 3) == 9.780 and round(gamma(90), 3) == 9.832
SLOPES = [(gamma(p + 0.05) - gamma(p - 0.05), p) for p in [x / 10 for x in range(1, 900)]]
assert abs(max(SLOPES)[1] - 45) < 1

ALT = ("A plot of the normal gravity in m/s squared, from 9.775 to 9.835, against the latitude, from 0 to 90 degrees. "
       "The curve starts flat at 9.780 at the equator, rises most steeply near 45 degrees, and levels off at 9.832 at "
       "the pole. A dashed line marks 45 degrees.")


@figure("f2-01-exr-g-latitude", size=(4.45, 2.3), alt=ALT)
def g_latitude(c):
    f = ph.Frame(c, (0, 90), (9.775, 9.835), box=(0, 0, 3.3, 1.8))
    f.axes(r"\varphi", r"\gamma", r"{}^\circ", "m/s^2", xticks=(0, 15, 30, 45, 60, 75, 90),
           yticks=(9.78, 9.79, 9.80, 9.81, 9.82, 9.83), yticklabels=("9.78", "9.79", "9.80", "9.81", "9.82", "9.83"),
           grid=True)
    c.segment(f(45, 9.775), f(45, gamma(45)), color="ink", width=style.CTRL, dash="dashed")
    f.curve(gamma, 0, 90, color="accent")
    c.label(f(0, gamma(0)), r"9.780", pos="above right", color="accent", gap=2.0)
    c.label(f(90, gamma(90)), r"9.832", pos="below left", color="accent", gap=2.0)

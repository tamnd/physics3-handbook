"""M1, Chapter 6, fig:quadrature-period. The period of a pendulum in units of 2 pi sqrt(L/g) against its amplitude,
from the integral T = 4 sqrt(L/(2g)) int_0^theta0 dtheta / sqrt(cos theta - cos theta0). The integral is computed with
the change of variable sin(theta/2) = k sin(phi), k = sin(theta0/2), and the midpoint rule, and checked against the
arithmetic-geometric mean, T/T0 = 1 / agm(1, cos(theta0/2)). The spring has T/T0 = 1 for every amplitude."""

import math

from _m1_06 import Frame

from phb.figlib import FULL, figure, style


def ratio(th0, n=4000):
    k = math.sin(math.radians(th0) / 2)
    s = sum(1 / math.sqrt(1 - (k * math.sin((i + 0.5) * math.pi / 2 / n)) ** 2) for i in range(n)) * math.pi / 2 / n
    return 2 / math.pi * s


def agm(a, b):
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


for th in (10, 30, 60, 90, 150):
    assert abs(ratio(th) - 1 / agm(1, math.cos(math.radians(th) / 2))) < 1e-9
assert abs(ratio(30) - 1.0174) < 1e-4 and abs(ratio(90) - 1.1803) < 1e-4

ALT = ("A graph of the period of a pendulum, divided by its small-swing period, against the amplitude in degrees "
       "from 0 to 160. A horizontal line at 1 is the spring. The pendulum curve starts at 1, stays close to it up to "
       "about 20 degrees, is 1.017 at 30 degrees and 1.18 at 90 degrees, and then rises steeply to about 2 at 160 "
       "degrees.")


@figure("m1-06-quadrature-period", size=(FULL * 0.8, 2.6), alt=ALT)
def period(c):
    f = Frame(c, (0, 160), (0.9, 2.1), (0, 0, 6.6, 3.6))
    f.axes(xlabel=r"\theta_0\ (^\circ)", ylabel=r"T/(2\pi\sqrt{L/g})", xticks=(30, 60, 90, 120, 150),
           yticks=(1.0, 1.2, 1.4, 1.6, 1.8, 2.0), xat=0.9, yat=0)
    c.segment(f(0, 1.0), f(160, 1.0), color="muted", width=style.CURVE, dash="dashed")
    c.text(f(158, 1.0), "spring", pos="above left", size="footnotesize")
    c.curve(f.fn(ratio, 0.01, 160, 320), color="accent")
    c.text(f(120, ratio(120)), "pendulum", pos="above left", size="footnotesize")
    for th in (30, 90):
        c.point(f(th, ratio(th)), color="accent")

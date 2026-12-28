"""M3, Chapter 3, fig:act-second-variation. Delta S_n / eps^2 = (m T/4)(n^2 pi^2/T^2 - omega_0^2) of @eq:act-osc-bend
for the oscillator of @ex:act-oscillator (m = 1.0 kg, omega_0 = pi rad/s), for n = 1, 2 and 3, against the time T of
the path. Each curve starts where it leaves the top of the frame. The curve n changes sign at T = n s. The dots mark
the paths of the example: at T = 0.8 s, 1.110 and 10.36 J s/m^2; at T = 1.2 s, -0.905 and 5.26 J s/m^2."""

import math

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YMAX = 12.0


def start(n):
    """The T at which Delta S_n / eps^2 equals YMAX: the root of T^2 + (4 YMAX/pi^2) T - n^2 = 0."""
    b = 4 * YMAX / math.pi ** 2
    return (-b + math.sqrt(b * b + 4 * n * n)) / 2


assert all(abs(k.osc_bend(n, start(n)) - YMAX) < 1e-9 for n in (1, 2, 3))
assert all(abs(k.osc_bend(n, n)) < 1e-12 for n in (1, 2, 3))
ALT = ("A graph of the change of the action divided by epsilon squared, in joule seconds per square metre, from minus "
       "8 to 12, against the time T of the path from 0 to 3.5 seconds. Three curves fall from the top: n equals 1 "
       "crosses zero at 1 second, n equals 2 at 2 seconds and n equals 3 at 3 seconds, and all go on below zero. Two "
       "dots at 0.8 seconds lie above zero, at 1.1 and 10.4. At 1.2 seconds one dot lies below zero, at minus 0.9, "
       "and one above, at 5.3.")


@figure("m3-03-second-variation", size=(0.8 * FULL, 2.4), alt=ALT)
def second_variation(c):
    f = ph.Frame(c, (0, 3.5), (-8, YMAX), box=(0, 0, 3.0, 2.0))
    f.axes("T", r"\Delta S_n/\varepsilon^2", xunit="s", yunit=r"J\,s/m^2", xticks=[0, 1, 2, 3],
           yticks=[-8, -4, 0, 4, 8, 12])
    c.segment(f(0, 0), f(3.5, 0), color="ink", width=style.CTRL)
    for n, col in ((1, "series1"), (2, "series2"), (3, "series3")):
        f.curve(lambda tt, n=n: k.osc_bend(n, tt), start(n), 3.5, color=col, width=style.VECTOR, n=300)
    for n, tl, col in ((1, 0.35, "series1"), (2, 1.0, "series2"), (3, 1.9, "series3")):
        c.label(f(tl, k.osc_bend(n, tl)), f"n = {n}", pos="right", gap=3, color=col)
    for tt in (0.8, 1.2):
        for n in (1, 2):
            f.point(tt, k.osc_bend(n, tt), color="ink", r=2.0)

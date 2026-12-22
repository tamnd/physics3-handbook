"""F2, Chapter 2, fig:ins-u-shaped. A quantity that swings between two limits.

(a) The temperature of a room against time, T = 20 + a sin(2 pi t / P) with a = 1 K, over three periods, between
19 and 21 degC, and dots at 40 simulated readings at random times (numpy, seed 7). More than half the dots lie
more than a/2 from the middle, near the turning points (asserted). (b) The U-shaped density
1/(pi sqrt(a^2 - (T - 20)^2)), cut off at the top of the frame near 19 and 21 degC, with the band 20 +- u shaded,
u = a/sqrt(2) = 0.71 K (asserted to 2 digits).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T0, A, P = 20.0, 1.0, 1.0
U = A / math.sqrt(2)
N = 40
rng = np.random.default_rng(7)
TS = np.sort(rng.uniform(0, 3 * P, N))
TEMPS = T0 + A * np.sin(2 * math.pi * TS / P)
assert np.mean(np.abs(TEMPS - T0) > A / 2) > 0.5
assert round(U, 2) == 0.71
YMAX = 1.2


def dens(t):
    return 1 / (math.pi * math.sqrt(A * A - (t - T0) ** 2))


ALT = ("Two graphs. (a) The temperature in degrees Celsius, from 19 to 21, against time: a sine wave over three "
       "periods between 19 and 21, with 40 dots on it, most of them near the tops and bottoms of the wave. "
       "(b) The density of the readings against the temperature from 19 to 21 degrees Celsius: a U-shaped curve, "
       "lowest at 20 and rising steeply at 19 and 21, with the band between 20 - u and 20 + u shaded and labelled "
       "u = 0.71 K.")


@figure("f2-02-u-shaped", size=(FULL, 2.0), panels=2, share=False, ratios=(1.6, 1), alt=ALT)
def u_shaped(a, b):
    f = ph.Frame(a, (0, 3 * P), (18.8, 21.2), box=(0, 0, 2.9, 1.4))
    f.axes("", "", xticks=[], yticks=[19, 20, 21], grid=False, over=0.12)
    f.curve(lambda t: T0 + A * math.sin(2 * math.pi * t / P), 0, 3 * P, n=300)
    for t, temp in zip(TS, TEMPS, strict=True):
        f.point(t, temp, color="ink", r=1.4)
    a.text(f(3 * P, 18.8) + (0.12, -0.05), "time", pos="below")
    a.text(f(0, 21.2) + (0, 0.12), "temperature (°C)", pos="above right")
    a.caption = "the temperature"
    g = ph.Frame(b, (18.8, 21.2), (0, YMAX), box=(0, 0, 1.7, 1.4))
    g.axes("", "", xticks=[19, 20, 21], yticks=[], grid=False, yat=18.8, over=0.12)
    band = [g(T0 - U, 0)] + [g(t, dens(t)) for t in np.linspace(T0 - U, T0 + U, 60)] + [g(T0 + U, 0)]
    b.region(band, color="accent", k=0.6)
    t_cut = T0 + math.sqrt(A * A - 1 / (math.pi * YMAX) ** 2)
    g.curve(dens, 2 * T0 - t_cut, t_cut, n=200)
    for s in (-1, 1):
        b.helper(g(T0 + s * U, 0), g(T0 + s * U, YMAX))
    b.label(g(T0, 0.8), r"u = 0.71\ \mathrm{K}", pos="center")
    b.text(g(21.2, 0) + (0.12, -0.05), "T (°C)", pos="below")
    b.text(g(18.8, YMAX) + (0, 0.12), "density", pos="above right")
    b.caption = "the readings"

"""F3, Chapter 2, fig:ser-misc-noise. Noisy data give a worse derivative at a smaller step (mis:ser-data-derivative).

The heights of the falling phone, y = 1.80 m - g t^2/2 with g = 9.80665 m/s^2, are read with a random error, uniform
within +-2.5 mm, and rounded to 5 mm, so each reading is off by at most delta = 5 mm (random generator with the seed
5, so that the picture does not change). The speed at t = 0.45 s, -[y(t + h) - y(t - h)]/(2h), downward as a positive
number, is plotted against the step h = 1/60, 2/60, ..., 12/60 s on a log axis. The central difference of a parabola
has no error of its own, so the whole error is the noise, at most delta/h: every point lies in the grey band
(asserted). The true speed g t = 4.41 m/s is the accent line; the half-width of the band is 0.3 m/s at h = 1/60 s and
0.025 m/s at h = 0.2 s (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

G, T, DELTA = 9.80665, 0.45, 0.005
H = np.arange(1, 13) / 60
RNG = np.random.default_rng(5)


def height(t):
    return 1.80 - 0.5 * G * t * t


def read(t):
    return round((height(t) + RNG.uniform(-DELTA / 2, DELTA / 2)) / DELTA) * DELTA


V = np.array([-(read(T + h) - read(T - h)) / (2 * h) for h in H])
TRUE = G * T
assert round(TRUE, 2) == 4.41 and abs(H[-1] - 0.2) < 1e-12
assert round(DELTA / H[0], 2) == 0.30 and round(DELTA / H[-1], 3) == 0.025
assert np.all(np.abs(V - TRUE) <= DELTA / H + 1e-9)

ALT = ("A graph of the speed at 0.45 s, in metres per second from 3.95 to 4.85, against the step h on a log axis from "
       "1/60 s to 0.2 s. A horizontal line in the accent colour marks the true speed, 4.41 m/s. A grey band about it "
       "is 0.3 m/s wide each way at the smallest step and narrows to 0.025 m/s at the largest. Twelve dots, one for "
       "each multiple of 1/60 s, scatter inside the band: by up to 0.06 m/s at the small steps and by less than "
       "0.02 m/s at the large ones.")


@figure("f3-02-misc-noise", size=(4.2, 2.5), alt=ALT)
def noise(c):
    lo, hi = math.log10(1 / 60), math.log10(0.2)
    f = ph.Frame(c, (lo - 0.03, hi + 0.03), (3.95, 4.85), box=(0, 0, 3.6, 2.3))
    ticks = [1 / 60, 0.05, 0.1, 0.2]
    f.axes("h", "v", "s", "m/s", xticks=[math.log10(t) for t in ticks], xticklabels=["1/60", "0.05", "0.1", "0.2"],
           yticks=[4.0, 4.2, 4.4, 4.6, 4.8], over=0.25)
    hs = np.geomspace(1 / 60, 0.2, 121)
    xs = np.log10(hs)
    c.region(np.vstack([f.pts(xs, TRUE + DELTA / hs), f.pts(xs[::-1], TRUE - DELTA / hs[::-1])]), color="ink", k=0.86)
    c.segment(f(lo - 0.03, TRUE), f(hi + 0.03, TRUE), color="accent", width=style.VECTOR)
    c.label(f(hi + 0.03, TRUE), "4.41\\ \\mathrm{m/s}", pos="right", color="accent", gap=3)
    for h, v in zip(H, V, strict=True):
        f.point(math.log10(h), v, r=2.0)
    c.label(f(math.log10(0.03), TRUE + DELTA / 0.03), "+\\delta/h", pos="above right", color="mutedtext", gap=1)
    c.label(f(math.log10(0.03), TRUE - DELTA / 0.03), "-\\delta/h", pos="below right", color="mutedtext", gap=1)

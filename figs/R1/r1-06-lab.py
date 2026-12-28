"""R1, Chapter 6, fig:twn-lab, lab:twn-trip and ex:twn-lab. Simulated readings of a walk round a loop, not a
measurement, drawn from a fixed seed.

The walker goes 480 s on the flat at 1.45 m/s, climbs a hill of 24 m in 360 s at 1.10 m/s, rests 120 s at the top,
goes down in 300 s at 1.30 m/s and walks home on the flat for 540 s at 1.50 m/s: 1800 s and 2292 m in all. The log has
one fix every ten seconds. Each speed has an error of about 0.08 m/s; each height an error of a few metres, a slow
random walk plus a fast Gaussian part, as a phone gives without a barometer.
(a) The speed in m/s against the time in minutes. (b) The height above the door in metres against the time.
"""

import random

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

PIECES = [(0, 480, 1.45, 0.0, 0.0), (480, 840, 1.10, 0.0, 24.0), (840, 960, 0.0, 24.0, 24.0),
          (960, 1260, 1.30, 24.0, 0.0), (1260, 1800, 1.50, 0.0, 0.0)]
assert round(sum((b - a) * v for a, b, v, _, _ in PIECES)) == 2292


def truth(t: float) -> tuple[float, float]:
    """The true speed (m/s) and height (m) at the time t in seconds."""
    for a, b, v, h0, h1 in PIECES:
        if a <= t <= b:
            return v, h0 + (h1 - h0) * (t - a) / (b - a)
    raise ValueError(t)


def simulate(seed: int):
    rng = random.Random(seed)
    slow = 0.0
    log = []
    for k in range(181):
        t = 10.0 * k
        v, h = truth(t)
        slow = 0.9 * slow + rng.gauss(0.0, 0.8)
        log.append((t, max(0.0, v + rng.gauss(0.0, 0.08)), h + slow + rng.gauss(0.0, 1.0)))
    return log


LOG = simulate(6)
assert max(abs(h - truth(t)[1]) for t, _, h in LOG) < 10.0
assert max(abs(v - truth(t)[0]) for t, v, _ in LOG) < 0.35

ALT = ("Simulated readings, two graphs side by side against the time in minutes from 0 to 30. The first shows the "
       "speed in metres per second, from 0 to 2: dots near 1.45 for 8 minutes, near 1.10 for 6 minutes, near 0 for 2 "
       "minutes, near 1.30 for 5 minutes and near 1.50 for the last 9 minutes. The second shows the height above the "
       "door in metres, from minus 10 to 35: dots scattered by a few metres about 0, rising to about 24 during the "
       "climb, staying there for the rest, falling back during the descent and lying about 0 to the end.")


@figure("r1-06-lab", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def lab(a, b):
    f = ph.Frame(a, (0, 30), (0, 2), box=(0, 0, 1.9, 1.8))
    f.axes("t", "v", "min", "m/s", xticks=[0, 10, 20, 30], yticks=[0, 0.5, 1, 1.5, 2], grid=False)
    for t, v, _ in LOG:
        f.point(t / 60, v, color="ink", r=1.1, hollow=True)
    a.caption = "the speed"
    g = ph.Frame(b, (0, 30), (-10, 35), box=(0, 0, 1.9, 1.8))
    g.axes("t", "h", "min", "m", xticks=[0, 10, 20, 30], yticks=[-10, 0, 10, 20, 30], grid=False)
    for t, _, h in LOG:
        g.point(t / 60, h, color="ink", r=1.1, hollow=True)
    b.caption = "the height above the door"

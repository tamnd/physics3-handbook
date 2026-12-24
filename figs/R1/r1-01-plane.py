"""R1, Chapter 1, fig:gal-plane. The forward acceleration that a phone on the tray of a plane records. SIMULATED: a
model of a flight plus noise of 0.05 m/s^2 (seeded), not a recording.

The model in minutes: taxi to 4; the take-off run from 4.0 to 4.5 at 2.5 m/s^2 (30 s, so 75 m/s at lift-off, as in
ex:gal-plane-speed); the climb to 20 with a forward acceleration that falls from 0.35 m/s^2 to 0; an hour of
cruise to 80; the descent to 88 near -0.15 m/s^2; the landing roll from 88.0 to 88.42 at -3 m/s^2 (25 s); taxi to
92. (a) The whole flight, one reading each 3 s. (b) Ten minutes of the cruise at 250 m/s, one reading each 2 s:
they scatter about zero.
"""

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

NOISE = 0.05


def model(t: float) -> float:
    """The forward acceleration of the model flight in m/s^2 at the time t in minutes."""
    if 4.0 <= t < 4.5:
        return 2.5
    if 4.5 <= t < 20.0:
        return 0.35 * (20.0 - t) / 15.5
    if 80.0 <= t < 88.0:
        return -0.15
    if 88.0 <= t < 88.42:
        return -3.0
    return 0.0


rng = np.random.default_rng(1887)
TA = np.arange(0.0, 92.0, 0.05)                       # each 3 s
AA = np.array([model(t) for t in TA]) + rng.normal(0.0, NOISE, TA.size)
TB = np.arange(0.0, 10.0, 2 / 60)                     # each 2 s
AB = rng.normal(0.0, NOISE, TB.size)
assert 30 * 2.5 == 75.0                               # the speed at lift-off of the example
assert abs(AB.mean()) < 0.01 and 0.04 < AB.std() < 0.06
assert abs(AA[(TA >= 4.0) & (TA < 4.5)].mean() - 2.5) < 0.05

ALT = ("Two graphs of simulated readings of acceleration against time. The first covers a flight of about 90 "
       "minutes: a sharp spike up to about 2.5 metres per second squared at the take-off, a small positive "
       "reading during the climb, a long flat stretch near zero in cruise, a small negative stretch in the descent "
       "and a sharp dip to about minus 3 at the landing. The second shows ten minutes of cruise on a finer scale: "
       "the readings scatter about zero by about 0.05.")


@figure("r1-01-plane", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def plane(a, b):
    f = ph.Frame(a, (0, 95), (-3.5, 3.0), box=(0, 0, 3.6, 2.4))
    f.axes("t", "a", "min", "m/s^2", xticks=[0, 30, 60, 90], yticks=[-3, -2, -1, 0, 1, 2, 3])
    f.curve((TA, AA), color="accent", width=0.5)
    a.text(f(50, 0.25), "cruise", pos="above")
    a.text(f(6, 2.5), "take-off", pos="right")
    a.text(f(86, -3.0), "landing", pos="left")
    a.caption = "the flight"
    g = ph.Frame(b, (0, 10), (-0.2, 0.2), box=(0, 0, 3.6, 2.4))
    g.axes("t", "a", "min", "m/s^2", xticks=[0, 2, 4, 6, 8, 10], yticks=[-0.2, -0.1, 0, 0.1, 0.2])
    g.curve((TB, AB), color="accent", width=0.5)
    b.caption = "ten minutes of cruise"

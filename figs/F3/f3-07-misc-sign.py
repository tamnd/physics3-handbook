"""F3, Chapter 7, fig:lsi-misc-sign. A round trip undoes the work of gravity, but not the work of friction.

(a) The steps of @lab:lsi-two-routes in side view, 24 m high over 62 m along the ground: a walker of 60 kg goes up and
comes back down the same way. Gravity (down) does -m g h = -14.1 kJ on the way up and +14.1 kJ on the way down, with
g = 9.80665 m/s^2 (asserted); the sum is zero. (b) The box of ex:lsi-friction, 20 kg with mu = 0.30, pushed 5.0 m from
A to B on the straight path and back: the friction (accent) points against the motion on each leg and does
-mu m g L = -294 J both ways (asserted), -588 J in all.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 9.80665
M, HH = 60.0, 24.0
W_G = M * G * HH / 1000
assert round(W_G, 1) == 14.1
MB, MU, L = 20.0, 0.30, 5.0
W_F = MU * MB * G * L
assert round(W_F) == 294 and round(2 * W_F) == 588
RUN = math.sqrt(62.0**2 - HH**2) - 8.0      # m, the horizontal run of the sloped part of the steps (flat top 8 m)

ALT = ("(a) A side view of a flight of steps up a hill, 24 metres high. Two arrows run along the steps, one up and "
       "one down, beside each other. A vertical arrow marks the force of gravity. The way up is labelled minus 14.1 "
       "kilojoules and the way down plus 14.1 kilojoules: the sum is zero. (b) A top view of a floor with the points "
       "A and B, 5 metres apart. An arrow goes from A to B and a second arrow, beside it, goes back from B to A. On "
       "each leg a short arrow in the accent colour shows the friction against the motion. Each leg is labelled "
       "minus 294 joules, and the sum is minus 588 joules.")


@figure("f3-07-misc-sign", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def sign(a, b):
    k = 1 / 20.0
    foot, rim, top = np.array([0.0, 0.0]), np.array([RUN * k, HH * k]), np.array([(RUN + 8.0) * k, HH * k])
    a.polygon([foot, rim, top, (top[0], 0)], fill="light", color="muted", width=style.CONSTR)
    ph.ground(a, -0.3, top[0] + 0.2, 0.0)
    u = (rim - foot) / np.linalg.norm(rim - foot)
    n = np.array([-u[1], u[0]])
    a.arrow(foot + 0.12 * n + 0.25 * u, rim + 0.12 * n - 0.25 * u, color="ink", width=style.VECTOR)
    a.arrow(rim + 0.3 * n - 0.25 * u, foot + 0.3 * n + 0.25 * u, color="ink", width=style.VECTOR, dash="dashed")
    mid = 0.5 * (foot + rim)
    a.label(mid + 0.12 * n, r"W_\mathrm{up} = -14.1\,\mathrm{kJ}", pos="below right", size="footnotesize", gap=4)
    a.label(mid + 0.3 * n, r"W_\mathrm{down} = +14.1\,\mathrm{kJ}", pos="above left", size="footnotesize", gap=4)
    ph.force(a, (top[0] - 0.15, HH * k + 0.15), (0, -0.45), r"m\mathbf{g}", color="ink")
    a.label(((RUN + 4) * k, -0.35), r"\text{sum: } 0", pos="center", size="footnotesize", gap=0)
    a.caption = "gravity, up and down"

    p, q = np.array([0.0, 0.0]), np.array([2.6, 0.0])
    off = np.array([0.0, 0.32])
    b.point(p, "A", pos="left", color="ink")
    b.point(q, "B", pos="right", color="ink")
    b.arrow(p + (0.15, 0), q - (0.15, 0), color="ink", width=style.VECTOR)
    b.arrow(q + off - (0.15, 0), p + off + (0.15, 0), color="ink", width=style.VECTOR, dash="dashed")
    for x in (0.8, 1.8):
        ph.force(b, (x, -0.12), (-0.35, 0), color="accent")
        ph.force(b, (x - 0.35, 0.44), (0.35, 0), color="accent")
    b.label((1.3, -0.12), r"-294\,\mathrm{J}", pos="below", size="footnotesize", gap=4)
    b.label((1.3, 0.44), r"-294\,\mathrm{J}", pos="above", size="footnotesize", gap=4)
    b.label((1.3, -0.75), r"\text{sum: } {-588}\,\mathrm{J}", pos="center", size="footnotesize", gap=0)
    ph.dimension(b, (0, -1.05), (2.6, -1.05), r"5.0\,\mathrm{m}", offset=0.0)
    b.caption = "friction, there and back"

"""A1, Chapter 3, fig:kep-transit-chords. Halley's method, not to scale. (a) Two observers N and S on the Earth, a
distance B apart, look past Venus at the Sun; their two lines of sight cross at Venus, so N sees Venus lower on the Sun than S does.
(b) The face of the Sun as each observer sees it: Venus crosses it along two parallel chords, a small angle delta
apart (eq:kep-transit-shift); the chord of S, nearer the centre, is the longer one.
"""

import math

import numpy as np

from phb.figlib import FULL, figure

ALT = ("Two drawings. (a) Seen from the side: on the left the Earth with two observers, N near the top and S near "
       "the bottom, a distance B apart; in the middle a small dot, Venus; on the right a tall circle, the Sun. Two "
       "lines from the observers cross at Venus and go on to the Sun, the line from N to a point low on the Sun and "
       "the line from S to a point high on it. (b) The face of the Sun: a large circle with two parallel horizontal "
       "chords below the centre: the upper one, marked S, and a lower one, marked N, which is shorter. A small black dot of Venus sits "
       "on each chord, and a short arrow marks the gap delta between the chords.")


@figure("a1-03-transit-chords", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def transit_chords(a, b):
    # (a) the side view, not to scale
    E, V, S = np.array([0.0, 0.0]), np.array([2.0, 0.0]), np.array([4.2, 0.0])
    RE, RS = 0.45, 0.9
    a.circle(E, RE, color="ink", width=0.6)
    a.circle(S, RS, color="accent", width=0.6, fill="light")
    n, s = E + np.array([0.0, 0.38]), E + np.array([0.0, -0.38])
    for p, name, pos in ((n, "N", "left"), (s, "S", "left")):
        q = V + (V - p) * ((S[0] - 0.55 - V[0]) / (V[0] - p[0]))
        a.segment(p, q, color="ink", width=0.6)
        a.point(p, r=1.6)
        a.text(p, name, pos=pos, gap=3)
    a.circle(V, 0.06, color="ink", width=0.6, fill="ink")
    a.text(V, "Venus", pos="above", gap=6)
    a.text(S + np.array([0.0, RS]), "Sun", pos="above", gap=3)
    a.text(E + np.array([0.0, -RE]), "Earth", pos="below", gap=3)
    a.label(E + np.array([0.12, 0.0]), "B", pos="right", gap=1)
    a.caption = "side view"
    # (b) the face of the Sun
    R = 1.0
    b.circle((0, 0), R, color="accent", width=0.6, fill="light")
    for y, name in ((-0.25, "S"), (-0.5, "N")):
        x = math.sqrt(R * R - y * y)
        b.segment((-x, y), (x, y), color="ink", width=0.6, dash="dashed")
        b.circle((0.15, y), 0.05, color="ink", width=0.5, fill="ink")
        b.text((x, y), name, pos="right", gap=3)
    b.arrow((-0.2, -0.25), (-0.2, -0.5), both=True, width=0.5)
    b.label((-0.2, -0.375), r"\delta", pos="left", gap=2)
    b.caption = "face of the Sun"

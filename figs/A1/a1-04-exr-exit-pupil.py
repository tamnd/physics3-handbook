"""A1, Chapter 4, fig:tel-exr-exit-pupil. The exit pupil of a pair of binoculars, a sketch not to scale
(@exr:tel-exit-pupil).

The parallel light of a star fills the objective of diameter D, meets at the focus and leaves the eyepiece as a
parallel beam of the smaller diameter d, the exit pupil. The pupil of the eye is placed where the beam
is narrowest. Here the beam is drawn wider than the pupil, so that part of the light misses the eye. The figure gives
no numbers, since the exercise asks for them.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

F1, F2 = 3.0, 0.6                      # the focal lengths of the objective and the eyepiece, drawing units
H = 0.8                                # half the objective
h = H * F2 / F1                        # half the exit beam
P = 0.11                               # half the pupil of the eye, smaller than h

ALT = ("A sketch, not to scale, of one half of a pair of binoculars. Parallel light of diameter D enters a large "
       "objective lens on the left, meets at a focus and spreads to a small eyepiece lens, which sends it out as "
       "a narrow parallel beam of diameter d, the exit pupil. The pupil of an eye sits in this "
       "beam; it is smaller than the beam, so the outer part of the light misses it.")


def lens(c, x, r):
    ys = np.linspace(-r, r, 41)
    w = 0.12 * r
    c.path([(x + w * (1 - (y / r) ** 2), y) for y in ys] + [(x - w * (1 - (y / r) ** 2), y) for y in ys[::-1]],
           color="ink", width=0.6, closed=True, fill=tint("muted", 0.8))


@figure("a1-04-exr-exit-pupil", size=(WIDE, 1.7), alt=ALT)
def exit_pupil(c):
    lens(c, 0, H + 0.1)
    x2 = F1 + F2
    lens(c, x2, 0.25)
    xe = x2 + 0.8
    for s in (-1, 1):
        c.path([(-1.2, s * H), (0, s * H), (x2, -s * h), (xe + 0.7, -s * h)], color="accent", width=0.6)
    c.path([(-1.2, 0), (xe + 0.7, 0)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(xe, P), (xe, 0.45)], color="ink", width=1.6)
    c.path([(xe, -P), (xe, -0.45)], color="ink", width=1.6)
    c.text((xe, -0.45), "eye", pos="below", gap=2)
    ph.dimension(c, (-0.6, -H), (-0.6, H), None)
    c.label((-0.6, 0.35), "D", pos="left", gap=2)
    ph.dimension(c, (xe + 0.45, -h), (xe + 0.45, h), None)
    c.label((xe + 0.45, h), "d", pos="above", gap=2)
    c.label((xe, 0.45), "pupil", pos="above", gap=2)
    c.text((-1.2, -H - 0.25), "not to scale", pos="right", color="muted")

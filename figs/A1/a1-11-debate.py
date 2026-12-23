"""A1, Chapter 11, fig:hub-debate. The two pictures of the Galaxy at the debate of 1920, to one scale, as Trimble
(1995, p. 1139, trimble1995) gives them. Left, Shapley: a Galaxy at least 60 kpc across (three times the distance
of 20 kpc of the centre of his globular clusters), with the Sun 20 kpc from the centre, and the spiral nebulae as
small clouds near it. Right, Curtis: a Galaxy 10 kpc across with the Sun 3 kpc from the centre, and the spirals
as other galaxies like it, far away (drawn smaller and nearer than to scale). The discs are drawn edge on, as thin
ovals 1/8 as thick as wide; the dots of the globular clusters on the left are a sketch.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph
from phb.figlib import tint

SHAPLEY = dict(d=60.0, sun=20.0)
CURTIS = dict(d=10.0, sun=3.0)
assert SHAPLEY["d"] == 3 * SHAPLEY["sun"]
# a sketch of a halo of globular clusters about the centre of Shapley's Galaxy, fixed so that the drawing repeats
RNG = np.random.default_rng(7)
GC = [(r * math.cos(t), 0.55 * r * math.sin(t)) for r, t in zip(RNG.uniform(1, 14, 40), RNG.uniform(0, 6.283, 40))]

ALT = ("Two sketches of the Galaxy edge on, drawn to one scale. On the left, Shapley's Galaxy is a long thin oval "
       "60 kiloparsecs across, with a cloud of dots, the globular clusters, about its centre. The Sun is marked 20 "
       "kiloparsecs from the centre, and a few small spiral nebulae sit near the edge of the oval. On the right, "
       "Curtis's Galaxy is a small oval only 10 kiloparsecs across, with the Sun 3 kiloparsecs from its centre. "
       "Small spirals far beyond it stand for other galaxies like it. A bar of 10 kiloparsecs is drawn under each.")


def spiral(c, p, size: float):
    """A small face-on spiral: a dot and two arms."""
    c.circle(p, 0.18 * size, color=None, fill=tint("ink", 0.5))
    for k in (0, math.pi):
        t = np.linspace(0, 3.6, 30)
        r = 0.15 * size * np.exp(0.45 * t)
        c.path(np.stack([p[0] + r * np.cos(t + k), p[1] + r * np.sin(t + k)], axis=1), color="ink",
               width=style.CTRL)


def galaxy(c, x0: float, model: dict, label: str):
    a = model["d"] / 2
    ph.ellipse(c, (x0, 0.0), a, a / 8, color="ink", width=style.VECTOR, fill=tint("series1", 0.8))
    c.point((x0, 0.0), color="ink", r=1.2)
    sun = (x0 + model["sun"], 0.0)
    c.point(sun, color="series2", r=2.0)
    c.text((sun[0], a / 8 + 0.5), "Sun", pos="above", gap=1, size="footnotesize")
    c.path([(x0 - 5, -12), (x0 + 5, -12)], color="ink", width=style.CURVE)
    c.text((x0, -12), "10 kpc", pos="below", gap=2, size="footnotesize")
    c.text((x0, 15), label, pos="center")


@figure("a1-11-debate", size=(5.2, 2.0), aspect="equal", alt=ALT)
def debate(c):
    galaxy(c, 0.0, SHAPLEY, "Shapley")
    for x, y in GC:
        c.point((x, y), color="ink", r=0.6)
    for p in ((-36, 6), (34, -7), (33, 8)):
        spiral(c, p, 3.0)
    c.text((-36, 6), "spirals", pos="above", gap=7, size="footnotesize")
    galaxy(c, 62.0, CURTIS, "Curtis")
    for p in ((76, 8), (82, -6), (88, 5)):
        spiral(c, p, 3.0)
    c.text((84, 17), "other galaxies", pos="center", size="footnotesize")
    c.text((84, 13), "not to scale", pos="center", color="mutedtext", size="footnotesize")

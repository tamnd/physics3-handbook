"""A1, Chapter 6, fig:dst-exr-mars. The baseline of an observer on Mars, for exr:dst-mars: the orbits of the Earth
(1 au) and of Mars (1.524 au, the semi-major axis of JPL, data/A1/planet-orbits), drawn as circles about the Sun,
and the lines from the Earth and from Mars to a far star. The angle at the star is the parallax for each baseline.
The star is drawn close, so the figure is not to scale.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import figure, style

A_MARS = 1.524
R = 0.5                                    # 1 au in the drawing
STAR = np.array([4.0, 0.0])
assert abs(float(next(r["a_au"] for r in k.rows(k.os.path.join(k.ROOT, "data", "A1", "planet-orbits", "extract",
                                                                   "planet-orbits.csv")) if r["planet"] == "Mars"))
           - A_MARS) < 0.0005

ALT = ("The Sun at the left inside two circular orbits: that of the Earth, of radius 1 au, and that of Mars, of radius "
       "1.524 au. The Earth is at the bottom of its orbit and Mars at the top of its own, both square to the line from "
       "the Sun to a star at the right. Lines from the Earth and from Mars meet at the star; the angle at the star is "
       "larger for Mars. The figure is not to scale.")


@figure("a1-06-exr-mars", size=(4.0, 1.9), alt=ALT)
def exr_mars(c):
    for r, dash in ((R, "dashed"), (A_MARS * R, "dotted")):
        c.circle((0.0, 0.0), r, color="muted", width=style.CONSTR, dash=dash)
    k.sun(c, (0.0, 0.0), r=0.07, ray=0.045)
    c.text((-0.13, 0.0), "Sun", pos="left", gap=2, halo=True)
    earth, mars = np.array([0.0, -R]), np.array([0.0, A_MARS * R])
    c.circle(earth, 0.045, color="ink", width=style.VECTOR, fill="ink!35")
    c.circle(mars, 0.04, color="accent", width=style.VECTOR, fill="accent")
    c.text(earth + (-0.07, 0.0), "Earth", pos="left", gap=2, halo=True)
    c.text(mars + (-0.07, 0.0), "Mars", pos="left", gap=2, halo=True)
    c.path([(0.0, 0.0), STAR], color="ink", width=style.CTRL)
    c.path([earth, STAR], color="ink", width=style.VECTOR)
    c.path([mars, STAR], color="accent", width=style.VECTOR)
    c.path([earth, mars], color="ink", width=style.CTRL)
    c.right_angle((0.0, 0.0), STAR, mars)
    k.star(c, STAR, 1.0)
    c.text(STAR + (0.06, 0.0), "star", pos="right", gap=3)
    c.text((0.0, -R / 2), "1 au", pos="right", gap=3)
    c.text((0.0, A_MARS * R / 2), "1.524 au", pos="right", gap=3, halo=True)
    k.not_to_scale(c, (2.2, 0.9))

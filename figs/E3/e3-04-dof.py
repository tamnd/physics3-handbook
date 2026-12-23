"""E3, Chapter 4, fig:opi-dof. Not to scale, in drawing units: a thin lens of f = 2 and of opening D = 3 at x = 0,
focused on the point O on the axis at s_o = 5, so the sensor stands at s_i = 10/3 (thin_image). A nearer point at
1/s = 1/s_o + 0.06 makes its image at 4.17, behind the sensor, and a farther point at 1/s = 1/s_o - 0.06 makes its
image at 2.78, in front of it. Both cones cut the sensor in discs of the same diameter b = D s_i |1/s - 1/s_o| = 0.6
(the exact rule of exr:opi-blur-exact; asserted against the cones). The light that would go on behind the sensor
is dotted.
"""

import numpy as np

from _e3_04 import W, axis, lens, leader, ray, thin_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

F, D, SO, DELTA = 2.0, 3.0, 5.0, 0.06
SI = thin_image(SO, F)
S_NEAR, S_FAR = 1 / (1 / SO + DELTA), 1 / (1 / SO - DELTA)
I_NEAR, I_FAR = thin_image(S_NEAR, F), thin_image(S_FAR, F)
B = D * SI * DELTA
assert I_NEAR > SI > I_FAR and abs(B - 0.6) < 1e-12
assert round(S_NEAR, 2) == 3.85 and round(S_FAR, 2) == 7.14 and round(I_NEAR, 2) == 4.17 and round(I_FAR, 2) == 2.78

ALT = ("A lens and a sensor, not to scale, with three points on the axis in front of the lens. The lens is focused "
       "on the middle point, at the distance s o, and its cone of light meets in a point on the sensor. The cone "
       "from a nearer point would meet behind the sensor, and the cone from a farther point meets in front of the "
       "sensor and spreads again. Both cones cut the sensor in a blur disc of diameter b.")


def cone(c, s, si, color, width, dash="solid"):
    """The rays from the point at s on the axis to the edges of the lens and on towards its image at si, cut at the
    sensor; the part behind the sensor dotted. Gives the half width of the cone at the sensor."""
    half = []
    for e in (D / 2, -D / 2):
        ray(c, (-s, 0.0), (0.0, e), color=color, width=width, at=0.5, dash=dash)
        y_s = e * (1 - SI / si)
        c.segment((0.0, e), (SI, y_s), color=color, width=width, dash=dash)
        if si > SI:
            c.segment((SI, y_s), (si, 0.0), color=color, width=style.CTRL, dash="dotted")
        half.append(abs(y_s))
    return half[0]


@figure("e3-04-dof", size=(W(1.0), 1.75), alt=ALT)
def dof(c):
    axis(c, -S_FAR - 0.4, I_NEAR + 0.2)
    lens(c, 0.0, D / 2 + 0.1)
    c.region([(SI, -1.05), (SI + 0.12, -1.05), (SI + 0.12, 1.05), (SI, 1.05)], color="ink", k=0.55)
    c.polygon([(SI, -1.05), (SI + 0.12, -1.05), (SI + 0.12, 1.05), (SI, 1.05)], color="ink", width=style.CTRL)
    h0 = cone(c, SO, SI, "muted", style.VECTOR)
    h1 = cone(c, S_NEAR, I_NEAR, "accent", style.VECTOR)
    h2 = cone(c, S_FAR, I_FAR, "ink", style.VECTOR, dash="dashed")
    assert h0 < 1e-12 and abs(2 * h1 - B) < 1e-12 and abs(2 * h2 - B) < 1e-12
    for s in (SO, S_NEAR, S_FAR):
        c.point((-s, 0.0), r=2.0)
    c.point((I_NEAR, 0.0), r=1.8, color="accent", hollow=True)
    c.point((I_FAR, 0.0), r=1.8)
    # the blur disc on the sensor
    xb = I_NEAR + 0.38                     # beyond the image of the nearer point, clear of its dotted cone
    c.arrow((xb, -B / 2), (xb, B / 2), color="ink", width=style.CTRL, both=True)
    for s in (1, -1):
        c.segment((SI + 0.14, s * B / 2), (xb + 0.08, s * B / 2), color="muted", width=style.CONSTR)
    c.label((xb, 0.0), "b", pos="right")
    ph.dimension(c, (-SO, -2.05), (0.0, -2.05), r"s_\mathrm{o}", offset=-1e-9, ext=False)
    c.segment((-SO, -0.15), (-SO, -2.2), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((0.0, -D / 2 - 0.15), (0.0, -2.2), color="muted", width=style.CONSTR, dash="dotted")
    leader(c, (-S_FAR, 0.1), (-S_FAR + 0.2, 1.6), "farther point", "above")
    leader(c, (-S_NEAR, 0.1), (-S_NEAR + 0.7, 1.6), "nearer point", "above")
    c.text((0.0, D / 2 + 0.1), "lens", pos="above")
    c.text((SI + 0.06, 1.05), "sensor", pos="above")

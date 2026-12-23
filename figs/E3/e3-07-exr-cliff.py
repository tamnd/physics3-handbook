"""E3, Chapter 7, exr:ifr-cliff. A radio dish on a cliff of height h above a calm sea receives a source low over
the horizon at the elevation theta, both directly and by the ray reflected off the sea (a sea-cliff
interferometer, a Lloyd's mirror for radio waves). A sketch, not to scale: theta is drawn as 20 degrees.

The reflected ray meets the sea at M = D - (h / tan theta, h), so that it reaches the dish D at the same elevation
theta as the direct ray, which is parallel to the incoming part of the reflected one.
"""

import math

import numpy as np

from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

TH = math.radians(20.0)
XC, XE = 4.0, 5.2           # the face and the back of the cliff
HC = 1.2                    # the drawn height of the cliff
D = np.array([4.3, 1.45])   # the dish (its vertex)
XS = -0.2                   # where the incoming rays start
RD = 0.28                   # the radius of the dish

M = D - np.array([D[1] / math.tan(TH), D[1]])
assert 0.0 < M[0] < XC
U = np.array([math.cos(TH), -math.sin(TH)])        # the direction of the incoming light

ALT = ("A sketch, not to scale. A radio dish stands on the top of a cliff at a height h above the sea. Radio waves "
       "from a distant source low over the horizon come in from the left as parallel rays at the elevation theta: one ray "
       "goes straight to the dish; the other strikes the sea some way out and is reflected up to the dish. Theta is "
       "marked at the dish between the direct ray and the horizontal.")


@figure("e3-07-exr-cliff", size=(W(0.75), 2.2), alt=ALT)
def exr_cliff(c):
    c.path([(-0.3, 0), (XE + 0.4, 0), (XE + 0.4, -0.45), (-0.3, -0.45)], color=None, fill="muted!20", closed=True)
    c.segment((-0.3, 0), (XC, 0), color="ink", width=style.CTRL)
    c.path([(XC, 0), (XE, 0), (XE, HC), (XC, HC)], color="ink", width=style.CTRL, fill="muted!45", closed=True)
    # the dish, facing left, on a short mast
    cd = D - (RD, 0.0)
    c.arc(cd, RD, -48, 48, color="ink", width=1.6)
    c.segment(D, (D[0], HC), color="ink", width=style.CTRL)
    # the rays
    s_dir = D - ((D[0] - XS) / U[0]) * U
    s_ref = M - ((M[0] - XS) / U[0]) * U
    ray(c, s_dir, D, width=style.VECTOR, at=0.5)
    ray(c, s_ref, M, width=style.VECTOR, at=0.55)
    ray(c, M, D, width=style.VECTOR, at=0.5)
    c.segment(D, D + (-1.1, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    c.angle(D, D - U, D + (-1.0, 0.0), label=r"\theta", r=34)
    ph.dimension(c, (XE + 0.05, D[1]), (XE + 0.05, 0.0), "h", offset=0.3)
    c.segment((D[0] + 0.05, D[1]), (XE + 0.05, D[1]), color="muted", width=style.CONSTR)
    c.text((1.9, -0.22), "sea", pos="center")
    c.text((0.5 * (XC + XE), 0.45), "cliff", pos="center")

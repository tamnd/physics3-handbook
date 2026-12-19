"""E1, Chapter 3, fig:gau-lab-pail. The ice-pail lab. (a) The set-up: an open tin of radius a = 3.7 cm and height
11 cm on an upside-down plastic cup, a foil leaf on the outside, and a rubbed straw lowered on the axis, its tip at
the depth d below the rim. (b) The prediction: the charge on the outside of the tin as a fraction of the charge of
the straw, against d. The tin is solved for as in fig:gau-ice-pail (rings that make it one equipotential, with no
net charge). Dashed: a point charge at the tip. Accent: the charge spread evenly over the last 4 cm of the straw,
the mean of the point results over that length. The point curve reaches 0.99 about 4.5 cm below the rim, a little
more than one radius; the straw curve reaches it when the tip is about 7 cm below the rim (assert)."""

import numpy as np
from _e1_03 import Frame
from _e1_03b import pail_charged, pail_matrix, pail_mesh, pail_potential

from phb.figlib import FULL, figure, style, tint

A, H, L = 3.7, 11.0, 4.0                           # cm
RINGS = pail_mesh(A, H, n_side=45, n_bot=15)
MAT = pail_matrix(RINGS)
V1 = pail_charged(RINGS, MAT)


def frac(d):
    """The fraction for a point charge on the axis at the depth d (cm) below the rim."""
    return pail_potential(RINGS, MAT, H - d)[0] / V1


DS = np.linspace(-8.0, 10.0, 37)
POINT = np.array([frac(d) for d in DS])
SUB = np.linspace(0, L, 9)
STRAW = np.array([np.mean([frac(d - s) for s in SUB]) for d in DS])


def reach(curve, level=0.99):
    return float(DS[np.argmax(curve >= level)])


assert 4.0 <= reach(POINT) <= 5.0 and 6.5 <= reach(STRAW) <= 7.5
assert np.all(STRAW <= POINT + 1e-9)

ALT = ("(a) An open tin stands on an upside-down plastic cup. A strip of foil hangs from the outside of the tin at half "
       "its height and stands out at an angle. A straw, held from above, points down into the tin on its axis; its tip "
       "is at the depth d below the rim, and its last 4 centimetres are rubbed. (b) A graph of the charge on the "
       "outside of the tin, as a fraction of the charge of the straw, against the depth of the tip from 8 centimetres "
       "above the rim to 10 centimetres below it. For a point charge the fraction comes within one percent of 1 "
       "about 4.5 centimetres below the rim; for the rubbed straw it does so when the tip is about 7 centimetres "
       "below the rim.")


@figure("e1-03-lab-pail", size=(FULL, 2.6), panels=2, ratios=(1, 1.3), share=False, alt=ALT)
def lab(a, b):
    w = 0.25
    a.path([(-A - w, 0), (A + w, 0), (A + w, H), (A, H), (A, w), (-A, w), (-A, H), (-A - w, H)], color="ink",
           width=style.CTRL, closed=True, fill=tint("muted", 0.6))
    a.path([(-3.0, -4.5), (3.0, -4.5), (2.2, 0), (-2.2, 0)], color="ink", width=style.CTRL, closed=True,
           fill="white")
    a.text((0, -2.3), "cup", pos="center", color="mutedtext")
    a.text((2.0, 2.0), "tin", pos="center", color="mutedtext")
    d = 6.0
    a.path([(-0.3, H - d), (0.3, H - d), (0.3, H + 6), (-0.3, H + 6)], color="ink", width=style.CTRL, closed=True,
           fill="white")
    a.path([(-0.3, H - d), (0.3, H - d), (0.3, H - d + L), (-0.3, H - d + L)], color=None, closed=True,
           fill=tint("accent", 0.4))
    for y in np.linspace(H - d + 0.6, H - d + L - 0.6, 3):
        a.label((0, y), "-", pos="center", gap=0)
    a.text((0.4, H + 4.5), "straw", pos="right", color="mutedtext")
    a.segment((A + w, 5.8), (A + w + 2.4, 2.4), color="accent", width=style.VECTOR)
    a.text((A + w + 2.4, 2.0), "leaf", pos="below", color="mutedtext")
    a.segment((-A - 2.0, H), (-A - 0.4, H), color="ink", width=style.GRID)
    a.segment((-A - 2.0, H - d), (-0.5, H - d), color="ink", width=style.GRID)
    a.arrow((-A - 1.5, H), (-A - 1.5, H - d), color="ink", width=style.CTRL)
    a.label((-A - 1.5, H - d / 2), "d", pos="left")
    a.caption = "the set-up"

    f = Frame(b, (-8, 10), (0, 1.1), (0, 0, 3.2, 2.3))
    f.axes(r"d\ (\mathrm{cm})", r"q_\text{out}/q", xticks=(-8, -4, 0, 4, 8), yticks=(0, 0.5, 1))
    f.vline(0, color="muted", width=style.CTRL, dash="dashed")
    f.curve(DS, POINT, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(DS, STRAW, color="accent")
    b.text(f(0, 0.1), "rim", pos="right", color="mutedtext")
    b.text(f(-7.5, 0.85), "point", pos="right", color="ink")
    b.text(f(4.5, 0.62), "straw", pos="right", color="accent")
    b.caption = "the prediction"

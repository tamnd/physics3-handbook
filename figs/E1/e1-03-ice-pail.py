"""E1, Chapter 3, fig:gau-ice-pail. Faraday's ice pail. (a) The cut through the pail with a charged ball +q inside: the
inner wall carries -q, the outer wall +q, and the dashed Gaussian surface runs through the metal and across the
mouth. (b) The charge that appears on the outside of an insulated pail (radius a, height 3a, no net charge) as a
fraction of q, against the depth of the ball below the rim. It is computed by solving for the ring charges of the
pail that make it one equipotential (pail_potential): the potential of the pail with the ball inside, over the
potential of the pail with the charge q put on it, is the fraction of q that the electroscope sees. The fraction is
within 2 percent of 1 when the ball is one radius below the rim, within 0.5 percent at 1.5 radii (assert), and
about 0.84 at the rim."""

import numpy as np
from _e1_03 import Frame, charge
from _e1_03b import pail_charged, pail_matrix, pail_mesh, pail_potential

from phb.figlib import FULL, figure, style, tint

H = 3.0
RINGS = pail_mesh(1.0, H, n_side=45, n_bot=15)
MAT = pail_matrix(RINGS)
V1 = pail_charged(RINGS, MAT)
DEPTH = np.concatenate([np.linspace(-3.0, 0.0, 13), np.linspace(0.25, 2.5, 10)])
FRAC = np.array([pail_potential(RINGS, MAT, H - d)[0] / V1 for d in DEPTH])
assert np.all(np.diff(FRAC) > -1e-3)
assert abs(FRAC[DEPTH == 1.0][0] - 1) < 0.02 and abs(FRAC[DEPTH == 1.5][0] - 1) < 0.005
assert 0.8 < FRAC[DEPTH == 0.0][0] < 0.9

ALT = ("(a) The cut through a metal pail that stands on an insulating block, with a wire to an electroscope. A "
       "positive ball hangs on a thread low inside the pail. Minus signs line the inner wall and plus signs the outer wall. "
       "A dashed line runs inside the metal of the walls and the bottom and closes across the mouth. (b) A graph of "
       "the charge on the outside of the pail, as a fraction of the charge of the ball, against the depth of the ball "
       "below the rim: it rises from about 0.3 three radii above the rim to about 0.84 at the rim, to 0.98 one radius "
       "below the rim and to 1 lower down, and stays at 1 down to the bottom.")


@figure("e1-03-ice-pail", size=(FULL, 2.5), panels=2, ratios=(1, 1.35), share=False, alt=ALT)
def pail(a, b):
    w = 0.12
    metal = tint("muted", 0.6)
    a.path([(-1 - w, 0), (1 + w, 0), (1 + w, H), (1, H), (1, w), (-1, w), (-1, H), (-1 - w, H)], color="ink",
           width=style.CTRL, closed=True, fill=metal)
    a.path([(-1.3, -0.45), (1.3, -0.45), (1.3, 0), (-1.3, 0)], color="ink", width=style.CTRL, closed=True,
           fill=tint("accent", 0.85))
    a.text((0, -0.22), "insulator", pos="center", color="ink")
    a.path([(-1 - w / 2, H + 0.25), (-1 - w / 2, w / 2), (1 + w / 2, w / 2), (1 + w / 2, H + 0.25),
            (-1 - w / 2, H + 0.25)], color="accent", dash="dashed", width=style.VECTOR)
    a.segment((0, H + 0.9), (0, 1.25), color="ink", width=style.GRID)
    charge(a, (0, 1.1), 1, r=0.15)
    a.label((0, 1.1), "q", pos="right", gap=6)
    for y in np.linspace(0.6, 2.6, 5):
        a.label((-0.86, y), "-", pos="center", gap=0)
        a.label((0.86, y), "-", pos="center", gap=0)
        a.label((-1.3, y), "+", pos="center", color="accent", gap=0)
        a.label((1.3, y), "+", pos="center", color="accent", gap=0)
    a.segment((1 + w, 2.85), (2.0, 2.85), color="ink", width=style.CTRL)
    a.segment((2.0, 2.85), (2.0, 1.4), color="ink", width=style.VECTOR)
    a.segment((2.0, 2.2), (2.4, 1.55), color="accent", width=style.VECTOR)
    a.text((2.15, 1.1), "electroscope", pos="below", color="mutedtext")
    a.label((-1 - w / 2, H + 0.25), "S", pos="above left", color="accent")
    a.caption = "the pail and a Gaussian surface"

    f = Frame(b, (-3, 2.5), (0, 1.1), (0, 0, 3.0, 2.2))
    f.axes(r"d/a", r"q_\text{out}/q", xticks=(-3, -2, -1, 0, 1, 2), yticks=(0, 0.5, 1))
    f.vline(0, color="muted", width=style.CTRL, dash="dashed")
    f.curve(DEPTH, FRAC, color="accent")
    for d, q in zip(DEPTH, FRAC):
        f.mark(d, q, color="accent")
    b.text(f(0, 0.12), "rim", pos="right", color="mutedtext")
    b.text(f(-2.9, 0.72), "above", pos="right", color="mutedtext")
    b.text(f(1.2, 0.72), "inside", pos="right", color="mutedtext")
    b.caption = "the charge outside"

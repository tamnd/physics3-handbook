"""M3, Chapter 5, fig:orb-two-body. (a) Two bodies m1 and m2, their centre of mass at R, and the relative position
r = r2 - r1. (b) The Sun and Jupiter seen from above, to scale near the Sun: the barycentre lies 1.07 solar radii from
the Sun's centre, outside the Sun, and the Sun's centre goes round it at 12.5 m/s once in 11.9 years."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R_SUN = 6.957e8
DS = k.D_SUN / R_SUN
assert round(DS, 2) == 1.07
M1, M2 = 3.0, 1.0
P1, P2 = np.array([0.9, 1.6]), np.array([3.1, 0.7])
CM = (M1 * P1 + M2 * P2) / (M1 + M2)
ALT = ("Two panels. (a) An origin, a large dot m1 and a small dot m2. An arrow R goes from the origin to the centre "
       "of mass, which lies on the line between the bodies, nearer the large one. An arrow r goes from m1 to m2. "
       "(b) A disc for the Sun. A cross just outside its edge on the right marks the barycentre, 1.07 solar radii "
       "from the centre. A dashed circle through the Sun's centre round the barycentre is the path of the centre, "
       "and an arrow points to Jupiter far away.")


@figure("m3-05-two-body", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def two_body(a, b):
    o = np.array([0.0, 0.0])
    a.point(tuple(o), r"O", pos="below left", color="ink", r=1.4)
    a.arrow(tuple(o), tuple(P1), color="muted", width=style.CTRL, label=r"\mathbf{r}_1", pos="left", at=0.55)
    a.arrow(tuple(o), tuple(P2), color="muted", width=style.CTRL, label=r"\mathbf{r}_2", pos="below", at=0.6)
    a.arrow(tuple(o), tuple(CM), color="ink", width=style.VECTOR, label=r"\mathbf{R}", pos="below right",
            at=0.6)
    a.arrow(tuple(P1), tuple(P2), color="accent", width=style.VECTOR, label=r"\mathbf{r}", pos="above right",
            at=0.7)
    ph.ball(a, tuple(P1), r=0.17, fill="accent", k=0.6)
    ph.ball(a, tuple(P2), r=0.10, fill="accent", k=0.6)
    a.label(tuple(P1), "m_1", pos="above left", gap=7)
    a.label(tuple(P2), "m_2", pos="right", gap=5)
    ph.cm_mark(a, tuple(CM), r=0.09)
    a.caption = "two bodies"
    # (b) the Sun and the barycentre, in solar radii
    b.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill="light")
    b.circle((DS, 0), DS, color="muted", width=style.CONSTR, dash="dashed")
    b.point((0, 0), color="ink", r=1.5)
    b.text((0, 0), "Sun", pos="above", gap=4)
    ph.cm_mark(b, (DS, 0), r=0.09)
    b.text((DS, 0), "barycentre", pos="above right", gap=5)
    b.arrow((DS + 0.15, 0.0), (DS + 1.5, 0.0), color="muted", width=style.CTRL)
    b.text((DS + 1.5, 0.0), "to Jupiter", pos="below left", gap=3, halo=True)
    b.arrow((0, 0), (0, -0.65), color="accent", width=style.VECTOR)
    b.label((0, -0.65), r"12.5\,\mathrm{m/s}", pos="right", color="accent", gap=2, halo=True)
    b.caption = "the Sun and Jupiter"

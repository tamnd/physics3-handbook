"""A1, Chapter 6, fig:dst-exr-convergent. The geometry of a moving cluster, not to scale (exr:dst-moving-cluster):
every star of the cluster moves with the same velocity v, parallel to the line from the Sun to the convergent point.
For one star, theta is the angle on the sky between the star and the convergent point; it is also the angle between
v and the line of sight to the star, so v_r = v cos theta and v_t = v sin theta.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_06 as k
from phb.figlib import WIDE, figure

TH = math.radians(32.0)
STAR = np.array([4.0, 0.0])
CPD = np.array([math.cos(TH), math.sin(TH)])
V = 1.3

ALT = ("A drawing, not to scale. The Sun is at the left. A line of sight runs right to a star of a cluster. A second "
       "dashed line from the Sun, at the angle theta above the first, points to the convergent point. At the star, an "
       "accent arrow v points parallel to that dashed line, at the same angle theta above the line of sight. It splits "
       "into v_r along the line of sight and v_t across it.")


@figure("a1-06-exr-convergent", size=(WIDE, 1.9), alt=ALT)
def exr_convergent(c):
    k1.sun(c, (0, 0), r=0.12, ray=0.08)
    c.text((0, 0), "Sun", pos="below", gap=9)
    c.path([(0, 0), STAR + (1.6, 0)], color="muted", width=0.6, dash="dotted")
    c.text(STAR + (1.6, 0), "line of sight", pos="right", gap=3, color="mutedtext")
    end = 3.4 * CPD
    c.path([(0, 0), end], color="muted", width=0.6, dash="dashed")
    c.text(end, "to the convergent point", pos="above", gap=3, color="mutedtext")
    c.angle((0, 0), (1, 0), CPD, label=r"\theta", r=34)
    c.point(STAR, color="ink", r=2.4)
    c.text(STAR, "star", pos="below", gap=5)
    tip = STAR + V * CPD
    c.arrow(STAR, tip, color="accent", width=1.4, label="v", pos="above left")
    c.arrow(STAR, STAR + (V * math.cos(TH), 0), color="ink", width=0.9, label=r"v_\mathrm{r}", pos="below")
    c.arrow(STAR, STAR + (0, V * math.sin(TH)), color="ink", width=0.9, label=r"v_\mathrm{t}", pos="left")
    c.path([STAR + (V * math.cos(TH), 0), tip, STAR + (0, V * math.sin(TH))], color="muted", width=0.5,
           dash="dotted")
    c.angle(STAR, STAR + (1, 0), tip, label=r"\theta", r=22)
    k.not_to_scale(c, (2.0, -0.55))

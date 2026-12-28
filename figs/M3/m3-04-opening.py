"""M3, Chapter 4, fig:noe-opening. The marble of @ex:noe-bowl in a round bowl of radius 0.15 m, computed for 1.7 s
from half height, level at 0.60 m/s. (a) From above: a rosette between the circles of 0.130 m and 0.062 m from the
axis. (b) From the side: the bowl in section, and the marble swinging between half height and 0.0135 m above the
bottom."""

import numpy as np

import _m3_04 as k
from phb.figlib import FULL, figure, style

TS, TH, THD, PH = k.bowl_path(1.7, 6800)
RHO = k.R * np.sin(TH)
Z = k.R * (1 - np.cos(TH))
X, Y = RHO * np.cos(PH), RHO * np.sin(PH)
assert abs(RHO.min() - 0.0623) < 5e-4 and abs(Z.min() - k.H_LOW) < 2e-4
P = slice(None, None, 4)
ALT = ("Two panels. (a) Seen from above, a circle for the rim of the bowl. Inside it a path winds round the centre "
       "in loops, touching an outer dashed circle and an inner dashed circle in turn, like the petals of a flower. "
       "(b) Seen from the side, the bowl is a half circle. The path swings from side to side between a line at half "
       "height and a point near the bottom.")


@figure("m3-04-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    a.circle((0, 0), k.R, color="ink", width=style.VECTOR)
    a.circle((0, 0), k.RHO0, color="muted", width=style.CONSTR, dash="dashed")
    a.circle((0, 0), RHO.min(), color="muted", width=style.CONSTR, dash="dashed")
    a.path(np.stack([X[P], Y[P]], axis=1), color="series1", width=style.CURVE)
    a.point((X[0], Y[0]), color="series1", r=2.0)
    a.point((0, 0), color="ink", r=1.2)
    a.text((0, -k.R), "rim", pos="below", gap=2)
    a.caption = "from above"
    b.arc((0, k.R), k.R, 180, 360, color="ink", width=style.VECTOR)
    b.segment((0, -0.012), (0, k.R + 0.012), color="muted", width=style.CONSTR, dash="dash dot")
    for z in (k.H0, k.H_LOW):
        w = np.sqrt(k.R ** 2 - (k.R - z) ** 2)
        b.segment((-w, z), (w, z), color="muted", width=style.CONSTR, dash="dashed")
    b.path(np.stack([X[P], Z[P]], axis=1), color="series1", width=style.CURVE)
    b.point((X[0], Z[0]), color="series1", r=2.0)
    b.text((0, k.R + 0.012), "axis", pos="above", gap=2)
    b.caption = "from the side"

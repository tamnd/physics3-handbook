"""M3, Chapter 4, fig:noe-predict. A marble in a round bowl of radius 0.15 m, seen from the side, moving level round
the bowl at half height at 0.60 m/s, out of the page. A dashed line marks the lower height 0.030 m above the bottom."""

import math

import numpy as np

import _m3_04 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

RB = 0.009                                   # m, the marble as drawn
C = np.array([0.0, k.R]) + (k.R - RB) * np.array([math.sin(k.TH0), -math.cos(k.TH0)])
ZL = 0.030
WL = math.sqrt(k.R ** 2 - (k.R - ZL) ** 2)
ALT = ("A half circle for a bowl seen from the side, with a dash-dot vertical axis. A marble sits on the right wall "
       "at half height, with a dot in it for a motion out of the page, labelled 0.60 metres per second. A dashed "
       "level line lower down crosses the bowl.")


@figure("m3-04-predict", size=(3.2, 2.2), alt=ALT)
def predict(a):
    a.arc((0, k.R), k.R, 180, 360, color="ink", width=style.CURVE)
    a.segment((0, -0.012), (0, k.R + 0.015), color="muted", width=style.CONSTR, dash="dash dot")
    a.text((0, k.R + 0.015), "axis", pos="above", gap=2)
    a.segment((-k.RHO0, k.H0), (C[0] - RB, k.H0), color="muted", width=style.CONSTR, dash="dotted")
    a.text((-k.RHO0, k.H0), "half height", pos="above right", gap=2)
    ph.ball(a, C, r=RB, color="ink", fill="series1", k=0.6)
    a.point(C, color="ink", r=1.0)
    a.label(C, r"0.60\,\mathrm{m/s}", pos="above left", gap=5)
    a.segment((-WL, ZL), (WL, ZL), color="series1", width=style.CTRL, dash="dashed")
    a.text((WL, ZL), "lower", pos="right", gap=3)

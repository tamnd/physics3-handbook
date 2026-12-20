"""E1, Chapter 11, fig:lac-phasors. (a) A phasor A e^{i phi} turned on by e^{i w t}: an arrow of length A at the angle
w t + phi that turns at the rate w. Its shadow on the real axis is A cos(w t + phi), drawn against w t to the right,
with the dot at the moment of the arrow (w t = 30 degrees, phi = 20 degrees). (b) The phasors of ex:lac-driven at
2.00 kHz, to scale: V_R = 0.212 V along the current phasor, V_L = 2.66 V a quarter turn ahead, V_C = 1.69 V a quarter
turn behind, tip to tail. Their sum is the phasor of the source, of length V0 = 1.0 V at the angle phi = 77.8 degrees.
V_C is drawn a little to the right of V_L so that the two do not cover each other. The current arrow is not to the
scale of the voltages."""

import math

import numpy as np
from _e1_11_ac import C, L, R, V0, z_series

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WT, PHI = math.radians(30), math.radians(20)
TH = WT + PHI
W = 2 * math.pi * 2.00e3
Z = z_series(W)
I0 = V0 / abs(Z)
VR, VL, VC = I0 * R, I0 * W * L, I0 / (W * C)
PHI_B = math.degrees(math.atan2(Z.imag, Z.real))
assert (round(VR, 3), round(VL, 2), round(VC, 2), round(PHI_B, 1)) == (0.212, 2.66, 1.69, 77.8)
assert abs(math.hypot(VR, VL - VC) - V0) < 1e-12

ALT = ("Two panels. The first shows a circle in the complex plane with an arrow of length A from its centre at an "
       "angle omega t plus phi above the real axis, and a curved arrow showing that it turns. A dashed line drops from "
       "the tip of the arrow to the real axis, and the part of the axis from the centre to that point is drawn thick: "
       "this is the shadow. To the right, a graph of A cos of omega t plus phi against omega t, with a dot at the "
       "present moment. The second panel shows, to scale, a short arrow V R along the real axis, a long arrow V L "
       "going straight up from its tip, and an arrow V C coming back down part of the way. The arrow from the origin "
       "to the end of V C is the voltage of the source, at a steep angle phi above the current arrow I, which lies "
       "along the real axis.")


@figure("e1-11-phasors", size=(FULL, 2.4), panels=2, share=False, ratios=(1.9, 1), alt=ALT)
def phasors(a, b):
    # (a) the turning arrow and its shadow
    A = 1.0
    a.arrow((-1.25, 0), (1.35, 0), color="ink", width=style.AXIS)
    a.arrow((0, -1.2), (0, 1.3), color="ink", width=style.AXIS)
    a.label((1.35, 0), r"\mathrm{Re}", pos="below")
    a.label((0, 1.3), r"\mathrm{Im}", pos="right")
    a.circle((0, 0), A, color="muted", width=style.CONSTR, dash="dashed")
    tip = (A * math.cos(TH), A * math.sin(TH))
    a.arrow((0, 0), tip, color="accent", label="A", pos="above left", at=0.6)
    a.segment(tip, (tip[0], 0), color="muted", width=style.CONSTR, dash="dashed")
    a.segment((0, 0), (tip[0], 0), color="accent", width=2.2)
    a.angle((0, 0), (1, 0), tip, label=r"\omega t + \varphi", r=16)
    ts = np.radians(np.linspace(65, 105, 20))
    a.path([(1.12 * math.cos(t), 1.12 * math.sin(t)) for t in ts], color="ink", width=style.CTRL, arrow="->")
    a.label((1.12 * math.cos(math.radians(90)), 1.12), r"\omega", pos="above left")
    f = ph.Frame(a, (0, 2 * math.pi), (-1.2, 1.2), box=(1.9, -1.0, 4.6, 1.0))
    f.axes(r"\omega t", "", xticks=[0, math.pi, 2 * math.pi], xticklabels=["0", r"\pi", r"2\pi"], yticks=[-1, 0, 1],
           yticklabels=["-A", "0", "A"], xat=0, grid=False, over=(0.2, 0.15))
    f.curve(lambda x: A * math.cos(x + PHI), color="accent")
    f.point(WT, A * math.cos(TH), color="accent", r=2.2)
    a.caption = "a turning phasor"

    # (b) the phasors of the series circuit at 2.00 kHz, in volts
    d = 0.1
    b.arrow((-0.3, 0), (1.1, 0), color="ink", width=style.AXIS)
    b.label((1.1, 0), r"\mathrm{Re}", pos="below")
    b.arrow((0, 0), (0.8, 0), color="accent", label=r"\hat{I}", pos="above", at=0.85)
    b.arrow((0, 0), (VR, 0), color="ink", label=r"\hat{V}_R", pos="below", at=0.5)
    b.arrow((VR, 0), (VR, VL), color="ink", label=r"\hat{V}_L", pos="left", at=0.75)
    b.segment((VR, VL), (VR + d, VL), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow((VR + d, VL), (VR + d, VL - VC), color="ink", label=r"\hat{V}_C", pos="right", at=0.5)
    b.segment((VR + d, VL - VC), (VR, VL - VC), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow((0, 0), (VR, VL - VC), color="ink", width=1.6, label=r"\hat{V}", pos="left", at=0.6)
    b.angle((0, 0), (1, 0), (VR, VL - VC), label=r"\varphi", r=14)
    b.caption = "series circuit at 2.00 kHz"

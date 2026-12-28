"""M3, Chapter 6, fig:sml-wilberforce. The pendulum of the lab. (a) A compact bob on a soft spring under a broom
handle, a threaded rod across the bob with a locked pair of nuts on each side at the distance r from the axis, the
bounce z and the turn theta, drawn to the scale of the rod (10 cm) and the bob (16 mm). (b) Tuning the turn for the
bob of the text, k_theta = 6.5e-4 N m (a coil 20 mm across), I_0 = 9.2e-6 kg m^2 with the rod, pairs of 1.6 g:
1/omega_theta^2 = (I_0 + 2 m_nut r^2)/k_theta is a straight line in r^2, from 0.0142 s^2 at r = 0 to 0.0240 s^2 at
r^2 = 20 cm^2. It meets 1/omega_z^2 = m/k = 0.0200 s^2 (k = 5.0 N/m, m = 0.10 kg) at r^2 = 11.81 cm^2, r = 3.44 cm."""

import math

import numpy as np

import _m3_06b as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R2T = (100 * k.R_TUNE) ** 2
assert round(float(k.inv_w2(0)), 4) == 0.0142 and round(float(k.inv_w2(20)), 4) == 0.0240
assert round(1 / k.WZ**2, 4) == 0.0200 and round(R2T, 2) == 11.81
ALT = ("Two panels. (a) A broom handle seen end on, with a coil spring hanging from it and a short cylinder below. "
       "A rod passes across the cylinder, with a pair of nuts on each side; a dimension r runs from the dashed "
       "vertical axis to the right pair. A double arrow z beside the cylinder marks the bounce and a curved arrow theta around "
       "the axis below it marks the turn. (b) A graph of one over omega squared in seconds squared against r "
       "squared in square centimetres from 0 to 20. A rising straight line, one over omega theta squared, crosses "
       "a dashed flat line, one over omega z squared, at 0.02, marked r equals 3.44 centimetres.")


@figure("m3-06-wilberforce", size=(FULL, 2.7), panels=2, share=False, ratios=(0.85, 1.15), alt=ALT)
def wilberforce(a, b):
    a.circle((0.0, 0.16), 0.16, color="ink", width=ph.PART, fill="light")
    ph.spring(a, (0.0, 0.0), (0.0, -1.6), coils=9, width=0.3, lead=0.12)
    yb = -1.9
    ph.block(a, (0.0, yb), w=0.34, h=0.6, fill="muted")
    a.segment((0.0, yb - 0.3), (0.0, yb - 0.85), color="muted", width=style.CTRL, dash="dashed")
    a.segment((-1.05, yb), (1.05, yb), color="ink", width=ph.PART)
    xn = 1.05 * k.R_TUNE / 0.05          # the rod is drawn 2.1 units long for its 10 cm
    for s in (-1, 1):
        for d in (-0.037, 0.037):
            ph.block(a, (s * xn + d, yb), w=0.07, h=0.22, fill="ink", k=0.5)
    ph.dimension(a, (0.0, yb - 0.45), (xn, yb - 0.45), label="r")
    a.arrow((-0.45, yb + 0.7), (-0.45, yb + 0.12), both=True, color="ink", width=style.CURVE,
            label="z", pos="left", at=0.5)
    t = np.radians(np.linspace(200, 520, 60))
    pts = np.stack([0.32 * np.cos(t), yb - 0.68 + 0.09 * np.sin(t)], axis=1)
    a.path(pts, color="ink", width=style.CURVE, arrow="->")
    a.label((0.32, yb - 0.68), r"\theta", pos="right", color="ink", gap=3)
    a.view(-1.3, 1.3, -2.85, 0.4)
    a.caption = "the pendulum"
    f = ph.Frame(b, (0, 21), (0, 0.03), box=(0, 0, 2.9, 2.1))
    f.axes("r^2", r"1/\omega^2", r"cm^2", r"s^2", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.01, 0.02, 0.03])
    f.curve(lambda x: float(k.inv_w2(x)), 0, 20, color="series1", width=style.CURVE)
    f.curve(lambda x: 1 / k.WZ**2 + 0 * x, 0, 20, color="series2", width=style.CURVE, dash="dashed")
    b.segment(f(R2T, 0), f(R2T, 1 / k.WZ**2), color="muted", width=style.CTRL, dash="dotted")
    f.point(R2T, 1 / k.WZ**2, color="ink", r=2.2)
    b.label(f(R2T, 0.0045), rf"r = {100 * k.R_TUNE:.2f}\,\mathrm{{cm}}", pos="right", gap=3)
    b.label(f(20, float(k.inv_w2(20))), r"1/\omega_\theta^2", pos="below right", color="series1", gap=3)
    b.label(f(0.3, 1 / k.WZ**2), r"1/\omega_z^2", pos="above right", color="series2", gap=3)
    b.caption = "tuning the turn"

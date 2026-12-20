"""M2, Chapter 12, fig:itf-line-array. The worked example: a line of N = 8 small speakers d = 0.20 m apart, all in
phase, at f = 1.00 kHz in air (lambda = 0.343 m). (a) The line to scale, standing up as a column, with the
perpendicular bisector. (b) The intensity far away against the direction theta from the perpendicular bisector,
I/(N^2 I_1) = [sin(N phi/2)/(N sin(phi/2))]^2 with phi = k d sin(theta), as a polar plot of the front half plane
(radius 1 is the peak). The first zeros are at sin(theta) = lambda/(N d) = 0.2144, theta = 12.4 deg (dashed rays);
the half-power points at 5.5 deg (dots, found numerically). The side peaks are 0.053 of the peak or less."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12e import V, array_theta, bisect, polar, polar_grid

ALT = ("Two panels. Left: eight small speakers in a vertical column, 0.20 metres apart, with a horizontal dashed "
       "line through the middle of the column. Right: a polar plot of the intensity far away in the front half "
       "plane. A narrow lobe points straight out along zero degrees. Dashed rays at plus and minus 12.4 degrees "
       "mark the first zeros, and two dots on the lobe mark the half-power points at 5.5 degrees. Small side lobes "
       "lie beyond the zeros.")

N, D, F = 8, 0.20, 1000.0
LAM = V / F
TH1 = math.degrees(math.asin(LAM / (N * D)))
THH = math.degrees(bisect(lambda t: float(array_theta(t, N, D, LAM)) - 0.5, 1e-6, math.radians(TH1)))
assert abs(TH1 - 12.38) < 0.01 and abs(THH - 5.49) < 0.01


@figure("m2-12-line-array", size=(FULL, 2.7), panels=2, share=False, ratios=(1.0, 3.2), alt=ALT)
def line_array(a, b):
    ys = (np.arange(N) - (N - 1) / 2) * D
    for y in ys:
        a.path([(-0.06, y - 0.07), (0.0, y - 0.07), (0.0, y + 0.07), (-0.06, y + 0.07)], color="ink",
               width=style.VECTOR, closed=True, fill="light")
        a.path([(0.0, y - 0.04), (0.06, y - 0.08), (0.06, y + 0.08), (0.0, y + 0.04)], color="ink",
               width=style.VECTOR)
    a.path([(0.06, 0), (0.62, 0)], color="muted", width=style.CTRL, dash="dashed")
    ph.dimension(a, (-0.06, ys[-2]), (-0.06, ys[-1]), "0.20\\ \\mathrm{m}", offset=0.16)
    a.caption = "8 speakers"
    R = 2.6
    polar_grid(b, (0, 0), R, rings=(0.5, 1.0), lab_r=1.1)
    for s in (1, -1):
        t = math.radians(s * TH1)
        b.path([(0, 0), (1.04 * R * math.cos(t), 1.04 * R * math.sin(t))], color="ink", width=style.CTRL,
               dash="dashed")
    polar(b, (0, 0), R, lambda th: array_theta(th, N, D, LAM), color="accent", width=style.CURVE)
    for s in (1, -1):
        t = math.radians(s * THH)
        b.point((0.5 * R * math.cos(t), 0.5 * R * math.sin(t)), color="ink", r=2.0)
    t = math.radians(TH1)
    b.label((1.04 * R * math.cos(t), 1.04 * R * math.sin(t)), "12.4^\\circ", pos="above right")
    t = math.radians(-45)
    b.label((0.5 * R * math.cos(t), 0.5 * R * math.sin(t)), "0.5", pos="below right", gap=2, tick=True,
            color="mutedtext")
    b.caption = "the beam far away"

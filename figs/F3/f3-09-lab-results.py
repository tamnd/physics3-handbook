"""F3, Chapter 9, fig:crv-lab-results. The simulated readings of lab:crv-field-here against the World Magnetic Model.

The readings are simulated, not measured: the field of the model at Hanoi at 2027.0 (data/F3/wmm2025), with a
field of local iron added at spot 1 (0.9 microtesla on H and -1.1 on Z) and at spot 2 (0.1 and -0.1), an offset of
the phone (2.1, -3.7, 4.4) microtesla, a turn of the phone about the vertical with a spread of 4 degrees, a tilt
with a spread of 1 degree and a noise of 0.1 microtesla, three times in each position, rounded to 0.1 microtesla.
From them, H = (B_y,A - B_y,B)/2 and Z = (B_z,C - B_z,A)/2 at each spot, with the standard errors of the means of
the three repeats. The graph is Z against H: the two spots with their error bars (ink dots, spot 1 open), the model
(accent cross) and the line of the model's inclination, Z = H tan(31.93 degrees) (accent, dashed). Asserted: spot
1 gives H = 39.47(19), Z = 23.20(18), I = 30.45(23) degrees; spot 2 gives H = 38.78(23), Z = 24.17(26),
I = 31.93(32) degrees; the model gives H = 38.79, Z = 24.17 and I = 31.93.
"""

import math

import numpy as np
from _f3_09 import inclination, wmm, wmm_field

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

# READ[spot][position] = three readings (B_x, B_y, B_z) in microtesla
READ = {1: {"A": [(2.8, 35.6, -19.3), (-1.6, 35.7, -18.9), (0.5, 35.9, -18.9)],
            "B": [(5.6, -43.7, -18.2), (1.5, -43.4, -18.3), (1.4, -42.5, -20.0)],
            "C": [(1.3, 35.7, 27.8), (5.1, 35.6, 27.6), (3.4, 36.3, 26.7)]},
        2: {"A": [(5.4, 34.3, -20.4), (2.0, 35.5, -19.2), (0.3, 35.1, -19.3)],
            "B": [(3.4, -43.0, -19.0), (3.8, -42.8, -19.0), (-0.6, -42.0, -20.6)],
            "C": [(1.8, 35.4, 28.0), (0.1, 34.8, 29.1), (5.4, 34.7, 29.0)]}}


def mean_se(v):
    v = np.asarray(v, float)
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))


def spot(r):
    ya, sya = mean_se([q[1] for q in r["A"]])
    yb, syb = mean_se([q[1] for q in r["B"]])
    za, sza = mean_se([q[2] for q in r["A"]])
    zc, szc = mean_se([q[2] for q in r["C"]])
    h, z = (ya - yb) / 2, (zc - za) / 2
    sh, sz = math.hypot(sya, syb) / 2, math.hypot(sza, szc) / 2
    i = math.degrees(math.atan2(z, h))
    si = math.degrees(math.hypot(h * sz, z * sh) / (h * h + z * z))
    return h, sh, z, sz, i, si, (ya + yb) / 2, (zc + za) / 2


S1, S2 = spot(READ[1]), spot(READ[2])
X, Y, Z = wmm_field(*wmm(2027.0), 21.0285, 105.8542)
HM, ZM, IM = math.hypot(X, Y) / 1e3, Z / 1e3, inclination(X, Y, Z)
assert (round(HM, 2), round(ZM, 2), round(IM, 2)) == (38.79, 24.17, 31.93)
r = lambda s: tuple(round(v, 2) for v in s[:6])
assert r(S1) == (39.47, 0.19, 23.2, 0.18, 30.45, 0.23), r(S1)
assert r(S2) == (38.78, 0.23, 24.17, 0.26, 31.93, 0.32), r(S2)

ALT = ("A graph of the down part Z of the field, from 22 to 26 microtesla, against the horizontal part H, from 37 "
       "to 41 microtesla. A dashed line from the lower left to the upper right is the inclination of the model, "
       "31.93 degrees. A cross on it marks the model at Hanoi, H = 38.79 and Z = 24.17. The filled dot of spot 2, "
       "with error bars of about 0.25 in each direction, sits on the cross. The open dot of spot 1 lies to the right "
       "and below, at H = 39.5 and Z = 23.2, outside its error bars from the line.")


@figure("f3-09-lab-results", size=(WIDE, 2.3), alt=ALT)
def lab_results(c):
    f = ph.Frame(c, (37, 41), (22, 26), box=(0, 0, 3.0, 2.0))
    f.axes("H\\;(\\mu\\mathrm{T})", "Z\\;(\\mu\\mathrm{T})", "", "",
           xticks=[37, 38, 39, 40, 41], yticks=[22, 23, 24, 25, 26], grid=False)
    t = math.tan(math.radians(IM))
    f.curve(lambda h: h * t, 22 / t, 26 / t, color="accent", width=style.CTRL, dash="dashed")
    p = f(HM, ZM)
    for d in ((-1, -1), (1, 1)), ((-1, 1), (1, -1)):
        c.segment(p + np.array(d[0]) * 0.07, p + np.array(d[1]) * 0.07, color="accent", width=style.CURVE)
    c.text(p, "model", pos="above left", gap=5, color="accent")
    f.errorbars([S2[0]], [S2[2]], yerr=[S2[3]], xerr=[S2[1]])
    f.errorbars([S1[0]], [S1[2]], yerr=[S1[3]], xerr=[S1[1]], hollow=True)
    c.text(f(S2[0], S2[2]), "spot 2", pos="below right", gap=4)
    c.text(f(S1[0], S1[2]), "spot 1", pos="below right", gap=4)
    c.label(f(26 / t, 26), "I = 31.93^\\circ", pos="right", color="accent", gap=3)

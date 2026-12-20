"""M2, Chapter 12, fig:itf-two-tones. The two violins of the worked example: d = 2.0 m apart, S1 at 440 Hz and S2 at
441 Hz, each with a fixed phase. The phase difference at a point is phi = k Delta - 2 pi (f2 - f1) t, with the small
difference of the two wave numbers left out (lambda = 343/440 = 0.7795 m). The mean intensity over a few periods,
I/I1 = 2 + 2 cos(phi), seen from above at t = 0, 0.25 s and 0.5 s, with the same bands as fig:itf-two-sources. The
loud line that starts on the middle line, Delta = (f2 - f1) t lambda, is drawn solid. It moves toward S1, the source
of the lower note, and after 1 s the whole pattern is back where it was. The listener P sits at (4 m, 0) on the middle
line: loud at t = 0, half way at 0.25 s, quiet at 0.5 s."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _m2_12d import D_VN, F_VN1, F_VN2, INT_COLORS, INT_LEVELS, LAM_VN, clip, delta, frame_box, hyperbola, shade

ALT = ("Three maps seen from above of the mean intensity of two violins two metres apart, which play notes one "
       "hertz apart, at three times a quarter of a second apart. Dark red loud bands and white quiet bands fan "
       "out from between the violins. A solid curve follows one loud band. From one map to the next it turns "
       "toward the violin S1. A listener P on the middle line is in a loud band in the first map and in a quiet "
       "band in the third.")

BOX = (-0.6, 5.0, -3.0, 3.0)
P = (4.0, 0.0)
K = 2 * math.pi / LAM_VN
DF = F_VN2 - F_VN1
TIMES = ((0.0, "t = 0"), (0.25, "t = 0.25\\ \\mathrm{s}"), (0.5, "t = 0.5\\ \\mathrm{s}"))


def mean_i(x, y, t):
    return 2 + 2 * np.cos(K * delta(x, y, D_VN) - 2 * math.pi * DF * t)


@figure("m2-12-two-tones", size=(FULL, 2.5), panels=3, alt=ALT)
def two_tones(a, b, c):
    vals = []
    for cv, (t, cap) in zip((a, b, c), TIMES):
        shade(cv, lambda xs, y: mean_i(xs, y, t), BOX, INT_LEVELS, INT_COLORS, rows=140, cols=130)
        frame_box(cv, BOX)
        for pts in clip(hyperbola(DF * t * LAM_VN, D_VN, 0.0, BOX[1]), BOX):
            cv.path(pts, color="ink", width=style.VECTOR)
        cv.point((0, D_VN / 2), r=2.4)
        cv.point((0, -D_VN / 2), r=2.4)
        cv.label((0, D_VN / 2), "S_1", pos="right", halo=True, gap=3)
        cv.label((0, -D_VN / 2), "S_2", pos="right", halo=True, gap=3)
        cv.point(P, hollow=True, r=2.8)
        cv.label(P, "P", pos="below", halo=True, gap=4)
        vals.append(float(mean_i(P[0], P[1], t)))
        cv.caption = f"${cap}$"
    assert abs(vals[0] - 4) < 1e-12 and abs(vals[1] - 2) < 1e-9 and vals[2] < 1e-9

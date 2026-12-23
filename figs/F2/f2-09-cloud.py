"""F2, Chapter 9, fig:lsq-cloud. The cloud of refitted pendulum lines (sec:lsq-parameter-uncertainty), simulated.

The 2000 fits CL_A, CL_B, CL_AC of _f2_09 (seed CL_SEED): six values of T^2 drawn about the true line with the
standard deviations PE_UT2, each fitted with the weights 1/PE_UT2^2. (a) The intercept A against the slope B of each
fit as a small grey dot, and the ellipse of one standard uncertainty of P, the covariance matrix [[uB^2, cAB],
[cAB, uA^2]] mapped from the unit circle by its Cholesky factor, centred on the true values (CL_B_TRUE, CL_A_TRUE).
(b) The intercept A' read at the weighted centroid P.xm against B, with the upright ellipse of half-widths P.uB and
P_UAC = 1/sqrt(W). The two panels have the same span in the intercept, so that (b) shows the narrowing. The asserts
check that every dot is in its frame, that the cloud agrees with the formulas, and the numbers of the caption.
"""

import math

from _f2_09 import CL_A, CL_A_TRUE, CL_AC, CL_B, CL_B_TRUE, CL_N, CL_R, CL_RC, CL_SA, CL_SAC, CL_SB, P, P_UAC

from phb.figlib import figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import MARK

assert CL_N == len(CL_A) == len(CL_B) == len(CL_AC) == 2000
assert f"{P.xm:.3f}" == "0.737" and f"{P.uA / P_UAC:.0f}" == "2" and f"{CL_SA / CL_SAC:.0f}" == "2"
assert abs(CL_R - P.r) < 0.02 and abs(CL_RC) < 0.05 and CL_R < -0.85
assert abs(CL_SA / P.uA - 1) < 0.05 and abs(CL_SB / P.uB - 1) < 0.05 and abs(CL_SAC / P_UAC - 1) < 0.05
AC_TRUE = CL_A_TRUE + CL_B_TRUE * P.xm
assert abs(P.cAB + P.xm * P.uB ** 2) < 1e-15                       # u(A', B) = 0 at the centroid
XR = (3.995, 4.055)
YR_A, YR_C = (0.296, 0.348), (3.2605, 3.3125)
assert abs((YR_A[1] - YR_A[0]) - (YR_C[1] - YR_C[0])) < 1e-12
assert all(XR[0] < b < XR[1] for b in CL_B)
assert all(YR_A[0] < a < YR_A[1] for a in CL_A) and all(YR_C[0] < a < YR_C[1] for a in CL_AC)
# the Cholesky factor of the covariance matrix of (B, A)
L11 = P.uB
L21 = P.cAB / P.uB
L22 = math.sqrt(P.uA ** 2 - L21 ** 2)

ALT = ("Two panels of simulated fits, labelled simulated, N = 2000. (a) The intercept A in s^2, from 0.30 to 0.34, "
       "against the slope B in s^2/m, from 4.00 to 4.04. 2000 small grey dots form a narrow cloud that falls from "
       "upper left to lower right, and a red ellipse, tilted the same way, encloses its core. (b) The intercept A' "
       "at the weighted centroid, in s^2, from 3.27 to 3.31, against the same slopes, on the same span as in (a). "
       "The cloud is now an upright ellipse, about half as tall as in (a), and a red upright ellipse encloses its "
       "core.")


def cloud(c, ys, yr, yname, yticks, ell):
    f = ph.Frame(c, XR, yr, box=(0, 0, 2.2, 1.9))
    f.axes("B", yname, "s^2/m", "s^2", xticks=(4.00, 4.02, 4.04), yticks=yticks,
           xticklabels=["4.00", "4.02", "4.04"], yticklabels=[f"{t:.2f}" for t in yticks], grid=False, over=0.12)
    for b, a in zip(CL_B, ys):
        f.point(b, a, color="muted", r=0.45)
    c.path(f.pts(*ell), color="accent", width=style.CURVE, closed=True, layer=MARK)   # over the dots
    return f


def ellipse(x0, y0, l11, l21, l22, n=120):
    ts = [2 * math.pi * k / n for k in range(n)]
    return ([x0 + l11 * math.cos(t) for t in ts], [y0 + l21 * math.cos(t) + l22 * math.sin(t) for t in ts])


@figure("f2-09-cloud", size=(5.2, 2.3), panels=2, share=False, ratios=(1, 1), alt=ALT)
def cloud_fig(a, b):
    fa = cloud(a, CL_A, YR_A, "A", (0.30, 0.31, 0.32, 0.33, 0.34), ellipse(CL_B_TRUE, CL_A_TRUE, L11, L21, L22))
    a.label(fa(XR[0], YR_A[0]), rf"\text{{simulated}},\ N = {CL_N}", pos="above right", gap=4)
    fb = cloud(b, CL_AC, YR_C, "A'", (3.27, 3.28, 3.29, 3.30, 3.31), ellipse(CL_B_TRUE, AC_TRUE, P.uB, 0.0, P_UAC))
    b.label(fb(XR[0], YR_C[0]), rf"\text{{simulated}},\ N = {CL_N}", pos="above right", gap=4)

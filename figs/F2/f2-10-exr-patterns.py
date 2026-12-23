"""F2, Chapter 10, fig:gof-exr-patterns. Four residual plots of simulated line fits to name (exr:gof-patterns).

Each panel shows the normalized residuals of one line fit of _f2_10 with 20 points and u = 1, so d/u = d, with a grey
band from -1 to +1, one vertical scale for all four, and the chi-square of the fit at its top. (a) XP_ARCH.nres
against XP_X, an arch. (b) XP_WAVE.nres against XP_X, a wave. (c) XP_SMALL.nres against XP_X, a scatter too small
for u. (d) XP_DRIFT.nres against the order of reading, XP_DRIFT.nres[k] for k in XP_BY_ORDER, a drift. The asserts
check the numbers of the caption.
"""

from _f2_10 import XP_ARCH, XP_BY_ORDER, XP_DRIFT, XP_ORDER, XP_SMALL, XP_WAVE, XP_X

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

YR = (-5, 6.5)
ORDERED = [XP_DRIFT.nres[k] for k in XP_BY_ORDER]          # in the order of reading
assert len(XP_X) == 20 and (XP_X[0], XP_X[-1]) == (0.5, 10.0)
assert all(f.n == 20 and all(abs(a - b) < 1e-12 for a, b in zip(f.nres, f.res))
           for f in (XP_ARCH, XP_WAVE, XP_SMALL, XP_DRIFT))                        # u = 1
assert sorted(XP_ORDER) == list(range(20)) and [XP_ORDER[k] for k in XP_BY_ORDER] == list(range(20))
A = XP_ARCH.nres
assert (f"{max(A):.1f}", f"{min(A):.1f}", f"{XP_ARCH.chi2:.1f}") == ("4.3", "-2.8", "77.1")
assert A[0] > 2 and A[-1] == max(A) and 6 <= A.index(min(A)) <= 14 and max(A[6:15]) < 0.6   # high ends, low middle
W = XP_WAVE.nres
assert (f"{min(W):.1f}", f"{max(W):.1f}", f"{XP_WAVE.chi2:.1f}") == ("-3.4", "3.6", "77.7")
TROUGHS = [k for k in range(1, 19) if W[k] < -2.5 and W[k] <= W[k - 1] and W[k] <= W[k + 1]]
assert len(TROUGHS) == 3                                    # it rises and falls three times
S = XP_SMALL.nres
assert (f"{min(S):.2f}", f"{max(S):.2f}", f"{XP_SMALL.chi2:.2f}") == ("-0.64", "0.37", "1.26")
assert f"{XP_DRIFT.chi2:.1f}" == "23.1"
FIRST, LAST = ORDERED[:10], ORDERED[10:]
assert all(v < 0 for v in FIRST) and f"{min(FIRST):.1f}" == "-1.7"
assert all(v > 0 for v in LAST) and (f"{min(LAST):.1f}", f"{max(LAST):.1f}") == ("0.1", "2.0")
for v in (A, W, S, ORDERED):
    assert YR[0] < min(v) and max(v) < YR[1] - 0.18 * (YR[1] - YR[0])     # the top stays free for the chi-square

ALT = ("Four plots of normalized residuals d/u, each from -5 to 6.5, with a grey band from -1 to +1 and 20 dots. "
       "(a) Against x from 0 to 10.5, labelled chi^2 = 77.1: the dots are high at both ends, up to +4.3 at the "
       "right, and low in the middle, down to -2.8. (b) Against x, labelled chi^2 = 77.7: the dots rise and fall "
       "three times, between -3.4 and +3.6. (c) Against x, labelled chi^2 = 1.26: every dot lies close to 0, "
       "between -0.64 and +0.37, well inside the band. (d) Against the order of reading from 1 to 20, labelled "
       "chi^2 = 23.1: the first ten dots lie between -1.7 and 0, the last ten between 0.1 and +2.0.")


def panel(c, xs, vals, xr, xticks, xlabel, chi2):
    f = ph.Frame(c, xr, YR, box=(0, 0, 2.0, 1.25))
    f.axes(xlabel, "d/u", "", "", xticks=xticks, yticks=(-4, -2, 0, 2, 4), grid=False, over=0.12)
    c.polygon([f(xr[0], -1), f(xr[1], -1), f(xr[1], 1), f(xr[0], 1)], color="muted", width=style.CONSTR,
              fill=tint("muted", 0.6))
    c.segment(f(xr[0], 0), f(xr[1], 0), color="muted", width=style.CONSTR)
    for x, v in zip(xs, vals):
        f.point(x, v, color="accent", r=1.6)
    c.label(f((xr[0] + xr[1]) / 2, YR[1]), chi2, pos="below", gap=1)


@figure("f2-10-exr-patterns", size=(5.3, 3.6), panels=4, cols=2, share=False, alt=ALT)
def exr_patterns(a, b, c, d):
    for cv, fit in zip((a, b, c), (XP_ARCH, XP_WAVE, XP_SMALL)):
        prec = 2 if fit.chi2 < 10 else 1
        panel(cv, XP_X, fit.nres, (0, 10.5), (0, 5, 10), "x", rf"\chi^2 = {fit.chi2:.{prec}f}")
    panel(d, range(1, 21), ORDERED, (0, 21), (1, 5, 10, 15, 20), r"\text{order}", rf"\chi^2 = {XP_DRIFT.chi2:.1f}")

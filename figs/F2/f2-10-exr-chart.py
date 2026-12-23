"""F2, Chapter 10, fig:gof-exr-chart. The probability of a larger chi-square against the reduced one (exr:gof-chart).

For each nu in NUS, the curve P = chi2_sf(r nu, nu) of _f2_10 against the reduced chi-square r from 0 to 4, with
dashed lines at the probabilities 0.05 and 0.95. The curves cross near r = 1, so each is named away from the bundle: a
dot where it meets the line at 0.05, at r = chi2_quantile(0.95, nu)/nu, and a thin vertical leader from the dot up to
its number, in two staggered rows in the empty upper right. The cases CH_CASES of the exercise lie on the chart. The
asserts check the shape the caption gives and that the numbers stand clear of the curves.
"""

from _f2_10 import CH_CASES, chi2_quantile, chi2_sf

from phb.figlib import figure, style
from phb.figlib import physics as ph

NUS = [1, 2, 3, 4, 5, 10, 20, 50, 100]
XR, YR = (0.0, 4.0), (0.0, 1.0)
BOX = (0, 0, 3.5, 2.6)
ROW = {100: 0.53, 20: 0.53, 5: 0.53, 3: 0.53, 1: 0.53, 50: 0.40, 10: 0.40, 4: 0.40, 2: 0.40}
NAME = {nu: (r"\nu = 1" if nu == 1 else str(nu)) for nu in NUS}


def prob(r, nu):
    return 1.0 if r <= 0 else chi2_sf(r * nu, nu)


RS = sorted({4.0 * k / 400 for k in range(401)} | {1e-4, 4e-4, 1e-3, 3e-3, 6e-3})
FOOT = {nu: chi2_quantile(0.95, nu) / nu for nu in NUS}      # where each curve meets the line at 0.05

assert all(abs(prob(FOOT[nu], nu) - 0.05) < 1e-6 for nu in NUS)
assert all(prob(1e-4, nu) > 0.99 for nu in NUS)
assert all(all(prob(a, nu) >= prob(b, nu) for a, b in zip(RS, RS[1:])) for nu in NUS)    # each curve falls
assert prob(0.8, 1) - prob(1.2, 1) < 0.15 and prob(0.8, 100) - prob(1.2, 100) > 0.8      # slow, and steep near 1
assert all(r <= XR[1] and n in NUS for r, n in CH_CASES)                                  # the cases of the exercise
KX = (BOX[2] - BOX[0]) / (XR[1] - XR[0])                     # drawing per unit of r, about an inch
HALF = {nu: (0.16 if nu == 1 else 0.032 * len(str(nu)) + 0.015) for nu in NUS}     # half the width of a number, in
for nu, y in ROW.items():                                    # inches; each number stands clear of every curve
    hw = HALF[nu] / KX
    assert all(prob(FOOT[nu] + hw * j / 10, m) < y - 0.06 for m in NUS for j in range(-10, 11))
feet = sorted(NUS, key=lambda nu: FOOT[nu])
for row in (0.40, 0.53):                                     # no two numbers of a row touch
    xs = [FOOT[nu] * KX for nu in feet if ROW[nu] == row]
    assert all(b - a > 0.2 for a, b in zip(xs, xs[1:]))

ALT = ("A plot of the probability P, from 0 to 1, against the reduced chi-square chi^2/nu, from 0 to 4, with "
       "dashed horizontal lines at 0.05 and 0.95. Nine curves start at P = 1 at the left and fall to near 0 at the "
       "right. The curve for nu = 1 drops fast at first and then falls slowly across the whole range; the curves "
       "for larger nu stay near 1 longer and then drop more and more steeply near chi^2/nu = 1. Each curve has a dot "
       "where it meets the line at 0.05, and a thin vertical line rises from the dot to its number; from left to "
       "right the dots are 100, 50, 20, 10, 5, 4, 3, 2 and nu = 1, the numbers in two staggered rows near P = 0.4 "
       "and 0.5.")


@figure("f2-10-exr-chart", size=(4.2, 3.2), alt=ALT)
def exr_chart(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"\chi^2/\nu", "P", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0.05, 0.5, 0.95, 1.0),
           yticklabels=("0.05", "0.5", "0.95", ""), grid=False, over=0.12)
    for p in (0.05, 0.95):
        c.segment(f(0, p), f(4, p), color="muted", width=style.CTRL, dash="dashed")
    for nu in NUS:
        f.curve((RS, [prob(r, nu) for r in RS]), color="accent", width=style.VECTOR)
    for nu in NUS:
        x, y = FOOT[nu], ROW[nu]
        c.segment(f(x, 0.05), f(x, y - 0.03), color="muted", width=style.CONSTR)
        f.point(x, 0.05, color="ink", r=1.2)
        c.label(f(x, y - 0.03), NAME[nu], pos="above", gap=1)

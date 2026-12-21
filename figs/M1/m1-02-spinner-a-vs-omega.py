"""M1, Chapter 2, fig:spinner-a-vs-omega.

The sample record of lab:salad-spinner (computed from a model, see SPINNER_* below): the acceleration a against omega^2,
with error bars of one standard uncertainty and the weighted least-squares line a = r omega^2 + c. The text quotes
r = 0.0848(16) m, c = -0.06(20) m/s^2 and chi-square 13.2 for 8 degrees of freedom; the asserts check them. Panel (b)
gives the residuals about the line.
"""

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

# The sample record of lab:salad-spinner: ten points of one run-down, computed from a model (it is not a measurement)
# with the sensor at 0.083 m from the axis and a normal random error of sigma_a = 0.15 m/s^2 + 2 % of a on each value
# (numpy default_rng(20261219)). The rate of turn omega in rad/s, a in m/s^2, sigma_a in m/s^2.
SPINNER_R_MODEL = 0.083
SPINNER_OMEGA = (17.6, 16.1, 14.7, 13.4, 12.2, 11.0, 9.9, 8.8, 7.7, 6.6)
SPINNER_A = (24.96, 22.84, 17.84, 15.97, 12.21, 10.61, 8.33, 6.29, 4.82, 3.69)
SPINNER_SIGMA = (0.66, 0.58, 0.51, 0.45, 0.40, 0.35, 0.31, 0.28, 0.25, 0.22)

W2 = np.array(SPINNER_OMEGA) ** 2
A = np.array(SPINNER_A)
S = np.array(SPINNER_SIGMA)
FIT = ph.linear_fit(W2, A, S)
assert abs(FIT.slope - 0.0848) < 5e-5 and abs(FIT.slope_err - 0.0016) < 5e-5
assert abs(FIT.intercept + 0.06) < 0.005 and abs(FIT.intercept_err - 0.20) < 0.005
assert abs(FIT.chi2 - 13.2) < 0.05 and FIT.dof == 8
RES = A - FIT(W2)
assert float(np.max(np.abs(RES))) < 1.3

ALT = ("A simulated record, not a measurement. "
       "Two panels. Left: ten points of the acceleration a, from about 4 to 25 metres per second squared, against "
       "omega squared, from about 40 to 310, each with an error bar. A straight line of slope 0.0848 metres passes "
       "through them and near the origin. Right: the residuals about the line scatter about zero, within about 1.3 "
       "metres per second squared, with no curve.")


@figure("m1-02-spinner-a-vs-omega", size=(FULL, 2.4), panels=2, ratios=(1.5, 1), share=False, aspect="auto",
        alt=ALT)
def plot(a, b):
    ph.plot_frame(a, 0, 330, 0, 30, x=r"\omega^2", xunit=r"rad^2/s^2", y="a", yunit=r"m/s^2",
                  xticks=(0, 100, 200, 300), yticks=(0, 10, 20, 30))
    ph.fit_line(a, FIT, 0, 330, label=r"a = r\,\omega^2 + c", at=0.6, pos="below right")
    ph.errorbars(a, W2, A, S)
    a.caption = "data and weighted fit"
    ph.plot_frame(b, 0, 330, -2, 2, x=r"\omega^2", y=r"a - a_\text{fit}", yunit=r"m/s^2",
                  xticks=(0, 100, 200, 300), yticks=(-2, -1, 0, 1, 2))
    b.segment((0, 0), (330, 0), color="accent")
    ph.errorbars(b, W2, RES, S)
    b.caption = "residuals"

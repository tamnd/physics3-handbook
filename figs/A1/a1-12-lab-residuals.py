"""A1, Chapter 12, fig:bbg-lab-residuals. The residuals of the Planck fit to the 43 points of FIRAS, in units of the
error of each point, against the wavenumber and the frequency.

Data: data/A1/cobe-firas, the 43 points of Table 4 of Fixsen and others 1996 (fixsen1996), as NASA LAMBDA publishes
it, with the 1-sigma error of each point (diagonal only). The fit is that of fig:bbg-lab-fit: B_nu(T) with T the only
free value, T = 2.725015 K (firas_fit in _a1_12.py). Each dot is r_i = (I_i - B_nu(nu_i, T)) / sigma_i.

Numbers checked below: chi2 = sum r_i^2 = 45.1 for 42 degrees of freedom; 12 points beyond 1 sigma (a normal scatter
gives 31.7 % of 43 = 13.6) and 3 beyond 2 sigma (4.6 % of 43 = 2.0); the largest |r| is 2.51; the mean of r is
small, -0.03, and so is the slope of r against the wavenumber (no trend).
"""

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

K, I, SIG = s.firas()
T_BEST, SIG_T, CHI2_MIN = s.firas_fit()
assert len(K) == 43 and round(T_BEST, 6) == 2.725015
R = (I - s.firas_bnu(K, T_BEST)) / SIG
assert round(float(np.sum(R ** 2)), 1) == 45.1 == round(CHI2_MIN, 1)
N1, N2 = int(np.sum(np.abs(R) > 1)), int(np.sum(np.abs(R) > 2))
assert (N1, N2) == (12, 3) and abs(float(np.abs(R).max()) - 2.51) < 0.005, (N1, N2, np.abs(R).max())
MEAN, SLOPE = float(R.mean()), float(np.polyfit(K, R, 1)[0])
assert abs(MEAN) < 0.2 and abs(SLOPE) < 0.03, (MEAN, SLOPE)
GHZ = s.GHZ_PER_CM

XR, YR = (0.0, 22.0), (-3.0, 3.0)
GT = [100, 200, 300, 400, 500, 600]

ALT = ("A graph of the residuals of the fit, data less curve divided by the error of each point, against the "
       "wavenumber from 0 to 22 per centimetre, with the frequency in gigahertz along the top. The 43 dots scatter "
       "around zero between minus 2.5 and plus 2.5 with no trend. Dashed lines at plus and minus 1 and plus and "
       "minus 2 show that 12 points lie beyond 1 and 3 beyond 2. The sum of the squares is 45.1 for 42 degrees of "
       "freedom.")


@figure("a1-12-lab-residuals", size=(FULL, 2.6), aspect="auto", alt=ALT)
def lab_residuals(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.4, 3.8))
    f.axes(r"1/\lambda", r"(I - I_\nu)/\sigma", r"cm^{-1}", "", xticks=[0, 5, 10, 15, 20],
           yticks=[-3, -2, -1, 0, 1, 2, 3], xticklabels=None, grid=False, xat=YR[0])
    for g in GT:
        c.tick(f(g / GHZ, YR[1]), (0, 1))
        if g > 100:   # the 100 would sit on the title of the y axis
            c.label(f(g / GHZ, YR[1]), str(g), pos="above", size="footnotesize", gap=2.6, tick=True)
    c.path([f(XR[0], YR[1]), f(XR[1], YR[1])], color="ink", width=style.AXIS)
    c.label(f(XR[1], YR[1]) + (0.15, 0), r"\nu\;(\mathrm{GHz})", pos="right")
    c.path([f(XR[0], 0), f(XR[1], 0)], color="ink", width=style.CONSTR)
    for y in (-2, -1, 1, 2):
        c.path([f(XR[0], y), f(XR[1], y)], color="muted", width=style.CONSTR, dash="dashed")
    f.errorbars(K, R, None, color="ink", r=1.5)
    # the counts, bottom right, in the band between -2 and -3, clear of the points
    c.text(f(21.6, -2.3), "12 points beyond 1, 3 beyond 2", pos="left", size="footnotesize")
    c.label(f(21.6, -2.72), r"\chi^2 = 45.1\ \text{for 42 degrees of freedom}", pos="left", size="footnotesize")

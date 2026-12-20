"""M2, Chapter 1, fig:sho-lab-fit. Simulated readings of lab:sho-phone-spring (_m2_01_lab), not a measurement.

(a) T^2 against the hanging mass m, with error bars of 2 T sigma_T (sigma_T = 2 ms), and the straight line that fits
best (equal weights): slope 1.636 s^2/kg, intercept 0.0275 s^2. The line is drawn back to T^2 = 0, which it meets at
m = -m_eff = -16.8 g, from @eq:sho-lab-line. (b) The residuals, T^2 minus the line, in units of 10^-3 s^2,
with the same error bars. They scatter on both sides of zero with no trend, and the largest is about 1.6 times its
error bar.
"""

from _m2_01_lab import FIT, M, MEFF_FIT, RES, SIG_T2, T

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(FIT(-MEFF_FIT)) < 1e-12
assert all(abs(RES) < 2.2 * SIG_T2)

ALT = ("Simulated readings, not a measurement. (a) A graph of the square of the period in seconds squared, from 0 to 0.8, against the hanging mass in "
       "kilograms, from 0 to 0.5. Six points with short error bars lie close to a straight line that rises from "
       "about 0.36 at 0.2 kilograms to about 0.77 at 0.46 kilograms. The line is drawn back to the left until it "
       "meets the mass axis a little to the left of zero, at minus m eff. (b) A graph of the residuals in "
       "units of 0.001 seconds squared, from minus 8 to 8, against the same masses. The six points with their error bars lie "
       "on both sides of the zero line, between about minus 4.5 and plus 5.5, with no pattern.")


@figure("m2-01-lab-fit", size=(FULL, 2.4), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def labfit(a, b):
    f = ph.Frame(a, (-0.06, 0.5), (0, 0.85), box=(0, 0, 3.4, 2.1))
    f.axes("m", "T^2", "kg", "s^2", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0.2, 0.4, 0.6, 0.8], yat=0)
    f.fit_line(FIT, -MEFF_FIT, 0.49, color="accent", width=style.CTRL)
    f.errorbars(M, T ** 2, yerr=SIG_T2)
    f.point(-MEFF_FIT, 0, r=2.0, hollow=True, color="accent")
    a.label(f(-MEFF_FIT, 0), "-m_\\mathrm{eff}", pos="above left", color="accent", gap=4)
    a.label(f(0.33, FIT(0.33)), "\\text{slope } 4\\pi^2/k", pos="above left", color="accent", gap=4)
    a.caption = "the period squared"

    g = ph.Frame(b, (0.15, 0.5), (-8, 8), box=(0, 0, 3.0, 2.1))
    g.axes("m", "T^2 - \\text{line}", "kg", "10^{-3}\\,s^2", xticks=[0.2, 0.3, 0.4, 0.5], yticks=[-8, -4, 0, 4, 8],
           xat=-8, grid=False)
    b.segment(g(0.15, 0), g(0.5, 0), color="accent", width=style.CTRL)
    g.errorbars(M, RES * 1000, yerr=SIG_T2 * 1000)
    b.caption = "the residuals"

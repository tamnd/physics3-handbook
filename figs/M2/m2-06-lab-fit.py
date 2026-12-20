"""M2, Chapter 6, fig:weq-lab-fit. Simulated readings of lab:weq-pulse-speed (_m2_06_lab), not a measurement.

(a) v^2 against the tension F_T read on the luggage scale, with error bars of 2 sigma_v v^2 (sigma_v = 1.5 percent),
and the straight line that fits best (equal weights): slope 12.61 m/kg = 1/mu, intercept 0.6 m^2/s^2. The line is
drawn from F_T = 0, where @eq:weq-speed puts it through the origin. (b) The residuals, v^2 minus the line, with the
same error bars. Each residual is smaller than its error bar, and they show no trend.
"""

from _m2_06_lab import FIT, FT, RES, SIG_V2, V2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Simulated readings, not a measurement. (a) A graph of the speed squared, from 0 to 700 metres squared per "
       "second squared, against the tension, from 0 to 50 newtons. Five points with error bars that grow to the "
       "right lie on a straight line that starts at the origin and rises to about 600 at 47 newtons. A label gives "
       "the slope as 1 over mu. (b) A graph of the residuals, from minus 20 to 20, against the same tensions. The "
       "five points lie on both sides of the zero line, between about minus 8 and plus 6, each inside its error bar.")


@figure("m2-06-lab-fit", size=(FULL, 2.4), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def labfit(a, b):
    f = ph.Frame(a, (0, 50), (0, 700), box=(0, 0, 3.4, 2.1))
    f.axes("F_\\mathrm{T}", "v^2", "N", "m^2/s^2", xticks=[0, 10, 20, 30, 40, 50], yticks=[200, 400, 600])
    f.fit_line(FIT, 0, 50, color="accent", width=style.CTRL)
    f.errorbars(FT, V2, yerr=SIG_V2)
    a.label(f(30, FIT(30)), "\\text{slope } 1/\\mu", pos="above left", color="accent", gap=4)
    a.caption = "the speed squared"

    g = ph.Frame(b, (0, 50), (-20, 20), box=(0, 0, 3.0, 2.1))
    g.axes("F_\\mathrm{T}", "v^2 - \\text{line}", "N", "m^2/s^2", xticks=[0, 10, 20, 30, 40, 50],
           yticks=[-20, -10, 0, 10, 20], xat=-20, grid=False)
    b.segment(g(0, 0), g(50, 0), color="accent", width=style.CTRL)
    g.errorbars(FT, RES, yerr=SIG_V2)
    b.caption = "the residuals"

"""E1, Chapter 5, fig:cap-lab-fit. The simulated readings of lab:cap-epsilon0 (_lab05: C in pF against A/d in m,
with the error bars dC) and the weighted least-squares line (ph.linear_fit with yerr): slope 8.88(30) pF/m, which is
eps0 = 8.88e-12 F/m, and intercept 20(4) pF, the stray capacitance C_s, marked on the axis A/d = 0."""

from _lab05 import C_PF, DC_PF, X

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A graph of the capacitance C in picofarads against A over d in metres, from 0 to 45. Five points with "
       "error bars, at 10, 13.3, 20, 26.7 and 40 metres, lie on a straight line from 20 picofarads at A over d "
       "equal to zero up to about 375 picofarads at 40 metres. The error bars grow toward the small gaps. The line "
       "has the slope epsilon zero.")


@figure("e1-05-lab-fit", size=(WIDE, 2.4), alt=ALT)
def lab_fit(c):
    fit = ph.linear_fit(X, C_PF, DC_PF)
    f = ph.Frame(c, (0, 45), (0, 420), box=(0, 0, 4.6, 2.8))
    f.axes("A/d", "C", "m", "pF", xticks=[0, 10, 20, 30, 40], yticks=[0, 100, 200, 300, 400], grid=True)
    f.fit_line(fit, 0, 44, color="accent")
    f.errorbars(X, C_PF, yerr=DC_PF)
    f.point(0, fit.intercept, color="accent", hollow=True)
    c.label(f(0, fit.intercept), r"C_\mathrm{s}", pos="above left", color="accent")
    c.label(f(30, fit(30)), r"\text{slope} = \varepsilon_0", pos="below right", color="accent")

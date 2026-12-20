"""M2, Chapter 3, fig:rsn-lorentzian. The exact power curve and the Lorentzian of the same peak and width.

(a) Q = 2 and (b) Q = 10. The exact curve is @eq:rsn-power, the dashed curve the Lorentzian of @eq:rsn-lorentzian,
(gamma/2)^2/((omega - omega0)^2 + (gamma/2)^2). Both have the peak 1 at omega0. The exact half-power points are
0.781 and 1.281 for Q = 2 and 0.951 and 1.051 for Q = 10, so they lie gamma/2 from sqrt(omega0^2 + gamma^2/4), not
from omega0: for Q = 2 the exact curve is lopsided, for Q = 10 the two curves are hard to tell apart.
"""

import numpy as np
from _m2_03 import half_power, lorentz, power

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CASES = ((2.0, (0.0, 2.5), [0, 0.5, 1, 1.5, 2, 2.5]), (10.0, (0.75, 1.25), [0.8, 0.9, 1, 1.1, 1.2]))
assert [round(w, 3) for w in half_power(2)] == [0.781, 1.281]

ALT = ("Two graphs of the mean power against the drive frequency, each with the exact curve and a dashed "
       "Lorentzian of the same peak at 1 and the same width. For Q equal to 2 the exact curve is lopsided: it "
       "starts at zero at zero frequency, rises more slowly than the Lorentzian on the left and falls more slowly "
       "on the right. For Q equal to 10 the two curves are hard to tell apart.")


@figure("m2-03-lorentzian", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def lorentzian(*cs):
    for c, (q, (u0, u1), xt) in zip(cs, CASES, strict=True):
        f = ph.Frame(c, (u0, u1), (0, 1.1), box=(0, 0, 3.6, 2.4))
        f.axes(r"\omega/\omega_0", r"\langle P\rangle/P_\mathrm{max}" if q == 2 else "", xticks=xt,
               yticks=[0, 0.5, 1], over=0.15)
        u = np.linspace(max(u0, 1e-3), u1, 900)
        f.curve((u, power(u, q)), color="series1")
        f.curve((u, lorentz(u, q)), color="series2", width=style.VECTOR, dash="dashed")
        if q == 2:
            c.label(f(1.55, float(power(1.55, q))), r"\text{exact}", pos="above right", color="series1")
            c.label(f(0.35, float(lorentz(0.35, q))), r"\text{Lorentzian}", pos="above left", color="series2")
        c.caption = rf"$Q = {q:g}$"

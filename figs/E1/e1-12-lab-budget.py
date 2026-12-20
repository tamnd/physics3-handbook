"""E1, Chapter 12, fig:mxw-lab-budget. (a) The uncertainty budget of c_lab = 1/sqrt(mu0 eps0): each input adds half
its relative uncertainty (eq:mxw-c-uncertainty). eps0 from lab:cap-epsilon0, 4.0 percent, share 2.0; mu0 from
lab:bsv-coil-field, 1.6 percent, share 0.8; mu0 from lab:bsv-coil-balance, 4 percent, share 2.0. The totals are
sqrt(2.0^2 + 0.8^2) = 2.15 and sqrt(2.0^2 + 2.0^2) = 2.83 percent. (b) The two lab values of c, 2.998(65) and
2.987(85) (units 1e8 m/s), and Weber and Kohlrausch (marked 1856), 3.108(44), against the exact c."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 2.99792458
U_EPS, U_FIELD, U_BAL = 4.0, 1.6, 4.0  # percent

ALT = ("Two panels. (a) A bar chart of the share of the uncertainty of the lab value of c, in percent. Epsilon "
       "nought adds 2.0, mu nought from the coil field adds 0.8, and mu nought from the current balance adds 2.0. "
       "Two total bars give 2.15 percent for the pair with the coil field and 2.83 percent for the pair with the "
       "balance. (b) Three values of c with error bars, in units of 10 to the 8 metres per second: the lab with the "
       "coil field, 2.998 plus or minus 0.065, the lab with the balance, 2.987 plus or minus 0.085, and Weber and "
       "Kohlrausch, 3.108 plus or minus 0.044. A dashed line marks the exact value 2.998. Both lab bars cross it; "
       "the bar of Weber and Kohlrausch does not.")


def mu0_eps0(mu0, eps0=8.88e-12):
    return 1 / math.sqrt(mu0 * eps0) / 1e8


@figure("e1-12-lab-budget", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def lab_budget(a, b):
    shares = (U_EPS / 2, U_FIELD / 2, U_BAL / 2,
              math.hypot(U_EPS / 2, U_FIELD / 2), math.hypot(U_EPS / 2, U_BAL / 2))
    names = (r"\varepsilon_0", r"\mu_0\ \text{coil}", r"\mu_0\ \text{balance}", r"\text{total, coil}",
             r"\text{total, balance}")
    f = ph.Frame(a, (0, 3.2), (0.4, 5.6), box=(0, 0, 2.6, 2.0))
    f.axes(r"\text{share}", "", xunit=r"\%", xticks=[0, 1, 2, 3], yticks=[5, 4, 3, 2, 1], yticklabels=names,
           grid=False)
    for k, s in enumerate(shares):
        y = 5 - k
        col = "accent" if k > 2 else "ink"
        a.region([f(0, y - 0.3), f(s, y - 0.3), f(s, y + 0.3), f(0, y + 0.3)], color=col, k=0.6 if k > 2 else 0.75,
                 edge=col)
        a.label(f(s, y), f"{s:.2f}" if k > 2 else f"{s:.1f}", pos="right", color=col, size="footnotesize")
    a.caption = "the budget"

    vals = ((mu0_eps0(1.253e-6), 0.0215), (mu0_eps0(1.262e-6), 0.0283), (3.108, None))
    g = ph.Frame(b, (0.4, 3.6), (2.85, 3.2), box=(0, 0, 3.4, 2.0))
    g.axes("", r"c", yunit=r"10^{8}\,\mathrm{m/s}", xticks=[1, 2, 3],
           xticklabels=[r"\text{coil}", r"\text{balance}", r"\text{1856}"], yticks=[2.9, 3.0, 3.1, 3.2],
           grid=False)
    b.path([g(0.4, C), g(3.6, C)], color="muted", width=style.VECTOR, dash="dashed")
    for k, (v, u) in enumerate(vals, start=1):
        err = 0.044 if u is None else v * u
        g.errorbars([k], [v], [err], color="accent" if k < 3 else "ink")
    b.caption = "three values of c"

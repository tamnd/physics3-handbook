"""F2, Chapter 10, fig:gof-reduced-band. The 95 percent band of the reduced chi-square (sec:gof-degrees-of-freedom).

The band runs from RD_LO to RD_HI, the 2.5th and 97.5th percentiles of chi-square over nu, for nu in RD_NU, joined
by straight pieces between whole nu; the solid line is RD_MED, the median over nu. A dashed line marks 1 and a cross
marks the pendulum fit of Chapter 9, PE_RED at PE_NU. The asserts check the numbers of the caption.
"""

from _f2_10 import PE_NU, PE_RED, RD_HI, RD_LO, RD_MED, RD_NU

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert RD_NU == list(range(1, 51))
AT = {nu: (RD_LO[nu - 1], RD_HI[nu - 1]) for nu in (4, 10, 30)}
assert {nu: (f"{lo:.2f}", f"{hi:.2f}") for nu, (lo, hi) in AT.items()} == {
    4: ("0.12", "2.79"), 10: ("0.32", "2.05"), 30: ("0.56", "1.57")}
assert PE_NU == 4 and f"{PE_RED:.2f}" == "0.40" and AT[4][0] < PE_RED < AT[4][1]
assert max(RD_HI) < 5.2 and RD_LO[0] < 0.001 and f"{RD_HI[0]:.2f}" == "5.02"
assert all(lo < m < hi for lo, m, hi in zip(RD_LO, RD_MED, RD_HI))
assert f"{RD_MED[0]:.2f}" == "0.45" and f"{RD_LO[-1]:.2f}" == "0.65" and f"{RD_HI[-1]:.2f}" == "1.43"

ALT = ("A plot of the reduced chi-square, from 0 to 5.2, against nu, from 0 to 50. A shaded band starts wide "
       "at nu = 1, from nearly 0 to 5.02, and narrows as nu grows, to 0.65 to 1.43 at nu = 50; at nu = 4 it runs "
       "from 0.12 to 2.79, at nu = 10 from 0.32 to 2.05 and at nu = 30 from 0.56 to 1.57. A solid line inside the "
       "band, the median, rises from 0.45 at nu = 1 towards 1. A dashed line runs across at 1. A cross at nu = 4 "
       "and 0.40, labelled pendulum, lies inside the band.")

X0, X1, Y1 = 0, 50, 5.2


@figure("f2-10-reduced-band", size=(4.6, 2.4), panels=1, alt=ALT)
def reduced_band(c):
    f = ph.Frame(c, (X0, X1), (0, Y1), box=(0, 0, 3.5, 1.9))
    f.axes(r"\nu", r"\chi^2/\nu", "", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 1, 2, 3, 4, 5), grid=False,
           over=0.12)
    band = [f(n, lo) for n, lo in zip(RD_NU, RD_LO)] + [f(n, hi) for n, hi in reversed(list(zip(RD_NU, RD_HI)))]
    c.polygon(band, color="accent", width=style.CONSTR, fill=tint("accent", 0.75))
    f.curve((RD_NU, RD_MED), color="accent", width=style.CURVE)
    c.segment(f(X0, 1), f(X1, 1), color="ink", width=style.CONSTR, dash="dashed")
    p, d = f(PE_NU, PE_RED), 0.05
    c.segment(p + (-d, -d), p + (d, d), color="ink", width=style.VECTOR)
    c.segment(p + (-d, d), p + (d, -d), color="ink", width=style.VECTOR)
    c.label(f(PE_NU + 1.5, 0.64), r"\text{pendulum}", pos="right", gap=0)
    c.label(f(30, RD_HI[29]), r"95\%", pos="above", gap=3)
    c.label(f(X1, RD_MED[-1]), r"\text{median}", pos="right", gap=4)

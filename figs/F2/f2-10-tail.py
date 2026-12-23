"""F2, Chapter 10, fig:gof-tail. The two tails of the chi-square density for nu = 8 (sec:gof-reading).

The curve is chi2_pdf for RE_NU = 8. The dark area, in the accent colour, is the upper tail beyond RE_CHI2 = 18, of
area RE_P; the light grey area is the lower tail below SM_CHI2 = 1.6, of area SM_P. Dashed lines mark Q8_LO and Q8_HI,
the 2.5th and 97.5th percentiles. The tail beyond 30, of area below 0.0003, is left out of the drawing. The asserts
check the numbers of the caption.
"""

from _f2_10 import Q8_HI, Q8_LO, RE_CHI2, RE_NU, RE_P, SM_CHI2, SM_NU, SM_P, chi2_cdf, chi2_pdf, chi2_sf

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

NU, X1, Y1 = 8, 30, 0.15
assert RE_NU == SM_NU == NU and RE_CHI2 == 18 and abs(SM_CHI2 - 1.6) < 1e-12
assert (f"{RE_P:.3f}", f"{SM_P:.3f}") == ("0.021", "0.009")
assert abs(RE_P - chi2_sf(RE_CHI2, NU)) < 1e-12 and abs(SM_P - chi2_cdf(SM_CHI2, NU)) < 1e-12
assert (f"{Q8_LO:.2f}", f"{Q8_HI:.2f}") == ("2.18", "17.53")
assert abs(chi2_cdf(Q8_LO, NU) - 0.025) < 1e-6 and abs(chi2_cdf(Q8_HI, NU) - 0.975) < 1e-6
assert chi2_sf(X1, NU) < 0.0003 and chi2_pdf(NU - 2, NU) < 0.9 * Y1 and f"{chi2_pdf(NU - 2, NU):.3f}" == "0.112"

ALT = ("A plot of the chi-square density for nu = 8, from 0 to 0.15, against chi-square from 0 to 30. The curve rises "
       "from 0 to a peak of 0.112 at 6 and falls in a long tail to the right. The area under the curve beyond 18 is "
       "shaded dark and labelled 0.021; the area under the curve from 0 to 1.6 is shaded light grey and labelled 0.009"
       " through a thin leader line. Two vertical dashed lines stand at 2.18 and 17.53, each labelled with its value "
       "near the top.")


def area(f, x0, x1, n=120):
    xs = [x0 + (x1 - x0) * k / n for k in range(n + 1)]
    return [f(x1, 0), f(x0, 0)] + [f(x, chi2_pdf(x, NU)) for x in xs]


@figure("f2-10-tail", size=(4.6, 2.4), panels=1, alt=ALT)
def tail(c):
    f = ph.Frame(c, (0, X1), (0, Y1), box=(0, 0, 3.5, 1.9))
    f.axes(r"\chi^2", r"p(\chi^2)", "", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 0.05, 0.1), grid=False,
           over=0.12)
    c.polygon(area(f, RE_CHI2, X1), color="accent", width=style.CONSTR, fill=tint("accent", 0.3))
    c.polygon(area(f, 0, SM_CHI2), color="muted", width=style.CONSTR, fill=tint("muted", 0.6))
    f.curve(lambda x: chi2_pdf(x, NU), 0, X1, color="ink", width=style.CURVE)
    for q in (Q8_LO, Q8_HI):
        c.segment(f(q, 0), f(q, 0.145), color="muted", width=style.CONSTR, dash="dashed")
        c.label(f(q, 0.137), f"{q:.2f}", pos="right", gap=3)
    c.label(f(20.5, 0.006), f"{RE_P:.3f}", pos="above right", gap=2)
    c.segment(f(1.25, 0.004), f(3.6, 0.02), color="muted", width=style.CONSTR)
    c.label(f(3.6, 0.02), f"{SM_P:.3f}", pos="right", gap=2)
    c.label(f(X1, 0.10), rf"\nu = {NU}", pos="left", gap=1)

"""F2, Chapter 10, fig:gof-wrong-u. The spring of the opening with three stated uncertainties (sec:gof-reading).

Each panel draws the ten residuals OP_F1.res of the spring in mm against OP_M, with bars of plus and minus the stated
u: UN_SMALL, OP_U and UN_LARGE. The residuals do not change with u, since all the weights are equal; chi-square goes
as 1/u^2. The asserts check the numbers of the caption.
"""

from _f2_10 import OP_F1, OP_M, OP_U, UN_CHI_LARGE, UN_CHI_SMALL, UN_LARGE, UN_SMALL

from phb.figlib import figure, style
from phb.figlib import physics as ph

D = OP_F1.res
U = (UN_SMALL, OP_U, UN_LARGE)
CHI = (UN_CHI_SMALL, OP_F1.chi2, UN_CHI_LARGE)
assert U == (0.5, 1.0, 2.5) and OP_F1.nu == 8 and len(D) == 10
assert (f"{UN_CHI_SMALL:.1f}", f"{OP_F1.chi2:.1f}", f"{UN_CHI_LARGE:.2f}") == ("46.3", "11.6", "1.85")
assert all(abs(chi - sum((d / u) ** 2 for d in D)) < 1e-9 for chi, u in zip(CHI, U))
assert sum(abs(d) > UN_SMALL for d in D) == 9                      # (a) nine bars miss zero
assert sum(abs(d) <= OP_U for d in D) == 4                         # (b) four cross zero
assert all(abs(d) - OP_U < 0.6 * OP_U for d in D)                  # the other six end less than 0.6 of a bar short
assert max(abs(d) for d in D) < 0.65 * UN_LARGE                    # (c) every bar crosses, with room to spare
assert (f"{min(D):.2f}", f"{max(D):.2f}") == ("-1.54", "1.30") and max(abs(d) for d in D) + UN_LARGE < 4.1

ALT = ("Three panels, each a plot of the residual d in mm, from -4.5 to 7, against the load m in kg, from 0 to "
       "0.55, with a line at zero and the same ten dots, between -1.54 and +1.30, each with a vertical bar. (a) "
       "Labelled u = 0.5 mm and chi-square = 46.3: the bars are short and nine of the ten miss the zero line. (b) "
       "Labelled u = 1.0 mm and chi-square = 11.6: four bars cross zero and the other six stop a little short of it. "
       "(c) Labelled u = 2.5 mm and chi-square = 1.85: the bars are long and every one crosses zero by a wide margin.")


def panel(c, u, chi):
    f = ph.Frame(c, (0, 0.55), (-4.5, 7), box=(0, 0, 1.45, 1.85))
    f.axes("m", "d", "kg", "mm", xticks=(0, 0.25, 0.5), yticks=(-4, -2, 0, 2, 4), grid=False, over=0.1)
    c.segment(f(0, 0), f(0.55, 0), color="muted", width=style.CONSTR)
    f.errorbars(OP_M, D, yerr=u, color="accent", r=1.6, cap=2.5)
    c.label(f(0.3, 7), rf"u = {u:.1f}\ \mathrm{{mm}}", pos="below", gap=1)
    c.label(f(0.3, 5.4), rf"\chi^2 = {chi:.{2 if chi < 10 else 1}f}", pos="below", gap=1)


@figure("f2-10-wrong-u", size=(5.3, 2.4), panels=3, share=False, ratios=(1, 1, 1), alt=ALT)
def wrong_u(a, b, c):
    for cv, u, chi in zip((a, b, c), U, CHI):
        panel(cv, u, chi)

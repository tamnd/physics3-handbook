"""F2, Chapter 7, fig:cov-lab-results. The simulated readings and the result of the coin lab (_f2_07, lab:cov-coin).

(a) The five diameters and the five heights of the stack of ten coins, each as its deviation from its mean, in mm;
a dashed line marks each mean. (b) The four terms of u_r^2(rho) in percent squared, as bars, the cross term shaded
apart. (c) The density with its error bar of +-u_c, on a broken axis, and the density of the alloy, 8.9 g/cm^3, as a
dashed line. The asserts check the numbers of the text.
"""

from _f2_07 import LAB_D, LAB_DM, LAB_H, LAB_HM, LAB_RHO, LAB_TERMS, LAB_U_RHO, RHO_ALLOY

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = (("m", LAB_TERMS["m"]), ("D", LAB_TERMS["D"]), ("H", LAB_TERMS["H"]), (r"D,\,H", LAB_TERMS["DH"]))
VALS = [f"{1e4 * v:.3f}" for _, v in ROWS]
assert VALS == ["0.087", "0.014", "0.009", "0.013"]
assert f"{LAB_RHO:.3f}" == "7.256" and RHO_ALLOY == 8.9 and LAB_U_RHO < 0.03
DEV = ([x - LAB_DM for x in LAB_D], [x - LAB_HM for x in LAB_H])
assert max(abs(v) for d in DEV for v in d) < 0.045

ALT = ("Three panels. (a) A vertical axis of the deviation from the mean in mm, from -0.04 to 0.04, and two columns "
       "of five dots, labelled D and H, each with a short dashed line at 0. The dots of D lie between about -0.01 and 0.01; "
       "the dots of H spread from about -0.04 to 0.04. (b) Four horizontal bars of the terms of u_r squared of rho in "
       "percent squared, on an axis from 0 to 0.1: m, 0.087; D, 0.014; H, 0.009; and, shaded differently, the cross "
       "term D, H, 0.013. (c) A vertical axis of rho in g/cm^3, broken by two slanted marks between 7.3 and 8.9. Below "
       "the break, ticks at 7.22, 7.26 and 7.30 and a dot at 7.256 with an error bar; above it, a dashed line at 8.9 labelled alloy.")


def readings(c):
    f = ph.Frame(c, (0, 2), (-0.05, 0.05), box=(0, 0, 1.6, 2.1))
    f.axes("", r"x - \bar{x}", "", "mm", xticks=(0.5, 1.5), xticklabels=["D", "H"], yticks=(-0.04, -0.02, 0, 0.02, 0.04),
           grid=False, over=(0.0, 0.12))
    for i, dev in enumerate(DEV):
        x0 = 0.5 + i
        c.segment(f(x0 - 0.35, 0), f(x0 + 0.35, 0), color="muted", width=style.CONSTR, dash="dashed")
        for k, v in enumerate(dev):
            f.point(x0 - 0.24 + 0.12 * k, v, color="accent", r=1.8)


def terms(c):
    f = ph.Frame(c, (0, 0.12), (0, 4.2), box=(0, 0, 2.0, 2.0))
    f.axes(r"u_\mathrm{r}^2", "", r"\%^2", "", xticks=(0, 0.05, 0.1), yticks=[], grid=False, over=(0.03, 0.0))
    for i, ((lab, v), txt) in enumerate(zip(ROWS, VALS, strict=True)):
        y, cov, x = 3.6 - i, i == 3, 1e4 * v
        col = "accent" if cov else "muted"
        c.polygon([f(0, y - 0.3), f(x, y - 0.3), f(x, y + 0.3), f(0, y + 0.3)], color=col, width=style.CTRL,
                  fill=col if cov else "light")
        c.label(f(0, y), lab, pos="left", gap=4)
        c.label(f(x, y), txt, pos="right", gap=3, size="footnotesize")


def density(c):
    lo, hi, h = 7.20, 7.31, 1.4                  # the lower part of the axis, 0 to h
    up, k = 1.9, h / (hi - lo)                   # the place of 8.9 above the break
    Y = lambda r: (r - lo) * k                   # noqa: E731
    c.path([(0, 0), (0, h + 0.05)], color="ink", width=style.AXIS)
    c.path([(0, up - 0.2), (0, up + 0.35)], color="ink", width=style.AXIS, arrow="->")
    for y in (h + 0.05, up - 0.2):
        c.segment((-0.07, y - 0.04), (0.07, y + 0.04), color="ink", width=style.AXIS)
    for t in (7.22, 7.26, 7.30):
        c.tick((0, Y(t)), (1, 0))
        c.label((0, Y(t)), f"{t:.2f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.tick((0, up), (1, 0))
    c.label((0, up), f"{RHO_ALLOY:.1f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((0, up + 0.35), ph.quantity(r"\rho", r"g/cm^3"), pos="right", gap=4)
    ph.errorbars(c, [0.45], [Y(LAB_RHO)], yerr=[k * LAB_U_RHO], color="accent")
    c.label((0.45, Y(LAB_RHO)), f"{LAB_RHO:.3f}", pos="right", gap=6)
    c.segment((0.1, up), (1.1, up), color="muted", width=style.CTRL, dash="dashed")
    c.label((0.6, up), r"\text{alloy}", pos="below", gap=3)


@figure("f2-07-lab-results", size=(FULL, 2.4), panels=3, share=False, ratios=(1, 1.3, 0.95), alt=ALT)
def lab_results(a, b, c):
    readings(a)
    terms(b)
    density(c)

"""S14, Chapter 7, fig:snd-lab-fit. The mean acceleration of the cart of lab:snd-band-cart against 1/m for the three
moving masses 0.812, 1.214 and 1.607 kg (SIMULATED, LAB_* of _s14_07b), with half the range of the three runs as
error bars. The best line through the origin (accent), slope 1.18 N, and the steepest and least steep lines through
the origin and all the error bars (dashed), slopes 1.20 and 1.17 N.
"""

from _s14_07b import LAB_HALF, LAB_HI, LAB_INV, LAB_K, LAB_LO, LAB_MEAN

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{LAB_K:.2f} {LAB_HI:.2f} {LAB_LO:.2f}" == "1.18 1.20 1.17"
X1 = 1.38

ALT = ("A graph of the acceleration a in metres per second squared, from 0 to 1.8, against 1/m in inverse "
       "kilograms, from 0 to 1.4. Three dots with short vertical error bars, at 1/m near 0.62, 0.82 and 1.23, lie "
       "on a straight line through the origin marked 1.18 N. Two dashed lines through the origin, marked 1.20 and "
       "1.17, open a narrow wedge around it.")


@figure("s14-07-lab-fit", size=(4.6, 2.4), aspect="auto", alt=ALT)
def lab_fit(c):
    f = ph.Frame(c, (0, 1.4), (0, 1.8), box=(0.0, 0.0, 3.6, 2.0))
    f.axes("1/m", "a", "kg^{-1}", "m/s^2", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2", "1.4"], yticks=[0, 0.4, 0.8, 1.2, 1.6],
           yticklabels=["0", "0.4", "0.8", "1.2", "1.6"], over=(0.06, 0.08))
    for k in (LAB_HI, LAB_LO):
        f.curve(lambda x, k=k: k * x, 0, X1, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda x: LAB_K * x, 0, X1, color="accent")
    f.errorbars(LAB_INV, LAB_MEAN, yerr=LAB_HALF, r=1.8)
    c.label(f(0.4, LAB_K * 0.4), r"1.18\,\mathrm{N}", pos="below right", color="accent", gap=6)
    c.label(f(X1, LAB_HI * X1), "1.20", pos="left", gap=4)
    c.label(f(X1, LAB_LO * X1), "1.17", pos="below right", gap=3)

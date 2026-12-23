"""F2, Chapter 8, fig:cmb-two-results. Two pairs of results for g (sec:cmb-two-results, _f2_08).

(a) The phone pendulum G_A +- U_A and the classmate's pendulum G_B +- U_B (simulated): the difference is Z_AB = 0.34
times its standard uncertainty. (b) The phone pendulum and the falling ball G_F +- U_F (simulated): the difference is
Z_IND = -3.39 times its standard uncertainty, the two taken as independent. Each dot has a bar of one standard
uncertainty on an axis of g in m/s^2. The asserts check the printed numbers and that every bar lies inside its frame.
"""

from _f2_08 import G_A, G_B, G_F, U_A, U_B, U_F, Z_AB, Z_IND

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LAB_A, LAB_B, LAB_F = f"{G_A:.4f}", f"{G_B:.4f}", f"{G_F:.4f}"
LAB_ZAB, LAB_ZF = f"{Z_AB:.2f}", f"{Z_IND:.2f}"
assert (LAB_A, LAB_B, LAB_F, LAB_ZAB, LAB_ZF) == ("9.8085", "9.8160", "9.6905", "0.34", "-3.39")
XA, XB = (9.775, 9.845), (9.645, 9.845)
assert XA[0] < G_A - U_A and G_B + U_B < XA[1] and XB[0] < G_F - U_F and G_A + U_A < XB[1]

ALT = ("Two panels, each with an axis of g in m/s^2 and two dots with horizontal error bars, one above the other. "
       "(a) The axis runs from 9.775 to 9.845. The phone pendulum at 9.8085, the upper dot, and the classmate's "
       "pendulum, simulated, at 9.8160, the lower dot; the two bars overlap over most of their length. A note reads "
       "zeta = 0.34. (b) The axis runs from 9.645 to 9.845. The phone pendulum at 9.8085, the upper dot, and the "
       "falling ball, simulated, at 9.6905, the lower dot; the two bars are far apart. A note reads zeta = -3.39.")


def xaxis(c, f, ticks, nd, y=0.0):
    """An axis of g alone, with an arrow, ticks and their numbers, at the height y of the frame."""
    x0, x1 = f.xr
    c.path([f(x0, y), f(x1, y) + (0.1, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in ticks:
        c.tick(f(t, y), (0, 1))
        c.label(f(t, y), f"{t:.{nd}f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(x1, y) + (0.1, 0), ph.quantity("g", "m/s^2"), pos="right", gap=3)


def pair(c, xr, ticks, lower, name, zeta):
    f = ph.Frame(c, xr, (0, 1.25), box=(0, 0, 2.3, 1.15))
    xaxis(c, f, ticks, 2)
    f.errorbars([G_A], [0.72], xerr=[U_A], color="accent", r=1.8)
    c.label(f(G_A, 0.72), r"\text{phone pendulum}", pos="above", gap=4, color="accent")
    f.errorbars([lower[0]], [0.3], xerr=[lower[1]], color="ink", r=1.8)
    c.label(f(lower[0], 0.3), name, pos="above", gap=4)
    c.label(f(xr[0], 1.2), rf"\zeta = {zeta}", pos="right", gap=0)


@figure("f2-08-two-results", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def two_results(a, b):
    pair(a, XA, (9.78, 9.80, 9.82, 9.84), (G_B, U_B), r"\text{classmate (simulated)}", LAB_ZAB)
    a.caption = "compatible"
    pair(b, XB, (9.66, 9.70, 9.74, 9.78, 9.82), (G_F, U_F), r"\text{falling ball (simulated)}", LAB_ZF)
    b.caption = "not compatible"

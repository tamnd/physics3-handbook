"""F2, Chapter 8, fig:cmb-difference. The difference of the falling ball and the pendulum (ex:cmb-difference, _f2_08).

d = G_F - G_A as a dot with a bar of +-2u(d), on an axis of d in m/s^2, and a dashed line at d = 0. (a) The two taken
as independent, u(d) = U_D_IND and zeta = Z_IND. (b) With the class of the shared tape, u(d) = U_D_COV and zeta =
Z_COV. The asserts check the printed numbers and that the bar misses zero in both panels.
"""

from _f2_08 import D_AF, U_D_COV, U_D_IND, Z_COV, Z_IND

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LAB_D = f"{D_AF:.4f}"
CASES = ((U_D_IND, Z_IND, "treated as independent"), (U_D_COV, Z_COV, "with the shared tape"))
LABS = [(f"{u:.4f}", f"{z:.2f}") for u, z, _ in CASES]
assert LAB_D == "-0.1180" and LABS == [("0.0348", "-3.39"), ("0.0342", "-3.45")]
X0, X1 = -0.20, 0.04
assert all(X0 < D_AF - 2 * u and D_AF + 2 * u < 0 for u, _, _ in CASES)

ALT = ("Two panels, each with an axis of d in m/s^2 from -0.20 to 0.04 and a dashed vertical line at 0. In each a "
       "dot at -0.1180 has a horizontal bar labelled plus or minus 2u(d) that ends short of the dashed line. "
       "(a) Treated as independent: notes read u(d) = 0.0348 and zeta = -3.39. (b) With the shared tape: notes read "
       "u(d) = 0.0342 and zeta = -3.45. The two bars look almost the same.")


def panel(c, u, z):
    f = ph.Frame(c, (X0, X1), (0, 1), box=(0, 0, 2.3, 1.1))
    c.path([f(X0, 0), f(X1, 0) + (0.1, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (-0.20, -0.15, -0.10, -0.05, 0.0):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.2f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(X1, 0) + (0.1, 0), ph.quantity("d", "m/s^2"), pos="right", gap=3)
    c.segment(f(0, 0), f(0, 1), color="muted", width=style.CTRL, dash="dashed")
    f.errorbars([D_AF], [0.45], xerr=[2 * u], color="accent", r=1.9)
    c.label(f(D_AF, 0.45), r"\pm 2u(d)", pos="below", gap=4, color="accent")
    c.label(f(X0, 1.0), rf"u(d) = {u:.4f},\quad \zeta = {z:.2f}", pos="right", gap=0)


@figure("f2-08-difference", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def difference(a, b):
    for c, (u, z, cap) in zip((a, b), CASES, strict=True):
        panel(c, u, z)
        c.caption = cap

"""S15, Chapter 4, fig:cen-bounce (ex:cen-bounce). A ball of 0.20 kg let go from rest 1.0 m above a hard floor (the
level of zero) bounces back up to 0.60 m (BO_* of _s15_04b.py). Energy bars of K, U_g and E_th at four moments, drawn
with stage_bars of _s15_03b.py: let go (U_g = 1.962 J), at the floor before the bounce (K = 1.962 J), at the floor
after it (K = 1.1772 J, E_th = 0.7848 J) and at the top of the rebound (U_g = 1.1772 J, E_th = 0.7848 J). The bar of
E_th stands for the thermal energy and the sound of the bounce. A dashed grey line marks the total, 1.962 J, which
stays the same. One unit of the drawing for 1.962 J.
"""

from _s15_03b import stage_bars
from _s15_04b import BO_ETH, BO_STAGES, BO_U1, BO_U2

from phb.figlib import figure, style

S = 1 / BO_U1
XS = [0.0, 1.75, 3.5, 5.25]
assert f"{BO_U1:.2f}" == "1.96" and f"{BO_U2:.2f}" == "1.18" and f"{BO_ETH:.2f}" == "0.78"

ALT = ("Four groups of three bars, K, U_g and E_th, headed let go, before the bounce, after the bounce and top of "
       "rebound. Let go: U_g is 1.96 J and the other two have no bar. Before the bounce: K is 1.96 J. After the "
       "bounce: K is 1.18 J and E_th is 0.78 J. Top of rebound: U_g is 1.18 J and E_th is 0.78 J. A dashed grey "
       "line marked total 1.96 J runs across at the top of the tallest bars.")


@figure("s15-04-bounce", size=(5.2, 1.9), alt=ALT)
def bounce(c):
    J1, J2, J3 = r"1.96\,\mathrm{J}", r"1.18\,\mathrm{J}", r"0.78\,\mathrm{J}"
    vals = [{"Ug": J1}, {"K": J1}, {"K": J2, "Eth": J3}, {"Ug": J2, "Eth": J3}]
    stage_bars(c, XS, 0.0, list(BO_STAGES), keys=("K", "Ug", "Eth"), scale=S, w=0.3, gap=0.26, values=vals,
               heads=("let go", "before the bounce", "after the bounce", "top of rebound"), head_y=-0.36)
    c.path([(XS[0] - 0.7, 1.0), (XS[-1] + 0.85, 1.0)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((XS[-1] + 0.85, 1.0), r"1.96\,\mathrm{J}", pos="right", color="muted")
    c.text((XS[-1] + 0.85, 1.12), "total", pos="above right")

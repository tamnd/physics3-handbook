"""S15, Chapter 4, fig:cen-sankey (sec:cen-energy-forms, ex:cen-bounce), the still version of the moving figure
cen-sankey. The Sankey diagram of one bounce of the ball of ex:cen-bounce (BO_* of _s15_04b.py): a band of U_g,
1.962 J, enters from the left; 1.1772 J (60 %) runs straight on as U_g at the top of the rebound, and 0.7848 J (40 %)
bends down as thermal energy and sound. The widths are drawn to scale, 0.55 units for each joule, with sankey of
_s15_04b.py.
"""

from _s15_04b import BO_ETH, BO_U1, BO_U2, sankey

from phb.figlib import figure

S = 0.55                       # units of the drawing for each joule
XS, XE, DROP = 1.6, 3.3, 0.95
assert f"{BO_U1:.2f}" == "1.96" and f"{BO_U2:.2f}" == "1.18" and f"{BO_ETH:.2f}" == "0.78"
assert round(100 * BO_U2 / BO_U1) == 60 and round(100 * BO_ETH / BO_U1) == 40

ALT = ("A Sankey diagram drawn as broad bands. A band of U_g, 1.96 J wide, enters from the left, marked let go. "
       "Part way along it splits. The upper part, 1.18 J or 60 %, runs straight on to an arrow head on the right, "
       "marked top of rebound. The lower part, 0.78 J or 40 %, bends down through a quarter turn to an arrow head "
       "at the bottom, marked thermal energy and sound. The widths of the two bands that leave add up to the width "
       "of the band that enters.")


@figure("s15-04-sankey", size=(5.0, 1.9), alt=ALT)
def sankey_fig(c):
    W = S * BO_U1
    tip_k, tip_t = sankey(c, (0.0, 0.0), BO_U1, BO_U2, S, XS, XE, DROP)
    c.text((-0.08, W / 2 + 0.11), "let go", pos="left")
    c.label((-0.08, W / 2 - 0.11), r"U_g = 1.96\,\mathrm{J}", pos="left")
    c.text((tip_k[0] + 0.08, tip_k[1] + 0.11), "top of rebound", pos="right")
    c.label((tip_k[0] + 0.08, tip_k[1] - 0.11), r"U_g = 1.18\,\mathrm{J}\;(60\,\%)", pos="right")
    c.text((tip_t[0] + 0.3, tip_t[1] + 0.2), "thermal energy and sound", pos="right")
    c.label((tip_t[0] + 0.3, tip_t[1] - 0.02), r"0.78\,\mathrm{J}\;(40\,\%)", pos="right")

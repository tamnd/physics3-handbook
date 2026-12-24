"""S15, Chapter 5, fig:pwr-ex-motor (ex:pwr-motor). (a) An electric motor on a high shelf winds a cord onto its drum
and lifts a load of 10 kg by 2.0 m (MO_M, MO_H of _s15_05b.py), not to scale: the height is drawn at 0.6 units for
each metre, and the load larger than that. The load is dashed where it starts, on the floor, and solid where it
ends, 2.0 m higher. (b) The Sankey diagram of the lift, drawn to scale with sankey_chain of _s15_05b.py, 0.0025 units
for each joule: 300 J of electrical energy (MO_EIN) splits into 196.2 J of U_g of the load (65 %) and 103.8 J of
thermal energy (35 %).
"""

from _s15_05b import MO_EIN, MO_ETA, MO_ETH, MO_H, MO_M, MO_UG, motor, sankey_chain

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.0025                      # units of the drawing for each joule in (b)
K = 0.6                         # units of the drawing for each metre of height in (a)
LW, LH = 0.26, 0.18             # the load as drawn
SHELF, POST = 1.55, -0.9        # the top of the shelf and the x of its post
assert MO_M == 10 and MO_H == 2.0 and MO_EIN == 300
assert f"{MO_UG:.0f}" == "196" and f"{MO_ETH:.0f}" == "104" and round(100 * MO_ETA) == 65

ALT = ("Two parts. (a) An electric motor sits on a high shelf, with two leads at its back marked supply. A cord "
       "runs from the drum of the motor straight down to a load marked m = 10 kg. A dashed outline of the load sits "
       "on the floor, and a dimension line from the floor to the bottom of the load is marked h = 2.0 m. (b) A "
       "Sankey diagram drawn as broad bands. A grey band of electrical energy, 300 J wide, enters from the left. "
       "Part way along it splits. The upper part, U_g = 196 J or 65 %, runs straight on to an arrow head on the "
       "right. The lower part, 104 J or 35 %, bends down to an arrow head at the bottom, marked thermal energy.")


@figure("s15-05-ex-motor", size=(5.0, 2.3), panels=2, ratios=(1.0, 1.1), alt=ALT)
def ex_motor(a, b):
    a.caption = "the lift"
    ph.ground(a, POST - 0.15, 0.95, 0.0)
    a.path([(POST, SHELF - 0.06), (0.12, SHELF - 0.06), (0.12, SHELF), (POST, SHELF)], color="ink",
           width=style.CTRL, closed=True, fill="muted!35")
    a.path([(POST, 0.0), (POST, SHELF - 0.06)], color="ink", width=style.VECTOR)
    drum, lead = motor(a, (-0.13, SHELF + 0.2), drum=0.09)
    a.text((-0.13, SHELF + 0.4), "motor", pos="above")
    a.text((lead[0] - 0.04, lead[1]), "supply", pos="left")
    xc, ye = drum[0] + 0.09, K * MO_H
    a.path([(xc, drum[1]), (xc, ye + LH)], color="ink", width=style.CTRL)
    a.path([(xc - LW / 2, ye), (xc + LW / 2, ye), (xc + LW / 2, ye + LH), (xc - LW / 2, ye + LH)],
           color="ink", width=style.VECTOR, closed=True, fill="muted!50")
    a.path([(xc - LW / 2, 0.0), (xc + LW / 2, 0.0), (xc + LW / 2, LH), (xc - LW / 2, LH)], color="muted",
           width=style.CTRL, closed=True, dash="dashed")
    a.label((xc - LW / 2 - 0.04, ye + LH / 2 - 0.02), r"m = 10\,\mathrm{kg}", pos="left")
    xd = xc + LW / 2 + 0.2
    a.path([(xc + LW / 2 + 0.03, ye), (xd + 0.04, ye)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, (xd, 0.0), (xd, ye), None, ext=False)
    a.label((xd + 0.04, ye / 2), r"h = 2.0\,\mathrm{m}", pos="right")
    b.caption = "the energy"
    tip, (tth,) = sankey_chain(b, (0.0, 0.0), MO_EIN, [(0.5, MO_ETH, "Ug", "Eth")], S, 1.1, 0.6, "elec")
    w = S * MO_EIN
    b.text((0.0, w + 0.06), "electrical energy", pos="above right")
    b.label((-0.08, w / 2), r"300\,\mathrm{J}", pos="left")
    b.label((tip[0] + 0.06, tip[1] + 0.1), r"U_g = 196\,\mathrm{J}", pos="right")
    b.label((tip[0] + 0.06, tip[1] - 0.1), r"(65\,\%)", pos="right")
    b.text((tth[0] + 0.3, tth[1] + 0.2), "thermal energy", pos="right")
    b.label((tth[0] + 0.3, tth[1] + 0.0), r"104\,\mathrm{J}\;(35\,\%)", pos="right")

"""S15, Chapter 5, fig:pwr-ex-motor (ex:pwr-motor). (a) An electric motor on a high shelf winds a cord onto its drum
and lifts a load of 10 kg by 2.0 m (MO_M, MO_H of _s15_05b.py), drawn in metres: the load is dashed where it starts,
on the floor, and solid where it ends, 2.0 m higher. (b) The Sankey diagram of the lift, drawn to scale with
sankey_chain of _s15_05b.py, 0.003 units of the drawing for each joule: 300 J from the supply (MO_EIN) splits into
196.2 J of U_g of the load (65 %) and 103.8 J of thermal energy (35 %).
"""

from _s15_05b import MO_EIN, MO_ETA, MO_ETH, MO_H, MO_M, MO_UG, motor, sankey_chain

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.003                       # units of the drawing for each joule in (b)
LW, LH = 0.3, 0.24              # the load as drawn (m)
SHELF = 2.75                    # the top of the shelf (m)
assert MO_M == 10 and MO_H == 2.0 and MO_EIN == 300
assert f"{MO_UG:.0f}" == "196" and f"{MO_ETH:.0f}" == "104" and round(100 * MO_ETA) == 65

ALT = ("Two parts. (a) An electric motor sits on a high shelf, with two leads at its back marked from the supply. "
       "A cord runs from the drum of the motor straight down to a load marked m = 10 kg. A dashed outline of the "
       "load sits on the floor, and a dimension line from the floor to the bottom of the load is marked h = 2.0 m. "
       "(b) A Sankey diagram drawn as broad bands. A grey band, 300 J wide, enters from the left, marked from the "
       "supply. Part way along it splits. The upper part, U_g = 196 J or 65 %, runs straight on to an arrow head on "
       "the right. The lower part, 104 J or 35 %, bends down to an arrow head at the bottom, marked thermal energy.")


@figure("s15-05-ex-motor", size=(5.0, 2.3), panels=2, ratios=(0.8, 1.2), alt=ALT)
def ex_motor(a, b):
    a.caption = "the lift"
    ph.ground(a, -0.8, 1.2, 0.0)
    a.path([(-0.7, SHELF - 0.08), (0.12, SHELF - 0.08), (0.12, SHELF), (-0.7, SHELF)], color="ink",
           width=style.CTRL, closed=True, fill="muted!35")
    a.path([(-0.7, 0.0), (-0.7, SHELF - 0.08)], color="ink", width=style.VECTOR)
    drum, lead = motor(a, (-0.2, SHELF + 0.17))
    a.text((-0.2, SHELF + 0.38), "motor", pos="above")
    a.text((lead[0] - 0.04, lead[1]), "from the supply", pos="left")
    xc = drum[0] + 0.09
    a.path([(xc, drum[1]), (xc, MO_H + LH)], color="ink", width=style.CTRL)
    a.path([(xc - LW / 2, MO_H), (xc + LW / 2, MO_H), (xc + LW / 2, MO_H + LH), (xc - LW / 2, MO_H + LH)],
           color="ink", width=style.VECTOR, closed=True, fill="muted!50")
    a.path([(xc - LW / 2, 0.0), (xc + LW / 2, 0.0), (xc + LW / 2, LH), (xc - LW / 2, LH)], color="muted",
           width=style.CTRL, closed=True, dash="dashed")
    a.label((xc - LW / 2 - 0.05, MO_H + LH / 2), r"m = 10\,\mathrm{kg}", pos="left")
    xd = xc + LW / 2 + 0.25
    a.path([(xc + LW / 2 + 0.03, MO_H), (xd + 0.04, MO_H)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, (xd, 0.0), (xd, MO_H), None, ext=False)
    a.label((xd + 0.05, MO_H / 2), r"h = 2.0\,\mathrm{m}", pos="right")
    b.caption = "the energy"
    tip, (tth,) = sankey_chain(b, (0.0, 0.0), MO_EIN, [(0.9, MO_ETH, "Ug", "Eth")], S, 1.9, 0.75, "elec")
    w = S * MO_EIN
    b.text((-0.08, w / 2 + 0.1), "from the supply", pos="left")
    b.label((-0.08, w / 2 - 0.1), r"300\,\mathrm{J}", pos="left")
    b.label((tip[0] + 0.08, tip[1] + 0.1), r"U_g = 196\,\mathrm{J}", pos="right")
    b.label((tip[0] + 0.08, tip[1] - 0.1), r"(65\,\%)", pos="right")
    b.text((tth[0] + 0.25, tth[1] + 0.2), "thermal energy", pos="right")
    b.label((tth[0] + 0.25, tth[1] + 0.0), r"104\,\mathrm{J}\;(35\,\%)", pos="right")

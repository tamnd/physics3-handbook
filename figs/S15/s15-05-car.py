"""S15, Chapter 5, fig:pwr-car (sec:pwr-efficiency). The Sankey diagram of a petrol engine for each 100 J of chemical
energy in its fuel (CAR_* of _s15_05b.py, from urone2022, Table 7.2): 30 J becomes work that drives the car, and
70 J becomes thermal energy. Drawn to scale with sankey_chain of _s15_05b.py, 0.008 units for each joule.
"""

from _s15_05b import CAR_TH, CAR_W, sankey_chain

from phb.figlib import figure

S = 0.008
assert (CAR_W, CAR_TH) == (30, 70)

ALT = ("A Sankey diagram drawn as broad bands. A band 100 J wide enters from the left, marked chemical energy of "
       "the fuel. Part way along it splits. The upper part, 30 J or 30 %, runs straight on to an arrow head on the "
       "right, marked work that drives the car. The lower part, 70 J or 70 %, bends down to an arrow head at the "
       "bottom, marked thermal energy.")


@figure("s15-05-car", size=(4.5, 1.7), alt=ALT)
def car_fig(c):
    tip, (tth,) = sankey_chain(c, (0.0, 0.0), 100, [(0.9, CAR_TH, "W", "Eth")], S, 2.0, 0.6, "chem")
    w = S * 100
    c.text((-0.08, w / 2 + 0.1), "chemical energy", pos="left")
    c.label((-0.08, w / 2 - 0.1), r"\text{of the fuel, } 100\,\mathrm{J}", pos="left")
    c.text((tip[0] + 0.08, tip[1] + 0.1), "work that drives the car", pos="right")
    c.label((tip[0] + 0.08, tip[1] - 0.1), r"30\,\mathrm{J}\;(30\,\%)", pos="right")
    c.text((tth[0] + 0.45, tth[1] + 0.2), "thermal energy", pos="right")
    c.label((tth[0] + 0.45, tth[1] + 0.0), r"70\,\mathrm{J}\;(70\,\%)", pos="right")

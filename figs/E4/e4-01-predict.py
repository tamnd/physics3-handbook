"""E4, Chapter 1, fig:bnd-predict. The tray from above with two bare tins far apart.

Lengths in centimetres: the tray is 36 by 30, with foil electrodes along the two short ends (x = 0 and x = 36). A
tin of 7.3 cm across stands at (11, 15) and a tin of 1.0 cm across at (26, 15). The field E0 runs from the left foil
(+) to the right foil (-). The points right in front of each tin, on the side of the higher potential, are P1 at
(11 - 3.65, 15) and P2 at (26 - 0.5, 15). The tins are 15 cm apart, 4 diameters of the larger tin and twice its
distance to the nearest wall, so the picture asks about tins that do not disturb each other much.
"""

from phb.figlib import FULL, figure, style, tint

L, W = 36.0, 30.0
BIG, SMALL = (11.0, 15.0, 3.65), (26.0, 15.0, 0.5)
assert SMALL[0] - BIG[0] == 15.0 and BIG[2] * 2 == 7.3

ALT = ("A rectangular tray seen from above, wider than it is deep, with a thick strip of foil along each short end, "
       "the left one marked plus and the right one minus. An arrow E0 points from left to right. A large disc, "
       "73 millimetres across, stands left of the middle and a small disc, 10 millimetres across, right of the "
       "middle. A dot P1 sits on the left edge of the large disc and a dot P2 on the left edge of the small disc.")


@figure("e4-01-predict", size=(FULL * 0.8, 2.2), alt=ALT)
def predict(a):
    a.view(-4.0, 40.0, -3.0, 33.0)
    a.path([(0, 0), (L, 0), (L, W), (0, W)], color="ink", width=style.CURVE, closed=True)
    a.segment((0.4, 1.0), (0.4, W - 1.0), color="accent", width=style.CURVE * 2.5)
    a.segment((L - 0.4, 1.0), (L - 0.4, W - 1.0), color="accent", width=style.CURVE * 2.5)
    a.label((0.4, W - 1.0), "+", pos="left")
    a.label((L - 0.4, W - 1.0), "-", pos="right")
    a.text((1.0, 1.2), "foil", pos="above right", size="small")
    a.arrow((14.0, 27.0), (22.0, 27.0), color="ink", label="E_0", pos="above")
    for x, y, r in (BIG, SMALL):
        a.circle((x, y), r, color="ink", width=style.CURVE, fill=tint("ink", 0.6))
    a.point((BIG[0] - BIG[2], BIG[1]), "P_1", pos="left", color="accent")
    a.point((SMALL[0] - SMALL[2], SMALL[1]), "P_2", pos="left", color="accent")
    a.text((BIG[0], BIG[1] - BIG[2]), "73 mm", pos="below", size="small")
    a.text((SMALL[0], SMALL[1] - SMALL[2]), "10 mm", pos="below", size="small")

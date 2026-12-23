"""S14, Chapter 8, fig:trd-exr-tug-of-war (exr:trd-tug-of-war, made up: team A 300 kg, team B 200 kg, the pushes
of the ground 1350 N and 1250 N; TUG_* of _s14_08c). Two stick people for each team lean back and hold a level rope;
team A on the left faces right, team B on the right faces left. At the back foot of each team, a friction arrow along
the ground points away from the other team, to scale (K inches for each newton), with its value below the ground.
The names and the masses of the teams are above them. One canvas in inches.
"""

from _s14_08c import TUG_GA, TUG_GB, TUG_MA, TUG_MB, kid

from phb.figlib import figure
from phb.figlib import physics as ph

K = 0.00045                  # inches for each newton
H = 1.0                      # the height of each person
LEAN = -0.12                 # each person leans back
XA = (1.0, 1.5)              # the feet of team A
XB = (3.4, 3.9)              # the feet of team B
assert (TUG_MA, TUG_MB, TUG_GA, TUG_GB) == (300.0, 200.0, 1350.0, 1250.0)

ALT = ("A tug-of-war on level ground. On the left, two stick people of team A, 300 kg, lean back and pull a level "
       "rope to the left. On the right, two stick people of team B, 200 kg, lean back and pull it to the right. At "
       "the back foot of team A an arrow along the ground points left, marked 1350 N. At the back foot of team B a "
       "slightly shorter arrow points right, marked 1250 N.")


@figure("s14-08-exr-tug-of-war", size=(4.9, 1.55), alt=ALT)
def tug(c):
    ph.ground(c, 0.0, 4.9, 0.0)
    hands = []
    for x in XA:
        hand, feet = kid(c, (x, 0.0), h=H, facing=1, arm=-20.0, lean=LEAN)
        hands.append(hand)
    for x in XB:
        hand, feet = kid(c, (x, 0.0), h=H, facing=-1, arm=-20.0, lean=LEAN)
        hands.append(hand)
    y = float(hands[0][1])
    assert all(abs(float(h[1]) - y) < 1e-9 for h in hands)
    ph.rope(c, [(float(hands[0][0]) - 0.15, y), (float(hands[-1][0]) + 0.15, y)])
    c.text((sum(XA) / 2, H + 0.12), "team A, 300 kg", pos="above", gap=2)
    c.text((sum(XB) / 2, H + 0.12), "team B, 200 kg", pos="above", gap=2)

    xa = XA[0] - 0.12 * H
    ta = ph.force(c, (xa, 0.04), (-K * TUG_GA, 0.0), kind="friction")
    c.text(((xa + float(ta[0])) / 2, -0.15), "1350 N", pos="below", gap=2, color="series2")
    xb = XB[1] + 0.12 * H
    tb = ph.force(c, (xb, 0.04), (K * TUG_GB, 0.0), kind="friction")
    c.text(((xb + float(tb[0])) / 2, -0.15), "1250 N", pos="below", gap=2, color="series2")

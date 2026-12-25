"""S15, Chapter 6, fig:imp-newton (ex:imp-newton). A car of 1200 kg at t = 0 with 10 m/s and at t = 6.0 s with
25 m/s, both facing right, the positive direction. On the right of each car its momentum, 12000 and 30000 kg m/s,
from one start line (0.05 units for each 1000 kg m/s). On the upper line the change of momentum, 18000 kg m/s, in a
lighter tint, goes on from the tip of the first arrow; a dashed helper line shows that it ends above the tip of the
second, so that p_initial + delta p = p_final.
"""

from _s15_06a import NEW_DP, NEW_M, NEW_T, NEW_V0, NEW_V1, crash_car, mom_arrow, positive

from phb.figlib import figure
from phb.figlib import physics as ph

KP = 0.05 / 1000
X0 = 1.75
P0, P1 = NEW_M * NEW_V0, NEW_M * NEW_V1
assert P0 == 12000 and P1 == 30000 and NEW_DP == 18000 and NEW_T == 6.0

ALT = ("A car seen from the side, twice, one above the other, both facing right. The upper car is marked t = 0 and "
       "has an arrow with a hollow head to its right marked p initial. The lower car is marked t = 6.0 s and has a "
       "longer momentum arrow marked p final, from the same start line. A lighter arrow marked delta p goes on "
       "from the tip of the first arrow and ends above the tip of the second. A thin arrow between the "
       "cars shows that the positive direction is to the right.")


@figure("s15-06-newton", size=(4.0, 1.5), alt=ALT)
def newton(c):
    ya, yb = 1.0, 0.0
    for y, t, p, lab in ((ya, r"t = 0", P0, r"p_\text{initial}"), (yb, r"t = 6.0\,\mathrm{s}", P1, r"p_\text{final}")):
        ph.ground(c, 0.1, 1.65, y)
        crash_car(c, 0.4, y, s=1.1, zone=None)
        c.label((0.35, y + 0.25), t, pos="left", gap=3)
        mom_arrow(c, (X0, y + 0.3), (X0 + KP * p, y + 0.3))
        c.label((X0 + KP * p / 2, y + 0.35), lab, pos="above", gap=3, color="accent")
    xa, xb = X0 + KP * P0, X0 + KP * P1
    mom_arrow(c, (xa, ya + 0.3), (xb, ya + 0.3), color="accent!60")
    c.label(((xa + xb) / 2, ya + 0.35), r"\Delta p", pos="above", gap=3, color="accent")
    c.helper((xb, ya + 0.22), (xb, yb + 0.38))
    positive(c, (1.9, yb + 0.72), 0.6)

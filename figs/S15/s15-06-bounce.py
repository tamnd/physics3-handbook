"""S15, Chapter 6, fig:imp-bounce (ex:imp-bounce), the still of the moving figure imp-bounce. A ball of 0.50 kg hits
a wall at 6.0 m/s, the positive direction away from the wall (to the right). (a) It stops: p_initial = -3.0 kg m/s,
p_final = 0, delta p = J = +3.0 kg m/s. (b) It bounces back at 4.0 m/s: p_final = +2.0 kg m/s, delta p = J =
+5.0 kg m/s. Each panel has three rows: before, after, and the change of momentum. Momenta are arrows with hollow
heads at 0.3 units for each kg m/s.
"""

from _s15_06a import BNC_DP_BOUNCE, BNC_DP_STOP, BNC_M, BNC_VF, BNC_VI, mom_arrow, positive

from phb.figlib import figure
from phb.figlib import physics as ph

K, R = 0.3, 0.12
YB, YA, YC = 1.25, 0.5, -0.15
PI, PF = BNC_M * BNC_VI, BNC_M * BNC_VF
assert PI == -3.0 and PF == 2.0 and BNC_DP_STOP == 3.0 and BNC_DP_BOUNCE == 5.0

ALT = ("Two panels, each with a wall on the left and three rows. A thin arrow shows that the positive direction is "
       "to the right, away from the wall. (a) Stop: in the top row a ball moves toward the wall, with a momentum "
       "arrow p initial to the left; in the middle row the ball rests at the wall, marked p final = 0; in the "
       "bottom row an arrow delta p = J points to the right. (b) Bounce: the same top row; in the middle row the "
       "ball moves away from the wall with a shorter arrow p final to the right; in the bottom row the arrow delta "
       "p = J points to the right and is longer than in (a).")


def panel(c, dp, pf):
    ph.wall(c, 0.0, YC - 0.25, YB + 0.55, side="left")
    x = 1.45
    ph.ball(c, (x, YB), R)
    mom_arrow(c, (x, YB + 0.27), (x + K * PI, YB + 0.27))
    c.label((x + K * PI / 2, YB + 0.32), r"p_\text{initial}", pos="above", gap=3, color="accent")
    if pf == 0:
        ph.ball(c, (R, YA), R)
        c.label((R + 0.2, YA), r"p_\text{final} = 0", pos="right", gap=0, color="accent")
    else:
        x = 0.6
        ph.ball(c, (x, YA), R)
        mom_arrow(c, (x, YA + 0.27), (x + K * pf, YA + 0.27))
        c.label((x + K * pf / 2, YA + 0.32), r"p_\text{final}", pos="above", gap=3, color="accent")
    mom_arrow(c, (0.3, YC), (0.3 + K * dp, YC))
    c.label((0.3 + K * dp / 2, YC + 0.05), r"\Delta p = J", pos="above", gap=3, color="accent")


@figure("s15-06-bounce", size=(4.4, 2.3), panels=2, ratios=(1.0, 1.0), alt=ALT)
def bounce(a, b):
    a.caption = "stop"
    b.caption = "bounce"
    panel(a, BNC_DP_STOP, 0.0)
    panel(b, BNC_DP_BOUNCE, PF)
    positive(a, (0.35, YC - 0.45), 0.6)

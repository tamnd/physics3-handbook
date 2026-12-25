"""S15, Chapter 6, fig:imp-racket (ex:imp-racket). A tennis ball of 0.057 kg and a racket seen edge on, the positive
direction to the right (the way the ball leaves). (a) Before: the ball moves to the left at 30 m/s, p_initial =
-1.71 kg m/s. (b) On the strings for 4.0 ms: the strings bend and the racket pushes the ball to the right with the
mean force F_avg (an ink arrow from the ball, as a body is a dot). (c) After: the ball moves to the right at 40 m/s,
p_final = +2.28 kg m/s; under it, the change of momentum Delta p = +3.99 kg m/s at the same scale. Velocities are open arrows at 0.02 units for each m/s; momenta arrows with hollow heads at
0.35 units for each kg m/s.
"""

from _s15_03a import open_arrow
from _s15_06a import BALL_PF, BALL_PI, BALL_VF, BALL_VI, mom_arrow, positive, racket

from phb.figlib import figure
from phb.figlib import physics as ph

KV, KP, R = 0.02, 0.35, 0.11
Y = 0.6
assert BALL_VI == -30 and BALL_VF == 40

ALT = ("Three drawings of a racket seen edge on at the left and a tennis ball. (a) Before: the ball moves to the "
       "left toward the strings, with an open arrow v initial above it and an arrow with a hollow head p initial "
       "below it, both pointing left. (b) The ball presses into the bent strings, and a solid arrow F avg from the "
       "ball points to the right. A thin arrow shows that the positive direction is to the right. (c) After: the "
       "ball moves to the right, with a longer open arrow v final and a longer momentum arrow p final, both "
       "pointing right. Under it a third arrow with a hollow head, Delta p, also points right and is longer than both momentum arrows.")


@figure("s15-06-racket", size=(5.2, 1.6), panels=3, ratios=(1.9, 1.55, 2.3), alt=ALT)
def racket_fig(a, b, c):
    a.caption = "before"
    b.caption = "on the strings"
    c.caption = "after"

    racket(a, 0.3, Y)
    x = 1.55
    ph.ball(a, (x, Y), R)
    open_arrow(a, (x, Y + 0.3), (x + KV * BALL_VI, Y + 0.3))
    a.label((x + KV * BALL_VI / 2, Y + 0.36), r"v_\text{initial}", pos="above", gap=3)
    mom_arrow(a, (x, Y - 0.3), (x + KP * BALL_PI, Y - 0.3))
    a.label((x + KP * BALL_PI / 2, Y - 0.36), r"p_\text{initial}", pos="below", gap=3, color="accent")

    racket(b, 0.3, Y, squash=0.06)
    xb = 0.3 - 0.06 + R * 0.8
    b.circle((xb, Y), R, color="ink", width=0.8, fill="muted!80")
    ph.force(b, (xb, Y), (0.65, 0.0), r"F_\text{avg}", color="ink", pos="above")
    positive(b, (0.55, Y - 0.45), 0.6)

    racket(c, 0.3, Y)
    x = 0.65
    ph.ball(c, (x, Y), R)
    open_arrow(c, (x, Y + 0.3), (x + KV * BALL_VF, Y + 0.3))
    c.label((x + KV * BALL_VF / 2, Y + 0.36), r"v_\text{final}", pos="above", gap=3)
    mom_arrow(c, (x, Y - 0.3), (x + KP * BALL_PF, Y - 0.3))
    c.label((x + KP * BALL_PF / 2, Y - 0.36), r"p_\text{final}", pos="below", gap=3, color="accent")
    dp, yd = KP * (BALL_PF - BALL_PI), Y - 0.75
    mom_arrow(c, (x, yd), (x + dp, yd), color="accent!60")
    c.label((x + dp / 2, yd - 0.06), r"\Delta p", pos="below", gap=3, color="accent")

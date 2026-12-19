"""M1, Chapter 7, fig:misconception-bounce-vs-stick (mis:bounce-same-force). A rubber ball and a putty ball of the
same mass m hit the floor at the same speed v. The rubber ball leaves at e v upward, the putty ball stops. The changes
of momentum are (1 + e) m v and m v. The text prints no value of e for this case; the arrows are drawn for e = 0.8,
the value that mis:elastic-means-stretchy gives for a soft rubber ball."""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

E = 0.8
P_IN = -1.0                                  # the momentum before, in units of m v (up is positive)
DP_RUBBER = E - P_IN                         # after - before
DP_PUTTY = 0.0 - P_IN
assert abs(DP_RUBBER - (1 + E)) < 1e-12 and DP_PUTTY == 1.0 and DP_RUBBER / DP_PUTTY <= 2

ALT = ("Two panels. (a) A rubber ball and a putty ball of the same mass. Before the impact each moves down with the "
       "momentum m v. After it the rubber ball moves up with the momentum e m v, and the putty ball lies flat on the "
       "floor and stops. (b) Two upward arrows show the change of momentum of each ball: (1 + e) m v for the rubber "
       "ball and m v for the putty ball. The arrow of the rubber ball is longer. The arrows are drawn for e equal to "
       "0.8.")

K = 1.0      # drawing units per m v
R = 0.22


@figure("m1-07-misconception-bounce-vs-stick", size=(FULL, 2.4), panels=2, ratios=(0.64, 0.36), alt=ALT)
def bounce_vs_stick(a, b):
    # (a) the momentum before and after
    ph.ground(a, -0.6, 4.6)
    top = 2.0
    for x0, name in ((0.0, "rubber"), (2.6, "putty")):
        xb, xa = x0, x0 + 1.15
        a.text((x0 + 0.57, -0.3), name, pos="below")
        ph.ball(a, (xb, top), R)
        ph.force(a, (xb, top - R - 0.05), (0, P_IN * K), "m v", pos="right")
    ph.ball(a, (1.15, R + 0.1), R)
    ph.force(a, (1.15, 2 * R + 0.15), (0, E * K), "e\\, m v", pos="right")
    hb = R * 0.55
    ph.ellipse(a, (3.75, hb), R / 0.55 ** 0.5 * 1.0, hb, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    a.text((3.75, 2 * hb + 0.1), "stops", pos="above")
    a.text((0.0, top + R + 0.15), "before", pos="above")
    a.text((1.15, top + R + 0.15), "after", pos="above")
    a.text((2.6, top + R + 0.15), "before", pos="above")
    a.text((3.75, top + R + 0.15), "after", pos="above")
    # (b) the change of momentum of each ball
    b.segment((-0.4, 0), (2.0, 0), color="ink", width=style.AXIS)
    for x, dp, lab, name in ((0.3, DP_RUBBER, r"(1 + e)\, m v", "rubber"), (1.4, DP_PUTTY, r"m v", "putty")):
        ph.force(b, (x, 0), (0, dp * K), lab, pos="above")
        b.text((x, -0.1), name, pos="below")
    b.segment((0.1, DP_PUTTY * K), (1.2, DP_PUTTY * K), color="muted", width=style.CONSTR, dash="dashed")
    b.label((-0.4, 0.9 * K), r"\Delta p", pos="center")

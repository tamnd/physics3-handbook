"""B1, Chapter 3, fig:bnc-three-spins, Section 3 (spin and angle). Three bounces of a model solid ball with e = 0.75 and
mu = 0.6, all arriving at v_x = 20 m/s and v_y = 6 m/s (16.7 degrees to the floor): no spin, topspin a = R omega =
30 m/s and backspin a = -20 m/s. The program applies the rules of the text: the ball rolls when it leaves if
|u| <= (7/2) mu (1 + e) v_y, u = v_x - a (eq:bnc-roll-condition), and then v_x' = a' = (5 v_x + 2 a)/7
(eq:bnc-roll-speed); otherwise it slides through the contact (eq:bnc-slide). The arrows of the velocity have lengths in
proportion to the speeds; the arcs round each ball show the spin before (left) and after (right), with spans that
grow with |a|. The drawing of the ball is not to scale."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

E, MU, VX, VY = 0.75, 0.6, 20.0, 6.0
LIMIT = 3.5 * MU * (1 + E) * VY


def bounce(a):
    u = VX - a
    if abs(u) <= LIMIT:
        v = (5 * VX + 2 * a) / 7
        return v, v, False
    s = math.copysign(1, u)
    return VX - s * MU * (1 + E) * VY, a + s * 2.5 * MU * (1 + E) * VY, True


CASES = [("no spin", 0.0), ("topspin", 30.0), ("backspin", -20.0)]
OUT = [bounce(a) for _, a in CASES]
ANG_IN = math.degrees(math.atan2(VY, VX))
ANGS = [math.degrees(math.atan2(E * VY, v)) for v, _, _ in OUT]
assert abs(LIMIT - 22.05) < 1e-9 and abs(ANG_IN - 16.7) < 0.05
assert abs(OUT[0][0] - 14.29) < 0.005 and abs(ANGS[0] - 17.5) < 0.05 and not OUT[0][2]
assert abs(OUT[1][0] - 22.86) < 0.005 and abs(ANGS[1] - 11.1) < 0.05 and not OUT[1][2]
assert abs(OUT[2][0] - 13.70) < 0.005 and abs(ANGS[2] - 18.2) < 0.05 and OUT[2][2] and abs(OUT[2][1] + 4.25) < 1e-9
assert abs(MU * (1 + E) * VY - 6.3) < 1e-9

R = 0.40
SCALE = 0.07            # drawing units per m/s

ALT = ("Three panels, (a) no spin, (b) topspin and (c) backspin. In each a ball sits on a hatched floor. An arrow "
       "comes down from the upper left to the ball at 16.7 degrees to the floor, and an arrow leaves the ball to the "
       "upper right, with its angle to the floor marked: 17.5 degrees in (a), 11.1 degrees in (b), where the arrow "
       "is the longest and the lowest, and 18.2 degrees in (c), where it is the shortest. Short dashed level lines "
       "mark the angles. Curved arrows over each ball show the spin: in (a) only after the bounce, forward; in (b) a "
       "long forward arc before and a shorter forward arc after; in (c) a backward arc before and a short "
       "backward arc after.")


def spin_arc(c, a, left, color):
    """A curved arrow round the ball for the spin a: clockwise (forward) for a > 0, on the left or right top."""
    if abs(a) < 1e-9:
        return
    span = 8 + 1.6 * abs(a)
    mid = 125 if left else 55
    a0, a1 = mid - span / 2, mid + span / 2
    c.arc((0, R), R + 0.09, a0, a1, color=color, width=0.9, arrow="<-" if a > 0 else "->")


@figure("b1-03-three-spins", size=(FULL, 2.0), panels=3, alt=ALT)
def three_spins(*cs):
    for c, (name, a), (vx, a2, _), ang in zip(cs, CASES, OUT, ANGS):
        ph.ground(c, -1.9, 2.0, 0.0)
        ph.ball(c, (0, R), r=R)
        din = (math.cos(math.radians(ANG_IN)), -math.sin(math.radians(ANG_IN)))
        L = SCALE * math.hypot(VX, VY)
        tip = (-R * 1.05, 0.14)
        tail = (tip[0] - L * din[0], tip[1] - L * din[1])
        c.arrow(tail, tip, color="series1", width=1.0)
        c.segment(tip, (tip[0] - 1.05, tip[1]), color="muted", width=0.4, dash="dashed")
        c.angle(tip, tail, (tip[0] - 1, tip[1]), label=rf"{ANG_IN:.1f}^\circ", r=18, color="series1")
        Lo = SCALE * math.hypot(vx, E * VY)
        start = (R * 1.05, 0.14)
        dout = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        end = (start[0] + Lo * dout[0], start[1] + Lo * dout[1])
        c.arrow(start, end, color="series2", width=1.0)
        c.segment(start, (start[0] + 1.05, start[1]), color="muted", width=0.4, dash="dashed")
        c.angle(start, (start[0] + 1, start[1]), end, label=rf"{ang:.1f}^\circ", r=20, color="series2")
        spin_arc(c, a, True, "series1")
        spin_arc(c, a2, False, "series2")
        c.caption = name
        c.view(-1.95, 2.05, -0.2, 1.1)

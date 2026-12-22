"""B1, Chapter 3, fig:bnc-superball, Section 3 (spin and angle). A superball thrown with no spin under a table, in the
model of Garwin: no energy is lost (e = 1), the angular momentum about the contact point is kept, and the speed of
the rim at the contact is reversed, u' = -u. With a = R omega (positive for topspin) the floor keeps v + (2/5) a and
reverses v - a; the underside of the table keeps v - (2/5) a and reverses v + a. The program finds the speeds along
the floor, in units of the first speed, with exact fractions: 3/7, -31/49 and -333/343. The vertical speed keeps its
size at each bounce; gravity is neglected over the short path, so the path is drawn in straight pieces. The table
legs are drawn behind the path, and the drawing is not to scale."""

from fractions import Fraction as Q

from phb.figlib import figure, tint
from phb.figlib import physics as ph


def floor(v, a):
    l, u = v + Q(2, 5) * a, -(v - a)
    a2 = (l - u) / Q(7, 5)
    return u + a2, a2


def table(v, a):
    l, w = v - Q(2, 5) * a, -(v + a)
    a2 = (w - l) / Q(7, 5)
    return w - a2, a2


V1 = floor(Q(1), Q(0))
V2 = table(*V1)
V3 = floor(*V2)
assert V1 == (Q(3, 7), Q(10, 7)) and V2[0] == Q(-31, 49) and V3[0] == Q(-333, 343)
assert abs(float(-V3[0]) - 0.97) < 0.005
for v, a in (V1, V2, V3):                       # no energy lost: v^2 + (2/5) a^2 = 1
    assert v * v + Q(2, 5) * a * a == 1

R = 0.06
TOP = 1.0                     # the underside of the table
VY = 1.2                      # the vertical speed in units of the first speed along the floor
H = TOP - 2 * R
P0 = (0.0, R)
P1 = (P0[0] + float(V1[0]) * H / VY, TOP - R)
P2 = (P1[0] + float(V2[0]) * H / VY, R)
P3 = (P2[0] + float(V3[0]) * 1.15 / VY, R + 1.15)
S = (P0[0] - 1.15 / VY, R + 1.15)
X0, X1 = -0.30, 0.62          # the ends of the table top

ALT = ("A side view of a table on a hatched floor. A path of straight pieces with arrows: it comes down from the "
       "upper left, under the left edge of the table, to the floor; it rises steeply to the right to the underside "
       "of the table; it comes down to the left to the floor; and it rises to the left, out from under the table, "
       "above the height of the table top. Small circles mark the ball at the three bounces. The speed along the "
       "floor of each piece is labelled: v, three sevenths v, minus thirty-one forty-ninths v, and minus "
       "three hundred thirty-three three hundred forty-thirds v.")


@figure("b1-03-superball", size=(4.7, 2.5), alt=ALT)
def superball(c):
    ph.ground(c, -1.3, 0.95, 0.0)
    c.polygon([(X0, TOP), (X1, TOP), (X1, TOP + 0.07), (X0, TOP + 0.07)], fill=tint("muted", 0.7), color="ink")
    for x in (X0 + 0.04, X1 - 0.04):
        c.segment((x, 0), (x, TOP), color="muted", width=1.6)
    for p, q in ((S, P0), (P0, P1), (P1, P2), (P2, P3)):
        c.arrow(p, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), color="accent", width=1.0)
        c.segment(p, q, color="accent", width=1.0)
    for p in (P0, P1, P2):
        c.circle(p, R, color="ink", width=0.8, fill="white")
    c.label(((S[0] + P0[0]) / 2, (S[1] + P0[1]) / 2), "v", pos="right")
    c.label(((P0[0] + P1[0]) / 2, (P0[1] + P1[1]) / 2), r"\frac{3}{7}v", pos="right")
    c.label(((P1[0] + P2[0]) / 2, (P1[1] + P2[1]) / 2), r"-\frac{31}{49}v", pos="left")
    c.label(((P2[0] + P3[0]) / 2 - 0.12, (P2[1] + P3[1]) / 2), r"-\frac{333}{343}v", pos="left")

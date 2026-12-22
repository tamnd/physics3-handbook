"""B1, Chapter 3, fig:bnc-stack, Section 5 (stacked balls). Two stacked balls in three frames, in the model of the text:
(a) both fall and reach the floor at v; (b) the large ball has bounced and moves up at e v while the small ball still
moves down at v; (c) after their collision the small ball moves up fast (eq:bnc-stack) and the large ball slowly. The
arrows are drawn for e = 0.8 and the mass ratio of ex:bnc-pingpong, r = 0.0045, with lengths in proportion to the
speeds; the small gap between the balls shows the order of the collisions. The balls are not to scale."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

E, RM = 0.8, 2.7 / 600
V_TOP = (E * (2 + E) - RM) / (1 + RM)
V_BIG = E - RM - RM * V_TOP          # the large ball after the collision, from momentum
assert abs(RM - 0.0045) < 1e-12 and abs(V_TOP - 2.225) < 5e-4
assert abs((V_TOP - V_BIG) - E * (E + 1)) < 1e-12           # the relative speed is e times (e v + v)
assert abs(V_BIG + RM * V_TOP - (E - RM)) < 1e-12           # momentum: M e v - m v = M V' + m v_top
assert 0 < V_BIG < E

RB, RS, K = 0.55, 0.18, 0.45          # radii and drawing units per v

ALT = ("Three frames side by side, each with a large ball on or above a hatched floor and a small ball on top of it. "
       "Arrows for the large ball are on its left, and arrows for the small ball on the right. (a) Both balls a "
       "little above the floor, each with an arrow labelled v pointing down. (b) The large ball touches the floor, with an "
       "arrow labelled e v pointing up; the small ball, a little above it, has an arrow labelled v pointing down. "
       "(c) Both balls above the floor; the small ball, higher up, has a long arrow labelled v top pointing up, and "
       "the large ball a short arrow pointing up.")


def frame(c, yb, gap, vb, vs, lb, ls):
    ph.ground(c, -0.9, 0.9, 0.0)
    ph.ball(c, (0, yb + RB), r=RB)
    ys = yb + 2 * RB + gap + RS
    ph.ball(c, (0, ys), r=RS)
    if vb:
        c.arrow((-0.72, yb + RB), (-0.72, yb + RB + K * vb), color="accent", label=lb, pos="left")
    if vs:
        c.arrow((0.72, ys), (0.72, ys + K * vs), color="accent", label=ls, pos="right")


@figure("b1-03-stack", size=(FULL, 2.6), panels=3, alt=ALT)
def stack(a, b, c):
    frame(a, 0.15, 0.0, -1.0, -1.0, "v", "v")
    a.caption = "falling"
    frame(b, 0.0, 0.12, E, -1.0, "e v", "v")
    b.caption = "after the floor"
    frame(c, 0.3, 0.75, V_BIG, V_TOP, None, r"v_\mathrm{top}")
    c.caption = "after the collision"
    for x in (a, b, c):
        x.view(-1.0, 1.4, -0.3, 3.45)

"""B1, Chapter 3, fig:bnc-predict, the opening question. Left: a squash ball dropped from 1 m, cold and warm. Right: a
ping-pong ball on a basketball, dropped together from 1 m. Question marks ask how high each ball rises; the answers
are in Sections 2 and 5. The drawing is not to scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

H = 1.0
assert H == 1.0

ALT = ("A dashed line 1 metre above a hatched floor, with a dimension arrow marked 1 m at its left end. On the line "
       "sit two small balls labelled cold and warm, and further right a large ball with a much smaller ball on top "
       "of it. Under each of the three, an arrow points down from the line toward the floor. A question mark stands "
       "beside the arrows of the cold and the warm ball and beside the small ball on top.")


@figure("b1-03-predict", size=(4.2, 2.3), alt=ALT)
def predict(c):
    ph.ground(c, -0.4, 4.6, 0.0)
    c.segment((-0.1, H), (4.4, H), color="muted", width=0.6, dash="dashed")
    ph.dimension(c, (-0.2, 0), (-0.2, H), r"1\ \mathrm{m}")
    for x, name in ((0.55, "cold"), (1.55, "warm")):
        ph.ball(c, (x, H + 0.1), r=0.1)
        c.text((x, H + 0.2), name, pos="above")
        c.arrow((x, H - 0.05), (x, 0.35), color="ink", width=0.7)
        c.label((x + 0.12, 0.55), "?", pos="right", color="accent", size="large")
    rb, rs = 0.42, 0.08
    ph.ball(c, (3.4, H + rb), r=rb)
    ph.ball(c, (3.4, H + 2 * rb + rs), r=rs, fill=None)
    c.arrow((3.4, H - 0.05), (3.4, 0.35), color="ink", width=0.7)
    c.label((3.4 + rs, H + 2 * rb + rs), "?", pos="right", color="accent", size="large")

"""S14, Chapter 7, fig:snd-exr-cyclist. The cyclist of exr:snd-cyclist (BIKE_* of _s14_07c, made up: 85 kg, the drag
of the air 12 N and the rolling resistance 6.0 N backward). One canvas in inches. (a) The scene from the side: a
cyclist on a bike on a level road, and a thin arrow marked forward. (b) The cyclist and the bike as one box with
five forces, not to scale (the push of the road forward is the unknown of the problem): the push of the road forward
from the centre, the drag of the air and the rolling resistance backward from the back of the box, a little above and
below the centre line, and the push of the road up and the weight down, of equal length.
"""

from _s14_07c import BIKE_DRAG, BIKE_ROLL

from phb.figlib import figure, style
from phb.figlib import physics as ph

MB = (3.25, 0.62)           # the centre of the box in (b)
BW, BH = 0.5, 0.3
DY = 0.06
assert (BIKE_DRAG, BIKE_ROLL) == (12.0, 6.0)

ALT = ("Two drawings. (a) A cyclist rides a bike on a level road, seen from the side. A thin arrow below points to "
       "the right, marked forward. (b) The cyclist and the bike as a box with five arrows. A long arrow from the "
       "centre marked push of the road points forward. Two shorter arrows from the back of the box point backward, "
       "marked drag of the air and rolling resistance. An arrow marked push of the road points up, and an arrow of "
       "the same length marked weight points down. The arrows are not to scale.")


@figure("s14-07-exr-cyclist", size=(4.6, 1.75), alt=ALT)
def cyclist(c):
    c.text((-0.05, 1.45), "(a)")
    ph.ground(c, -0.05, 1.55, y=0.0)
    rear, front, bb, seat, head = (0.3, 0.22), (1.2, 0.22), (0.68, 0.24), (0.6, 0.62), (1.08, 0.62)
    for p in (rear, front):
        c.circle(p, 0.22, color="ink", width=style.CTRL)
    for p, q in ((rear, seat), (rear, bb), (bb, seat), (bb, head), (seat, head), (head, front)):
        c.path([p, q], color="ink", width=style.CTRL)
    hip, shoulder = (0.6, 0.7), (0.95, 1.0)
    c.path([hip, shoulder], color="ink", width=style.CURVE)
    c.circle((1.03, 1.12), 0.08, color="ink", width=style.VECTOR, fill="white")
    c.path([shoulder, (1.1, 0.68)], color="ink", width=style.CURVE)
    c.path([hip, (0.86, 0.5), bb], color="ink", width=style.CURVE)
    c.arrow((0.45, -0.2), (1.05, -0.2), color="muted", width=style.CTRL)
    c.text((1.05, -0.2), "forward", pos="right", color="muted")

    c.text((1.95, 1.45), "(b)")
    ph.block(c, MB, w=BW, h=BH, fill="muted")
    ph.force(c, MB, (0.8, 0.0), kind="push")
    dr = ph.force(c, (MB[0] - BW / 2, MB[1] + DY), (-0.45, 0.0), kind="drag")
    ro = ph.force(c, (MB[0] - BW / 2, MB[1] - DY), (-0.3, 0.0), kind="friction")
    up = ph.force(c, MB, (0.0, 0.5), kind="normal")
    dn = ph.force(c, MB, (0.0, -0.5), kind="weight")
    c.text((MB[0] + 0.95, MB[1]), "push of the road", pos="below", gap=4)
    c.text(dr, "drag of the air", pos="above left", gap=1, color="series5")
    c.text(ro, "rolling resistance", pos="below left", gap=1, color="series2")
    c.text(up, "push of the road", pos="right", gap=3, color="series3")
    c.text(dn, "weight", pos="right", gap=3, color="series1")

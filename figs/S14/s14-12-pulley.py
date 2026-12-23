"""S14, Chapter 12, fig:spr-pulley (03-spr-tension). A bucket of 5.0 kg (BUCKET_M of _s14_12a.py) hangs at rest from a
light rope over a light smooth pulley; a person on the ground holds the other end. (a) The scene. (b) The free-body
diagram of the bucket: the pull of the rope, 49 N, up, and the weight, 49 N, down. (c) The free-body diagram of the
pulley: two pulls of the rope, 49 N each, down, at the two sides of the wheel, and the pull of the support, 98 N, up,
at the axle. All arrows of (b) and (c) to one scale, K inches for each newton.
"""

import numpy as np

from _s14_12a import BUCKET_M, BUCKET_SUPPORT, BUCKET_T, bucket

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert BUCKET_M == 5.0 and round(BUCKET_T) == 49 and round(BUCKET_SUPPORT) == 98

ALT = ("Three panels. (a) A pulley hangs from a beam. A rope runs over it: on the left it hangs down to a bucket in "
       "the air, and on the right it runs down to the hand of a person who stands on the ground. (b) Under the words "
       "on the bucket, a dot with an arrow up, marked F T equals 49 N, and an arrow of the same length down, "
       "marked F g equals 49 N. (c) Under the words on the pulley, a circle. From its left and right edges two arrows "
       "point down, each marked 49 N. From its middle an arrow twice as long points up, marked 98 N, the pull of "
       "the support.")

K = 0.011                # inches for each newton


@figure("s14-12-pulley", size=(5.25, 2.5), panels=3, ratios=(1.3, 1.0, 1.0), alt=ALT)
def pulley_fig(a, b, c):
    top = 2.3
    ph.ceiling(a, -0.35, 0.35, top)
    pul = ph.pulley(a, (0.0, 2.0), r=0.17, support=(0.0, top))
    left = (-0.17, 1.05)
    hand = ph.person(a, (0.41, 0.0), h=1.3, arm=125.0)
    ph.rope_over(a, pul, left, tuple(hand))
    bucket(a, left)
    ph.ground(a, -0.6, 1.1, 0.0)
    a.text((-0.3, 0.9), "bucket", pos="left", gap=3)
    a.view(-0.95, 1.1, -0.1, 2.4)

    m = np.array([0.0, 1.05])
    F = K * BUCKET_T
    b.text((0.0, 2.1), "on the bucket", pos="center")
    ph.force(b, m, (0.0, F), kind="tension")
    ph.force(b, m, (0.0, -F), kind="weight")
    b.point(tuple(m), r=1.8)
    b.label(tuple(m + (0.0, F)), r"F_T = 49\,\mathrm{N}", pos="right", gap=3, color="series4")
    b.label(tuple(m + (0.0, -F)), r"F_g = 49\,\mathrm{N}", pos="right", gap=3, color="series1")
    b.view(-0.3, 1.2, -0.1, 2.4)

    o = np.array([0.0, 0.85])
    r = 0.2
    c.text((0.0, 2.1), "on the pulley", pos="center")
    c.circle(tuple(o), r, color="ink", width=style.CTRL, fill="muted!20")
    for s, side in ((-1, "left"), (1, "right")):
        ph.force(c, o + (s * r, 0.0), (0.0, -F), kind="tension")
        c.label(tuple(o + (s * r, -F)), r"49\,\mathrm{N}", pos=side, gap=3, color="series4")
    ph.force(c, o, (0.0, K * BUCKET_SUPPORT), kind="tension")
    c.point(tuple(o), r=1.6)
    c.label(tuple(o + (0.0, K * BUCKET_SUPPORT)), r"98\,\mathrm{N}", pos="right", gap=3, color="series4")
    c.view(-0.75, 0.75, -0.1, 2.4)

"""S14, Chapter 13, fig:nla-bucket (01-nla-method). The bucket of ex:nla-bucket (BUCKET_* of _s14_13a.py): 5.0 kg
on a light rope over a light smooth pulley; a person pulls the free end down with 60 N. (a) The scene, with the
acceleration of the bucket up. (b) The free-body diagram of the bucket: the pull of the rope, 60 N, up, and the
weight, 49 N, down, at K inches for each newton. (c) Three pulls on the rope, 60 N, 49.05 N (equal to the weight) and
0, each with its diagram at K2 inches for each newton: F_T > mg gives a > 0, F_T = mg gives a = 0, F_T = 0 gives
a = -g.
"""

import numpy as np

from _s14_03a import acc_arrow
from _s14_12a import bucket
from _s14_13a import BUCKET_T, BUCKET_W, fbd_dot

from phb.figlib import figure
from phb.figlib import physics as ph

assert BUCKET_T == 60.0 and round(BUCKET_W) == 49

ALT = ("Three panels. (a) A pulley hangs from a beam. A rope runs over it: on the left it hangs down to a bucket "
       "in the air, and on the right it runs down to the hand of a person who stands on the ground and pulls. A thin "
       "arrow beside the bucket points up, marked a. (b) Under the words on the bucket, a dot with an arrow up, "
       "marked F T equals 60 N, and a shorter arrow down, marked F g equals 49 N. (c) Three dots side by side. The "
       "first has a long arrow up and a shorter arrow down, marked F T greater than m g and a greater than 0. The "
       "second has two arrows of the same length, up and down, marked F T equals m g and a equals 0. The third has "
       "only the arrow down, marked F T equals 0 and a equals minus g.")

K = 0.011                # inches for each newton in (b)
K2 = 0.0075              # inches for each newton in (c)


@figure("s14-13-bucket", size=(5.25, 2.5), panels=3, ratios=(1.6, 1.3, 2.35), share=False, alt=ALT)
def bucket_fig(a, b, c):
    top = 2.3
    ph.ceiling(a, -0.35, 0.35, top)
    pul = ph.pulley(a, (0.0, 2.0), r=0.17, support=(0.0, top))
    left = (-0.17, 1.3)
    hand = ph.person(a, (0.38, 0.0), h=1.25, arm=135.0)
    ph.rope_over(a, pul, left, tuple(hand))
    mid, _ = bucket(a, left)
    acc_arrow(a, (-0.5, 1.0), (-0.5, 1.4))
    a.label((-0.5, 1.4), "a", pos="above", gap=2)
    ph.ground(a, -0.62, 0.78, 0.0)
    a.view(-0.78, 0.82, -0.1, 2.4)

    m = np.array([0.0, 1.0])
    b.text((0.0, 2.1), "on the bucket", pos="center")
    ph.force(b, m, (0.0, K * BUCKET_T), kind="tension")
    ph.force(b, m, (0.0, -K * BUCKET_W), kind="weight")
    fbd_dot(b, m)
    b.label(tuple(m + (0.0, K * BUCKET_T)), r"F_T = 60\,\mathrm{N}", pos="right", gap=3, color="series4")
    b.label(tuple(m + (0.0, -K * BUCKET_W)), r"F_g = 49\,\mathrm{N}", pos="right", gap=3, color="series1")
    b.view(-0.3, 1.0, -0.1, 2.4)

    cases = ((BUCKET_T, r"F_T > mg", r"a > 0"), (BUCKET_W, r"F_T = mg", r"a = 0"), (0.0, r"F_T = 0", r"a = -g"))
    for i, (t, top_lab, a_lab) in enumerate(cases):
        p = np.array([0.82 * i, 1.25])
        if t > 0:
            ph.force(c, p, (0.0, K2 * t), kind="tension")
        ph.force(c, p, (0.0, -K2 * BUCKET_W), kind="weight")
        fbd_dot(c, p)
        c.label((p[0], 0.62), top_lab, pos="below", gap=2)
        c.label((p[0], 0.35), a_lab, pos="below", gap=2)
    c.view(-0.5, 1.85, -0.1, 2.4)

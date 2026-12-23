"""S14, Chapter 10, fig:frc-push-box (sec:frc-friction; the still of the moving figure frc-push-box). A hand pushes a
box of 10 kg along a level floor, mu_s = 0.5 and mu_k = 0.4 (BOX_* of _s14_10a.py, made up). To the right of the
box, its forces along the floor from a dot, to one scale K: (a) a push of 30 N and a static friction of 30 N; (b) a
push at the limit, 49.05 N, and a static friction of 49.05 N; (c) the box slides: the push stays 49.05 N, and the
kinetic friction is 39.24 N. The forces up and down balance and are not drawn.
"""

import numpy as np

from _s14_09a import hand
from _s14_10a import BOX_KIN, BOX_LIM, BOX_PUSH

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.0095                    # units of the drawing for each newton
BOX = (0.25, 0.2)             # the centre of the box
W, H = 0.5, 0.4
FBD = np.array([1.75, 0.2])   # the dot of the forces along the floor

ALT = ("Three panels, one below the other. In each, a hand on the left pushes a box to the right along a level "
       "floor. To the right of the box is a dot with two arrows: one to the right, marked push of the hand, and one "
       "to the left, marked friction of the floor. (a) The two arrows are short and of equal length. (b) The two "
       "arrows are longer and of equal length. (c) The push is as long as in (b), the friction is shorter, and short "
       "lines behind the box show that it slides.")


@figure("s14-10-push-box", size=(5.0, 3.3), panels=3, cols=1, share=True, alt=ALT)
def push_box(a, b, c):
    for p, push, fric, cap in ((a, BOX_PUSH, BOX_PUSH, "at rest"), (b, BOX_LIM, BOX_LIM, "at the limit"),
                               (c, BOX_LIM, BOX_KIN, "sliding")):
        p.caption = cap
        ph.ground(p, -0.75, 0.75, 0.0)
        ph.block(p, BOX, W, H)
        left = BOX[0] - W / 2
        hand(p, (left - 0.005, 0.27), turn="right", size=0.5)
        if p is c:
            for y in (0.06, 0.12):              # behind the hand, which moves with the box
                p.path([(left - 0.45, y), (left - 0.23, y)], color="muted", width=style.CTRL)
        tp = ph.force(p, FBD, (K * push, 0.0), kind="push")
        tf = ph.force(p, FBD, (-K * fric, 0.0), kind="friction")
        p.point(FBD, r=1.8)
        p.text(tuple(tp), "push of the hand", pos="above left", gap=4)
        p.text(tuple(tf), "friction of the floor", pos="below right", gap=4, color="series2")

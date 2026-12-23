"""S14, Chapter 10, fig:frc-exr-broom (exr:frc-broom, made up). A box of 15 kg on a level floor (BR_* of _s14_10c).
(a) A broom pushes on the left face of the box; its stick points along the push, 50 N forward and 30 N down
(BR_ALONG, BR_UPDOWN). (b) A stiff handle on the right face points along the pull, 50 N forward and 30 N up. In each
panel two push arrows (ink) start where the force acts and show the two parts, to one scale (K units of the drawing
for each newton). The weight, the normal force and the friction are not drawn: the problem asks for them.
"""

import numpy as np

from _s14_10c import BR_ALONG, BR_M, BR_UPDOWN

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (BR_M, BR_ALONG, BR_UPDOWN) == (15.0, 50.0, 30.0)

K = 0.012                      # units of the drawing for each newton
BW, BH = 1.1, 0.7              # the box
X0, X1 = -1.05, 2.15           # the floor, the same in both panels

ALT = ("Two panels, each a box on a level floor, marked box, 15 kg. (a) A broom comes from the upper left, and its "
       "head presses on the left face of the box. From that point two arrows run into the box: one to the right, "
       "marked 50 N, and one straight down, marked 30 N. (b) A stiff handle sticks out of the right face of the box, "
       "up and to the right. From its end two arrows start: one to the right, marked 50 N, and one straight up, "
       "marked 30 N.")


def floor_box(c):
    ph.ground(c, X0, X1, 0.0)
    c.path([(0, 0), (BW, 0), (BW, BH), (0, BH)], color="ink", width=style.VECTOR, closed=True, fill="muted!25")
    c.text((BW / 2, BH), "box, 15 kg", pos="above", gap=4)


@figure("s14-10-exr-broom", size=(5.2, 1.5), panels=2, share=True, alt=ALT)
def broom(a, b):
    # (a) the broom: its head on the left face, its stick back along the push
    floor_box(a)
    p = np.array([0.0, 0.44])
    e = np.array([-BR_ALONG, BR_UPDOWN]) / np.hypot(BR_ALONG, BR_UPDOWN)
    a.rounded_rect(-0.07, p[1] - 0.15, 0.0, p[1] + 0.15, 0.02, color="ink", width=style.CTRL, fill="muted!55")
    a.path([tuple(p + 0.07 * e), tuple(p + 1.05 * e)], color="ink", width=style.CURVE)
    a.text(tuple(p + 1.05 * e), "broom", pos="above", gap=3)
    q = p + (0.06, 0.0)
    ph.force(a, q, (K * BR_ALONG, 0.0), kind="push")
    a.text(tuple(q + (K * BR_ALONG / 2, 0.0)), "50 N", pos="above", gap=3)
    ph.force(a, q, (0.0, -K * BR_UPDOWN), kind="push")
    a.text(tuple(q + (0.0, -K * BR_UPDOWN / 2)), "30 N", pos="right", gap=4)
    a.caption = "the broom pushes"
    # (b) the handle: a bar out of the right face along the pull, with a grip across its end
    floor_box(b)
    r = np.array([BW, 0.42])
    e = np.array([BR_ALONG, BR_UPDOWN]) / np.hypot(BR_ALONG, BR_UPDOWN)
    end = r + 0.36 * e
    nrm = np.array([-e[1], e[0]])
    b.path([tuple(r), tuple(end)], color="ink", width=style.CURVE)
    b.path([tuple(end - 0.09 * nrm), tuple(end + 0.09 * nrm)], color="ink", width=style.CURVE)
    ph.force(b, end, (K * BR_ALONG, 0.0), kind="push")
    b.text(tuple(end + (K * BR_ALONG / 2, 0.0)), "50 N", pos="below", gap=3)
    ph.force(b, end, (0.0, K * BR_UPDOWN), kind="push")
    b.text(tuple(end + (0.0, K * BR_UPDOWN / 2)), "30 N", pos="right", gap=4)
    b.caption = "the handle pulls"

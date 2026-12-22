"""S14, Chapter 7, fig:snd-class-setup. The class experiment of sec:snd-pull-and-response, not to scale: a level track
on a bench, a motion sensor at its left end, a dynamics cart with a force sensor and two metal bars on top, a string
from the hook of the force sensor to the hand of a student at the right, and a screen that shows the reading of the
force sensor. No numbers.
"""

from _s14_07a import sensor

from phb.figlib import figure, style
from phb.figlib import physics as ph

TOP = 0.9                   # the top of the bench
TY = TOP + 0.07             # the top of the track
CX = 1.7                    # the middle of the cart
PH, SX, ARM = 1.6, 4.55, 157.0     # the student: height, feet, angle of the arm

ALT = ("A bench with a long level track on it, seen from the side. A motion sensor stands at the left end of the "
       "track. A cart on the track carries two metal bars and a force sensor. A string runs level from the hook of "
       "the force sensor to the hand of a student who stands beyond the right end of the bench. A screen on a stand "
       "near the left end shows a wobbly trace.")


@figure("s14-07-class-setup", size=(5.2, 2.2), alt=ALT)
def setup(c):
    ph.ground(c, -0.25, 5.15, 0.0)
    # the bench and the track
    c.path([(-0.05, TOP), (3.9, TOP)], color="ink", width=style.VECTOR)
    for x in (0.0, 3.75):
        c.path([(x, TOP), (x, 0.0)], color="ink", width=style.VECTOR)
    c.rounded_rect(0.0, TOP, 3.8, TY, 0.01, color="ink", width=style.CTRL, fill="muted!30")
    c.rounded_rect(3.74, TY, 3.8, TY + 0.09, 0.01, color="ink", width=style.CTRL, fill="muted!60")
    c.text((2.9, TOP), "track", pos="below", gap=3)
    # the motion sensor
    c.rounded_rect(0.02, TY, 0.3, TY + 0.28, 0.02, color="ink", width=style.CTRL, fill="muted!45")
    c.circle((0.3, TY + 0.14), 0.07, color="ink", width=style.CTRL, fill="white")
    c.text((0.12, TOP - 0.02), "motion sensor", pos="below right", gap=3)
    # the cart, the bars and the force sensor
    body = ph.cart(c, (CX, TY), w=0.8, h=0.2, color="muted")
    top = body.side("top")[1]
    for k in range(2):
        c.rounded_rect(CX - 0.35, top + 0.06 * k, CX - 0.05, top + 0.06 * (k + 1), 0.01, color="ink",
                       width=style.CTRL, fill="ink!55")
    hook = sensor(c, (CX + 0.2, top))
    # the string and the student
    hand = ph.person(c, (SX, 0.0), h=PH, arm=ARM)
    c.path([tuple(hook), (float(hand[0]), float(hook[1]))], color="ink", width=style.CTRL)
    c.text(((hook[0] + hand[0]) / 2 + 0.3, hook[1]), "string", pos="above", gap=3)
    # the screen on its stand
    c.path([(0.6, TY), (0.6, 1.45)], color="ink", width=style.VECTOR)
    c.path([(0.48, TY), (0.72, TY)], color="ink", width=style.VECTOR)
    c.rounded_rect(0.15, 1.45, 1.05, 1.95, 0.04, color="ink", width=style.VECTOR, fill="white")
    c.path([(0.23, 1.7), (0.35, 1.73), (0.45, 1.66), (0.57, 1.72), (0.67, 1.68), (0.79, 1.74), (0.89, 1.67),
            (0.97, 1.71)], color="ink", width=style.CTRL)
    c.text((0.6, 1.95), "screen", pos="above", gap=3)
    # the names of the bars and of the force sensor
    c.path([(CX - 0.2, top + 0.12), (CX - 0.1, 1.75)], color="muted", width=style.CTRL)
    c.text((CX - 0.1, 1.75), "metal bars", pos="above", gap=2)
    c.path([(CX + 0.25, top + 0.16), (CX + 0.8, 1.75)], color="muted", width=style.CTRL)
    c.text((CX + 0.8, 1.75), "force sensor", pos="above", gap=2)

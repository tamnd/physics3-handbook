"""S14, Chapter 9, fig:wgt-kitchen-scale (sec:wgt-scales). The bowl of flour of ex:wgt-flour (0.500 kg with the bowl) on
a kitchen scale. (a) At rest: the pan pushes up with 4.905 N, and the scale shows 4.905 / 9.81 kg = 500 g. (b) A
finger presses down on the flour with 1.0 N: the pan pushes up with 5.905 N, and the scale shows 602 g. The readings
come from _s14_09a (FLOUR_READ, FINGER_READ).
"""

from _s14_09a import FINGER_READ, FLOUR_READ, bowl, kitchen_scale, leader, reading

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A bowl of flour on the pan of a kitchen scale on a hatched table; a display beside the scale "
       "shows 500 g. (b) The same bowl and scale, with an arrow pressing down on the flour, marked push of the "
       "finger; the display shows 602 g.")


def scene(c, text):
    ph.ground(c, -0.5, 0.5, 0.0)
    pan = kitchen_scale(c, (0.0, 0.0))
    top = bowl(c, tuple(pan))
    reading(c, (0.85, 0.07), text, w=0.5, h=0.18)
    leader(c, (0.35, 0.07), (0.6, 0.07))
    return top


@figure("s14-09-kitchen-scale", size=(4.6, 1.6), panels=2, alt=ALT)
def kitchen(a, b):
    a.caption = "at rest"
    top = scene(a, f"{1000 * FLOUR_READ:.0f} g")
    a.path([(top[0], top[1] + 0.4), (top[0], top[1] + 0.4)], color=None)   # the same height as (b), for alignment

    b.caption = "pressed by a finger"
    top = scene(b, f"{1000 * FINGER_READ:.0f} g")
    ph.force(b, (top[0], top[1] + 0.4), (0.0, -0.4), kind="push")
    b.text((top[0], top[1] + 0.2), "push of the finger", pos="right", gap=4)

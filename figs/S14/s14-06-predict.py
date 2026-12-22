"""S14, Chapter 6, fig:fst-predict. The prediction of the chapter: a stick has hit a puck, which slides on across the
ice of a lake with nobody to push it. The open arrow is its velocity; the dashed line and the question mark ask what
happens next. No scale.
"""

from _s14_06a import floor_strip, open_arrow, puck, stick

from phb.figlib import figure, style

Y = 0.0

ALT = ("A long strip of ice seen from the side. At the left a hockey stick rests on the ice, and a little to its "
       "right a puck slides away from it. An open arrow from the puck points to the right. A dashed line goes on "
       "along the ice to the right and ends at a question mark.")


@figure("s14-06-predict", size=(4.6, 1.5), alt=ALT)
def predict(c):
    floor_strip(c, -0.6, 4.0, Y, "ice")
    c.text((3.7, Y - 0.06), "ice", pos="below")
    stick(c, (0.3, Y), length=1.0, angle=120.0)
    puck(c, 1.0, Y)
    open_arrow(c, (1.25, Y + 0.25), (2.05, Y + 0.25), w=0.04, head=0.15)
    c.path([(1.2, Y + 0.04), (3.35, Y + 0.04)], color="muted", width=style.CTRL, dash="dashed")
    c.text((3.5, Y + 0.08), "?", pos="center", size="large")

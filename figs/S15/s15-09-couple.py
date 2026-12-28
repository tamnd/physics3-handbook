"""S15, Chapter 9, fig:trq-couple (sec:trq-balance). A bar lies flat; a force F pushes down (in the drawing) at its
left end and an equal force F pushes up at its right end, so the net force is zero. The forces lie on lines a distance
d apart. The axis mark sits at the middle of the bar, and a curved arrow about it shows that both forces turn the bar
counterclockwise. The text gives 5.0 N and 0.40 m (_s15_09b.CP_F, CP_D).
"""

from _s15_09b import axis_mark, bar, turn

from phb.figlib import figure
from phb.figlib import physics as ph

L = 2.0                 # the bar, in the units of the drawing
YB = 0.0                # the middle line of the bar
T = 0.12                # the thickness of the bar
FL = 0.5                # the length of a force arrow

ALT = ("A long thin bar seen from above. At its left end an arrow marked F points down, and at its right end an "
       "arrow of the same length marked F points up. A small circle with a dot marks the middle of the bar, and a "
       "curved arrow around it turns counterclockwise. Below the bar a double arrow marked d spans the distance "
       "between the lines of the two forces.")


@figure("s15-09-couple", size=(2.6, 1.8), alt=ALT)
def couple(c):
    bar(c, 0.0, L, YB + T / 2, t=T)
    ph.force(c, (0.0, YB), (0.0, -FL), "F", kind="push", pos="left")
    ph.force(c, (L, YB), (0.0, FL), "F", kind="push", pos="right")
    axis_mark(c, (L / 2, YB), r=0.05)
    turn(c, (L / 2, YB), 0.32, 15, 165)
    for x in (0.0, L):
        c.segment((x, -FL - 0.05 if x == 0.0 else YB - T / 2 - 0.05), (x, -FL - 0.28), color="muted", width=0.4)
    ph.dimension(c, (0.0, -FL - 0.2), (L, -FL - 0.2), "d", offset=-0.001, ext=False)

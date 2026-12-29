"""S15, Chapter 13, fig:flu-wing (sec:flu-bernoulli). A wing section (a cambered shape, tilted 6 degrees) in a flow
from the left. Drawn streamlines (a sketch, not a solution of the flow; streamline of _s15_13b.py) rise a little
ahead of the wing, follow its curve and leave it turned down. Words: lower pressure above the wing, higher pressure
below, and an arrow up for the push of the air on the wing. No numbers.
"""

from _s15_13b import streamline, wing_profile

from phb.figlib import figure, style
from phb.figlib import physics as ph

Y0 = (-1.0, -0.7, -0.4, 0.4, 0.7, 1.0)   # the heights of the streamlines far ahead

ALT = ("A wing seen from the side, rounded at the front on the left and thin at the back on the right, tilted a "
       "little. Six streamlines with arrows come in level from the left, three above the wing and three below. "
       "They rise a little ahead of the wing, follow its curve and leave it sloping down to the right. Above the "
       "wing are the words lower pressure, and below it the words higher pressure. An arrow points up from the "
       "wing, marked push of the air.")


@figure("s15-13-wing", size=(3.4, 2.6), alt=ALT)
def wing_fig(c):
    for y0 in Y0:
        pts = streamline(y0)
        c.path(pts, color="series1", width=style.CTRL)
        c.path(pts[-8:], color="series1", width=style.CTRL, arrow="->")
    c.path(wing_profile(), color="ink", width=style.CURVE, closed=True, fill="muted!35")
    c.text((0.56, 0.2), "lower pressure", pos="left")
    c.text((0.45, -0.16), "higher pressure", pos="below")
    tip = ph.force(c, (0.62, 0.03), (0.0, 1.1), kind="push")
    c.text(tuple(tip), "push of the air", pos="above")
    c.view(-0.65, 2.35, -1.3, 1.4)

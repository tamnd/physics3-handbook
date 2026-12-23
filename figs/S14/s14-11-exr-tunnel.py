"""S14, Chapter 11, fig:drg-exr-tunnel (exr:drg-tunnel, made up). A volleyball (TN_M of _s14_11c.py) fixed to the left
end of a thin level rod in a wind tunnel, seen from the side. The rod runs to the right, downstream, into a force probe
on a post that stands on the floor of the tunnel; the probe shows 1.40 N (TN_F). The air streams to the right at
15.0 m/s (TN_V): three thin arrows on the left. The walls of the tunnel are the floor and the ceiling. No forces: the
problem asks the reader to draw the drag.
"""

from _s14_11c import TN_F, TN_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TN_V, TN_F) == (15.0, 1.40)
R = 0.32                 # the radius of the ball
YF, YC = -1.0, 1.0       # the floor and the ceiling of the tunnel

ALT = ("A wind tunnel seen from the side, between a floor and a ceiling. On the left, three thin arrows point to the "
       "right, marked air 15.0 m/s. A ball marked volleyball sits in the middle of the tunnel. A thin level rod runs "
       "from the right side of the ball to a box marked force probe, which stands on a post on the floor. The box "
       "shows 1.40 N.")


@figure("s14-11-exr-tunnel", size=(4.4, 1.9), aspect="equal", alt=ALT)
def tunnel(c):
    ph.ground(c, -2.6, 2.4, YF)
    ph.ceiling(c, -2.6, 2.4, YC)
    for y in (-0.5, 0.0, 0.5):
        c.arrow((-2.4, y), (-1.4, y), color="muted", width=style.CTRL)
    c.text((-1.9, 0.5), "air 15.0 m/s", pos="above", gap=4)
    c.circle((0.0, 0.0), R, color="ink", width=style.VECTOR, fill="muted!30")
    for k in (-1, 1):
        c.path([(0.0, -R), (0.0 + 0.12 * k, 0.0), (0.0, R)], color="ink", width=0.5, smooth=True)
    c.text((0.0, R), "volleyball", pos="above", gap=4)
    xp0, xp1 = 1.2, 2.0
    c.path([(R, 0.0), (xp0, 0.0)], color="ink", width=1.6)
    c.rounded_rect(xp0, -0.25, xp1, 0.25, 0.06, color="ink", width=style.VECTOR, fill="white")
    c.text(((xp0 + xp1) / 2, 0.0), "1.40 N", pos="center")
    c.path([((xp0 + xp1) / 2, -0.25), ((xp0 + xp1) / 2, YF)], color="ink", width=2.0)
    c.text(((xp0 + xp1) / 2, 0.25), "force probe", pos="above", gap=4)
    c.view(-2.6, 2.4, YF - 0.2, YC + 0.2)

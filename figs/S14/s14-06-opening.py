"""S14, Chapter 6, fig:inr-opening. A bus brakes on a level road (the question of the chapter). The side of the bus is
cut open so that three standing passengers show: two who hold nothing lean forward, and one who holds the rail leans
less. The axis x is fixed to the road, the axis x' to the bus. The open arrow is the velocity of the bus relative to
the road. No scale: a picture, not a measurement.
"""

from _s14_06a import bus, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, L, H, R = 0.0, 4.4, 1.7, 0.2
PH = 0.9         # the height of a passenger

ALT = ("A bus seen from the side, facing right, on a road. Its side is cut open, and three passengers stand inside. "
       "Two passengers hold nothing and lean forward, toward the front of the bus. The third holds a rail under the "
       "roof and leans less. Above the bus an open arrow points forward, marked v. Under the road an axis x points "
       "to the right, and on the side of the bus an axis x' points to the right.")


@figure("s14-06-opening", size=(5.2, 2.6), alt=ALT)
def opening(c):
    ph.ground(c, -0.4, 5.1, 0.0)
    floor = bus(c, X0, 0.0, L=L, H=H, r=R, windows=False)
    rail = floor + 1.08
    c.path([(0.5, rail), (3.9, rail)], color="ink", width=style.VECTOR)
    ph.person(c, (1.0, floor), h=PH, arm=-25.0, lean=0.22)
    hand = ph.person(c, (2.15, floor), h=PH, arm=40.0, lean=0.06)
    c.path([(hand[0], hand[1]), (hand[0], rail)], color="ink", width=style.CTRL)
    ph.person(c, (3.15, floor), h=PH, arm=-25.0, lean=0.22)
    yv = R + H + 0.3
    open_arrow(c, (2.5, yv), (3.9, yv), w=0.045, head=0.17)
    c.label((3.9, yv), r"\mathbf{v}", pos="right", gap=3)
    c.path([(1.4, 0.39), (2.7, 0.39)], color="ink", width=style.AXIS, arrow="->")
    c.label((2.7, 0.39), "x'", pos="right", gap=2)
    c.path([(-0.4, -0.38), (5.1, -0.38)], color="ink", width=style.AXIS, arrow="->")
    c.label((5.1, -0.38), "x", pos="right", gap=2)

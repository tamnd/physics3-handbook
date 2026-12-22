"""S14, Chapter 6, fig:inr-exr-wardrobe. The wardrobe of exr:inr-wardrobe (WARD of _s14_06c, made up). (a) The scene
from the side: one friend pulls a strap ahead of the wardrobe, the other pushes it from behind; a thin arrow marks
forward. (b) The wardrobe as a box with the three forces along the floor, drawn to scale from near its centre (one unit
of the drawing for 160 N), each value beside the part of its arrow outside the box: the pull of the strap 140 N and the push of the hands 190 N forward, the friction of the
floor 300 N backward. The two forward arrows start a little above and below the centre, so that they do not cover
each other. Each force is named by the body that exerts it.
"""

from _s14_06c import WARD

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.0 / 160      # units of the drawing for each newton in (b)
BW, BH = 0.5, 0.9  # the box in (b)
DY = 0.22          # the offset of the two forward arrows in (b)
assert WARD == {"strap": 140.0, "hands": 190.0, "floor": -300.0}

ALT = ("Two panels. (a) A tall wardrobe on a floor, seen from the side. A person on the right pulls a strap tied to "
       "the wardrobe, and a person on the left pushes it with both hands. A thin arrow at the bottom points to the "
       "right, marked forward. (b) The wardrobe as a box with three arrows along the floor. An arrow marked strap, "
       "140 N, and a longer arrow marked hands, 190 N, point forward. The longest arrow, marked floor, 300 N, points "
       "backward.")


@figure("s14-06-exr-wardrobe", size=(4.6, 1.9), panels=2, ratios=(1.0, 1.25), alt=ALT)
def wardrobe(a, b):
    ph.ground(a, -1.25, 2.0, 0.0)
    ph.block(a, (0.0, 0.65), w=0.7, h=1.3, fill="muted")
    ph.person(a, (-0.93, 0.0), h=1.5, arm=0.0, lean=0.1)
    hand = ph.person(a, (1.6, 0.0), h=1.5, arm=172.0, lean=-0.1)
    a.path([(0.35, 0.95), tuple(hand)], color="ink", width=style.CTRL)
    a.text((0.75, 1.0), "strap", pos="above", gap=4)
    a.arrow((-0.3, -0.3), (0.4, -0.3), color="muted", width=style.CTRL)
    a.text((0.4, -0.3), "forward", pos="right", color="muted")

    ph.block(b, (0.0, 0.0), w=BW, h=BH, fill="muted")
    s = ph.force(b, (0.0, DY), (K * WARD["strap"], 0.0), kind="tension")
    h = ph.force(b, (0.0, -DY), (K * WARD["hands"], 0.0), kind="push")
    f = ph.force(b, (0.0, 0.0), (K * WARD["floor"], 0.0), kind="friction")
    b.text(s, "strap", pos="right", gap=3, color="series4")
    b.label((BW / 2 + (s[0] - BW / 2) / 2, DY), r"140\,\mathrm{N}", pos="above", gap=2, color="series4")
    b.text(h, "hands", pos="right", gap=3)
    b.label((BW / 2 + (h[0] - BW / 2) / 2, -DY), r"190\,\mathrm{N}", pos="below", gap=2)
    b.text(f, "floor", pos="left", gap=3, color="series2")
    b.label((-BW / 2 + (f[0] + BW / 2) / 2, 0.0), r"300\,\mathrm{N}", pos="above", gap=2, color="series2")

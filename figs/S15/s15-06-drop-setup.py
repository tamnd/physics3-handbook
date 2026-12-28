"""S15, Chapter 6, fig:imp-drop-setup (lab:imp-drop), not to scale. A closed box is held level with its bottom a
height h above a thick cushion on the floor. The phone lies flat inside with its screen up, so the z axis of
phyphox points up (the positive direction). (a) No padding: the phone is taped to the floor of the box. (b)
Padding: the phone lies between two layers of foam.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

BOX = (-0.35, 0.95, 0.35, 1.38)     # x0, y0, x1, y1 of the box
CUSH = 0.22                         # the top of the cushion

ALT = ("Two drawings of a closed box held above a thick cushion on hatched ground. A double arrow from the bottom "
       "of the box down to the top of the cushion is marked h. (a) A thin phone lies flat on the floor of the "
       "box, marked phone, and the box is marked box. A thin arrow at the left of the box points up, marked z. "
       "(b) The phone lies between two grey layers of foam inside the box, marked foam and phone.")


def scene(c):
    c.view(-1.0, 1.15, -0.15, 1.5)
    ph.ground(c, -0.8, 0.8, 0.0)
    r = 0.06
    cush = [(-0.62, 0.0), (0.62, 0.0), (0.62, CUSH - r), (0.62 - r, CUSH), (-0.62 + r, CUSH), (-0.62, CUSH - r)]
    c.path(cush, color="ink", width=style.CTRL, closed=True, fill="muted!35")
    c.text((0.0, CUSH / 2), "cushion", pos="center")
    x0, y0, x1, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=1.0, closed=True, fill="white")
    c.path([(x0 - 0.25, y0), (x0 - 0.03, y0)], color="muted", width=style.CONSTR)
    c.path([(-0.5, y0), (-0.5, CUSH)], color="muted", width=style.CONSTR, arrow="<->")
    c.label((-0.52, (y0 + CUSH) / 2), "h", pos="left")


def phone(c, y):
    c.path([(-0.2, y), (0.2, y), (0.2, y + 0.04), (-0.2, y + 0.04)], color="ink", width=style.CTRL, closed=True,
           fill="ink")


@figure("s15-06-drop-setup", size=(4.6, 2.0), panels=2, alt=ALT)
def drop_setup(a, b):
    x0, y0, x1, y1 = BOX
    a.caption = "no padding"
    scene(a)
    phone(a, y0 + 0.015)
    a.text((x1 + 0.05, y0 + 0.035), "phone", pos="right")
    a.text((x1 + 0.05, y1 - 0.05), "box", pos="right")
    a.path([(-0.62, y0 + 0.05), (-0.62, y1)], color="ink", width=style.AXIS, arrow="->")
    a.label((-0.62, y1), "z", pos="left")

    b.caption = "padding"
    scene(b)
    for ya, yb in ((y0 + 0.015, y0 + 0.17), (y0 + 0.21, y1 - 0.06)):
        b.path([(x0 + 0.03, ya), (x1 - 0.03, ya), (x1 - 0.03, yb), (x0 + 0.03, yb)], color="muted",
               width=style.CONSTR, closed=True, fill="muted!40")
    phone(b, y0 + 0.17)
    b.text((x1 + 0.05, y0 + 0.19), "phone", pos="right")
    b.text((x1 + 0.05, y1 - 0.05), "foam", pos="right")

"""S14, Chapter 9, fig:wgt-lab-setup (lab:wgt-phone-lift; not to scale). (a) The ride: a lift in its shaft starts at
the ground floor and rides up five floors; a dashed outline marks where it stops. The phone lies flat on the floor of
the lift, beside the person. (b) The phone close up, lying flat with its screen up; the axis z of the phone points up,
along the motion of the lift.
"""

from _s14_09b import lift, phone

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A tall shaft through a building with six floors, the floors drawn as short lines on both sides. "
       "A lift with a person and a phone on its floor is at the bottom. At the top a dashed outline of the lift marks "
       "where it stops, and an arrow beside the shaft from the bottom floor to the top floor is marked 5 floors. "
       "(b) A phone lying flat on the floor of the lift, its screen up, with an arrow straight up from it marked z.")

STEP = 0.52              # from one floor to the next, in the units of the drawing


@figure("s14-09-lab-setup", size=(4.6, 3.0), panels=2, share=True, alt=ALT)
def lab_setup(a, b):
    for p in (a, b):
        p.view(-0.25, 2.35, -0.1, 3.35)
    a.caption = "the ride"
    x0, x1, y0 = 0.25, 1.35, 0.1
    top = y0 + 5 * STEP
    for k in range(6):
        y = y0 + k * STEP
        a.path([(-0.15, y), (x0, y)], color="ink", width=style.VECTOR)
        a.path([(x1, y), (1.75, y)], color="ink", width=style.VECTOR)
    a.path([(x0, 0.0), (x0, 3.25)], color="ink", width=style.CTRL)
    a.path([(x1, 0.0), (x1, 3.25)], color="ink", width=style.CTRL)
    floor = lift(a, x0 + 0.15, y0, w=0.8, h=0.44, cable=3.2 - y0 - 0.44)
    phone(a, (floor[0] + 0.22, floor[1]), w=0.16, h=0.02)
    ph.person(a, (floor[0] - 0.12, floor[1]), h=0.33, arm=-75)
    a.path([(x0 + 0.15, top), (x1 - 0.15, top), (x1 - 0.15, top + 0.44), (x0 + 0.15, top + 0.44)], color="ink",
           width=style.CTRL, dash="dashed", closed=True)
    a.path([(2.0, y0), (2.0, top)], color="ink", width=style.CTRL, arrow="<->")
    a.text((2.0, (y0 + top) / 2), "5 floors", pos="right", gap=2)

    b.caption = "the phone"
    b.path([(-0.15, 1.0), (2.25, 1.0)], color="ink", width=style.VECTOR)
    b.path([(-0.15, 0.94), (2.25, 0.94)], color="ink", width=style.CTRL)
    top = phone(b, (1.0, 1.0), w=1.3, h=0.1)
    b.path([tuple(top), (top[0], top[1] + 1.4)], color="ink", width=style.VECTOR, arrow="->")
    b.text((top[0], top[1] + 1.4), "z", pos="above", gap=2)
    b.text((1.0, 0.94), "the floor of the lift", pos="below", gap=3)

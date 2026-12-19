"""M1, Chapter 13, fig:bus-two-frames. The forces on the bob of a strap in a braking bus, in the frame of the ground
and in the frame of the bus. The arrows are to scale: 1 unit of the drawing for 5 m/s^2 of force per unit mass."""

import math

from phb.figlib import WIDE, figure, style, tint

from _m1_13 import BUS_A, BUS_THETA, G

ALT = ("Two free-body diagrams of the bob. Left, in the frame of the ground: the tension of the strap points up and "
       "back along the strap, the weight points down, and their sum points back, the direction of the acceleration "
       "of the bus. Right, in the frame of the bus: the same tension and weight, and an inertial force that points "
       "forward. The three forces close into a triangle, so their sum is zero and the bob stays at rest in the bus.")

K = 0.2   # units of the drawing per m/s^2


@figure("m1-13-bus-two-frames", size=(WIDE, 2.7), panels=2, share=True, alt=ALT)
def frames(a, b):
    th = math.radians(BUS_THETA)
    tens = math.hypot(G, BUS_A)
    tv = (-K * tens * math.sin(th), K * tens * math.cos(th))
    for c in (a, b):
        top = (-0.9 * math.sin(th) * 2.2, 0.9 * math.cos(th) * 2.2)
        c.segment((0, 0), top, color="muted", width=style.CTRL)
        c.segment((top[0] - 0.3, top[1]), (top[0] + 0.3, top[1]), color="muted", width=1.6)
        c.circle((0, 0), 0.12, color="accent", width=style.VECTOR, fill=tint("accent", 0.5))
        c.arrow((0, 0), tv, color="ink", label="\\mathbf{F}_T", pos="left", at=0.6)
        c.arrow((0, 0), (0, -K * G), color="ink", label="m\\mathbf{g}", pos="right")
    a.arrow((0, 0), (-K * BUS_A, 0), color="accent", width=1.2, label="m\\mathbf{a} = m\\mathbf{A}", pos="below left")
    a.text((0.0, -2.55), "the sum points back", pos="center", color="mutedtext")
    a.caption = "frame of the ground"
    b.arrow((0, 0), (K * BUS_A, 0), color="accent", width=1.2, dash="dashed",
            label="-m\\mathbf{A}", pos="below right")
    b.helper((0, -K * G), (K * BUS_A, -K * G))
    b.helper((K * BUS_A, -K * G), (0, 0))
    b.text((0.0, -2.55), "the sum is zero", pos="center", color="mutedtext")
    b.caption = "frame of the bus"
    for c in (a, b):
        c.arrow((-1.3, 2.35), (-0.6, 2.35), color="ink", width=style.CTRL)
        c.text((-0.55, 2.35), "forward", pos="right")

"""F2, Chapter 5, fig:bdg-pencil. The pencil method for the centre of mass of the phone pendulum, seen from the side,
to scale (1 cm = 16 mm). A zip bag 184 mm long holds a phone 160 mm by 8 mm whose top end lies 20 mm below the
top of the bag; the centre of mass, a cross, lies 76 mm below the top of the phone, so d = 96 mm from the top of
the bag. A round pencil of radius 3.5 mm lies across under the bag. (a) The line of contact passes under the
centre of mass: the bag balances, level; a dashed vertical marks the line of balance and a dimension line marks d.
(b) The bag moved 5 mm to the left: the centre of mass lies left of the pencil and the weight m g, drawn from it,
turns the bag to the left, drawn tilted by 5 degrees with a curved arrow. The geometry is chosen for the drawing.
"""

import math

from phb.figlib import figure, style

S = 1 / 16          # drawing units (cm) per mm
R = 3.5             # pencil radius, mm
BAG = (-96.0, 88.0, 0.0, 10.0)      # bag x0, x1, y0, y1 in mm, top of the bag at the left end
PHONE = (-76.0, 84.0, 1.0, 9.0)     # the phone inside, 160 mm by 8 mm
COM = (0.0, 5.0)                    # centre of mass over the line of contact in (a)
SHIFT, TILT = 5.0, 5.0              # mm moved to the left in (b); tilt drawn in degrees
D = COM[0] - BAG[0]
assert (PHONE[1] - PHONE[0], PHONE[0] - BAG[0], COM[0] - PHONE[0], D, SHIFT) == (160, 20, 76, 96, 5)

ALT = ("Two side views of a phone in a zip bag lying across a round pencil. (a) The bag is level, a cross marks a "
       "point inside the phone directly above the pencil, a dashed vertical line passes through the pencil and the "
       "cross, and a dimension line labelled d runs from the left end of the bag to the dashed line. (b) The bag "
       "sits a little further left and is tilted with its left end down; the cross is just left of the dashed "
       "vertical through the pencil, a downward arrow labelled m g starts at the cross, and a curved arrow at the "
       "left end points down.")


def place(x, y, shift=0.0, tilt=0.0):
    """A point of the bag (mm, bag frame) moved left by shift and turned by tilt degrees about the pencil centre."""
    x, y = x - shift, y + R
    a = math.radians(tilt)
    return (S * (x * math.cos(a) - y * math.sin(a)), S * (x * math.sin(a) + y * math.cos(a) - R))


def rect(c, box, shift, tilt, **kw):
    x0, x1, y0, y1 = box
    c.polygon([place(x, y, shift, tilt) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], **kw)


def scene(c, shift, tilt):
    c.circle((0, -S * R), S * R, color="ink", width=style.CTRL, fill="light")
    rect(c, BAG, shift, tilt, color="muted", width=style.CTRL, fill="white")
    rect(c, PHONE, shift, tilt, color="ink", width=style.CTRL, fill="light")
    cx, cy = place(*COM, shift, tilt)
    k = 0.16
    c.segment((cx - k, cy - k), (cx + k, cy + k), color="accent", width=style.CURVE)
    c.segment((cx - k, cy + k), (cx + k, cy - k), color="accent", width=style.CURVE)
    c.segment((0, -2 * S * R - 0.12), (0, S * 34), color="muted", width=style.CTRL, dash="dashed")
    return cx, cy


@figure("f2-05-pencil", size=(4.75, 3.6), panels=2, cols=1, share=True, alt=ALT)
def pencil(a, b):
    scene(a, 0.0, 0.0)
    a.text((0, -2 * S * R), "pencil", pos="below", gap=3)
    y = S * (BAG[3] + 14)
    a.segment(place(BAG[0], BAG[3]), (S * BAG[0], y + 0.08), color="muted", width=style.CONSTR)
    a.path([(S * BAG[0], y), (0, y)], color="muted", width=style.CONSTR, arrow="<->")
    a.label((S * BAG[0] / 2, y), "d", pos="above", gap=2)
    a.caption = "balanced"

    cx, cy = scene(b, SHIFT, TILT)
    assert cx < 0
    b.arrow((cx, cy), (cx, cy - S * 30), label=r"m\vec{g}", pos="left", width=style.VECTOR)
    b.arc((0, -S * R), S * 104, 158, 176, color="ink", width=style.VECTOR, arrow="->")
    b.caption = "moved 5 mm to the left"

"""Q1, Chapter 1, fig:cri-lab-box. The phone spectrometer of lab:cri-phone-spectrometer seen from above with the
lid open, a sketch, not to scale: light from the lamp enters through the slit, meets the piece of DVD at right
angles, and leaves in the first order at theta = asin(lambda/d) with d = 740 nm (eq:cri-grating). The phone rests on a
wedge with the axis of its camera at 50 degrees to the line of the box.

The program checks the angles of the caption: 33 degrees for 404.7 nm and 71 degrees for 700 nm.
"""

import math

import numpy as np

from _q1_01 import D_DVD, LAB_TC, wl_rgb

from phb.figlib import WIDE, figure, style

LAMS = (404.66, 450.0, 500.0, 546.07, 600.0, 650.0, 700.0)
ANG = [math.degrees(math.asin(w / D_DVD)) for w in LAMS]
assert round(ANG[0]) == 33 and round(ANG[-1]) == 71

ALT = ("A view from above into an open rectangular box. Light enters through a narrow slit in the left end and goes "
       "to the right along the box. At the right end it passes through a small piece of DVD and spreads into a "
       "fan of rays from violet to red, at angles from about 33 to 71 degrees to the line of the box. A phone "
       "beyond the grating rests on a wedge, with its camera turned by 50 degrees towards the fan.")

GX, BOX_H = 5.0, 0.9


@figure("q1-01-lab-box", size=(WIDE, 2.4), alt=ALT)
def box(c):
    g = np.array([GX, 0.0])
    u = np.array([math.cos(math.radians(LAB_TC)), math.sin(math.radians(LAB_TC))])
    v = np.array([-u[1], u[0]])
    c.polygon([(0, -BOX_H), (GX, -BOX_H), (GX, BOX_H), (0, BOX_H)], color="ink", width=style.VECTOR)
    c.text((2.5, -BOX_H), "box", pos="below")
    # the slit in the left end, two pieces of card
    c.segment((0, -BOX_H), (0, -0.06), color="ink", width=2.4)
    c.segment((0, 0.06), (0, BOX_H), color="ink", width=2.4)
    c.text((0.1, 0.2), "slit", pos="above right")
    c.circle((-1.2, 0), 0.3, color="ink", fill="light", width=style.CTRL)
    c.text((-1.2, -0.3), "lamp", pos="below")
    for y in (-0.18, 0.0, 0.18):
        c.segment((-0.88, y * 1.4), (0, 0), color="muted", width=style.CTRL)
    c.arrow((0, 0), (GX - 0.05, 0), color="muted", width=style.CTRL)
    # the grating
    c.segment((GX, -0.32), (GX, 0.32), color="accent", width=2.4)
    c.text((GX, -0.32), "DVD piece", pos="below left")
    # the first order, a fan of colours
    for w, a in zip(LAMS, ANG):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.segment(g, g + 0.95 * d, color=wl_rgb(w), width=1.4)
    # the phone and its wedge
    cc, half, t = g + 1.12 * u, 1.05, 0.11
    phone = [cc - half * v - t * u, cc + half * v - t * u, cc + half * v + t * u, cc - half * v + t * u]
    c.polygon(phone, color="ink", fill="light", width=style.VECTOR)
    low = phone[3]
    c.polygon([(GX, -BOX_H), (low[0], -BOX_H), low], color="muted", fill="light", width=style.CTRL)
    c.text(((GX + low[0]) / 2, -BOX_H), "wedge", pos="below")
    c.text(cc + half * v, "phone camera", pos="above")
    c.segment(g, g + 1.4 * u, color="muted", width=style.CTRL, dash="dashed")
    c.segment(g, g + (1.4, 0), color="muted", width=style.CTRL, dash="dashed")
    c.angle(g, g + (1, 0), g + u, r=26)
    c.label(g + 0.75 * np.array([math.cos(math.radians(16)), math.sin(math.radians(16))]), r"50^\circ",
            pos="center")

"""A1, Chapter 1, fig:sky-lab-tube. The tube on the phone, the sighting of Polaris and the check on a table.

(a) A phone of 15 cm by 7 cm seen from the front, with a paper tube 15 cm long and 1 cm wide taped along its long top
edge, drawn to scale. (b) A side view: you sight Polaris through the tube with the phone on its edge, and your helper
reads the angle h of the tube above the horizontal from the screen. The angle drawn is the altitude of Polaris at
Hanoi in the lab, 21.03 + 0.62 = 21.65 degrees; the people are not to scale with the sky. (c) The check on a flat table:
the phone stands on its long edge, as in (b), so that the inclinometer reads the same axis; it is read once (0.4
degrees), turned end for end on the same spot and read again (0.2 degrees), the readings of the sample record of the
lab. The small tilt of the table is exaggerated.
"""

import math

import numpy as np

import _a1_01 as k

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

H = 21.03 + 0.62                     # the altitude of Polaris at Hanoi, degrees
assert abs(H - 21.65) < 1e-9
READ1, READ2 = 0.4, 0.2              # the two readings of the check on the table
assert abs((READ1 + READ2) / 2 - 0.3) < 1e-9 and abs((READ1 - READ2) / 2 - 0.1) < 1e-9

ALT = ("Three panels. (a) A phone seen from the front, with a paper tube taped along its long top edge by two strips "
       "of tape. (b) A side view of a person who sights Polaris through the tube, with the phone on its edge; the "
       "tube points at the angle h above the horizontal, and a helper reads the angle from the screen. (c) The phone "
       "stands on its long edge on a table and reads 0.4 degrees; turned end for end on the same spot it reads 0.2 "
       "degrees.")


def phone_front(c):
    """The phone from the front with the tube along its top edge, to scale in cm."""
    W, T, D = 15.0, 7.0, 1.0
    c.path([(0, 0), (W, 0), (W, T), (0, T)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(0, T), (W, T), (W, T + D), (0, T + D)], closed=True, color="ink", width=0.8, fill="white")
    for x in (3.0, W - 3.0):
        c.path([(x - 0.8, T - 1.2), (x + 0.8, T - 1.2), (x + 0.8, T + D + 0.4), (x - 0.8, T + D + 0.4)], closed=True,
               color="muted", width=0.4, fill=tint("muted", 0.7))
    c.text((W, T + D / 2), "tube", pos="right", gap=2)
    c.text((W - 3.0, T + D + 0.4), "tape", pos="above", gap=1.5)
    c.text((W / 2, T / 2 - 0.5), "phone", pos="center")
    ph.dimension(c, (0, -0.2), (W, -0.2), r"15\ \mathrm{cm}", offset=-1.3)
    c.view(-0.5, W + 3.5, -4.6, T + 4.0)
    c.caption = "the tube on the phone"


def sighting(c):
    """You, the tube at the angle h, Polaris and the helper; side view, north on the right."""
    ph.ground(c, -1.9, 2.9, 0.0)
    eye_x, hgt = 0.0, 1.7
    ph.person(c, (eye_x - 0.05, 0.0), h=hgt, arm=H - 8)
    eye = np.array([eye_x + 0.12, 0.91 * hgt])
    u = np.array([math.cos(math.radians(H)), math.sin(math.radians(H))])
    n = np.array([-u[1], u[0]])
    a, b = eye + 0.22 * u, eye + 0.9 * u
    c.path([a + 0.035 * n, b + 0.035 * n, b - 0.035 * n, a - 0.035 * n], closed=True, color="ink", width=0.8,
           fill="white")
    c.path([a - 0.035 * n, b - 0.035 * n, b - 0.11 * n, a - 0.11 * n], closed=True, color="ink", width=0.8,
           fill=tint("muted", 0.7))
    star = eye + 2.2 * u
    c.segment(b, star - 0.12 * u, color="accent", width=0.5, dash="dashed")
    c.point(star, color="ink", r=2.0)
    c.text(star, "Polaris", pos="above", gap=3)
    c.segment(eye, eye + (1.9, 0), color="muted", width=0.4, dash="dashed")
    c.angle(eye, eye + (1, 0), eye + u, "h", r=24, color="accent")
    c.text((eye_x + 0.2, 0.35), "you", pos="right", gap=1)
    hp = (-1.15, 0.0)
    ph.person(c, hp, h=0.95 * hgt, arm=17, lean=0.1)
    c.text((hp[0] - 0.2, 0.35), "helper", pos="left", gap=1)
    c.text((2.9, 0.0), "N", pos="right", gap=2, color="mutedtext")
    k.not_to_scale(c, (-1.9, -0.45), pos="right")
    c.view(-2.0, 3.1, -0.7, 2.8)
    c.caption = "sighting Polaris"


def table(c):
    """The check: the phone stands on its long edge on the table, seen from the front, as it is held at the sky; it is
    read, turned end for end on the same spot and read again."""
    tilt = 2.0                                        # the drawn tilt of the table, exaggerated
    u = np.array([math.cos(math.radians(tilt)), math.sin(math.radians(tilt))])
    n = np.array([-u[1], u[0]])
    L, T, D = 1.1, 0.5, 0.07                          # the phone and the tube, in the proportions of (a)
    for y0, end, reading in ((2.2, 0.12, READ1), (0.0, L - 0.12, READ2)):
        o = np.array([0.0, y0])
        c.path([o - 0.1 * u, o + 1.6 * u], color="ink", width=1.2)
        for t in (0.05, 1.45):
            c.segment(o + t * u, o + t * u - (0, 0.45), color="ink", width=0.8)
        p0 = o + 0.2 * u
        c.path([p0, p0 + L * u, p0 + L * u + T * n, p0 + T * n], closed=True, color="ink", width=0.8, fill="white")
        c.path([p0 + T * n, p0 + L * u + T * n, p0 + L * u + (T + D) * n, p0 + (T + D) * n], closed=True,
               color="ink", width=0.6, fill="white")
        c.point(p0 + end * u + (T - 0.1) * n, r=1.1)     # the camera marks one end
        c.text(p0 + L * u + 0.3 * n, f"{reading:.1f}°", pos="right", gap=2)
    c.path([(-0.25, 2.5), (-0.55, 1.4), (-0.3, 0.35)], color="muted", width=0.5, arrow="->", smooth=True)
    c.text((0.75, 1.38), "turned", pos="center")
    c.text((0.75, 0.94), "end for end", pos="center")
    c.view(-0.7, 2.0, -0.55, 2.9)
    c.caption = "the check on a table"


@figure("a1-01-lab-tube", size=(WIDE, 2.2), panels=3, share=False, ratios=(0.95, 1.6, 0.95), alt=ALT)
def lab_tube(a, b, c):
    phone_front(a)
    sighting(b)
    table(c)

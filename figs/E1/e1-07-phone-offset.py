"""E1, Chapter 7, fig:mag-phone-offset. Why the points of the lab lie on a circle with its centre at the offset.

The numbers are those of fig:mag-lab-circle: the horizontal part of the field of the Earth at Hanoi, H = 38.79
microtesla toward the north (data/E1/igrf-site), and the offset of the phone B0 = (26.4, -8.1) microtesla in its own
frame. (a) Seen from above, the phone lies flat, screen up, and turns counterclockwise about a vertical axis in
four steps of 90 degrees, headings phi = 0, 90, 180, 270 degrees (the top of the phone at phi from the north toward
the west). The field of the Earth points north each time. (b) In the frame of the phone, x along the screen to the
right and y toward the top: the x axis of the phone points at (cos phi, sin phi) and its y axis at (-sin phi,
cos phi) in (east, north), so the field of the Earth has the components H (sin phi, cos phi), and it turns clockwise
as the phone turns counterclockwise. The offset stays B0. The sensor reads B = B0 + H (sin phi, cos phi): the tips of
the four readings lie on the circle of radius H about B0. Reading 1 is drawn as the sum B0 + H.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H = 38.79
B0 = np.array([26.4, -8.1])
PHI = [0, 90, 180, 270]


def axes_of(phi):
    """The x and y axes of the phone in (east, north) for the heading phi in degrees."""
    p = math.radians(phi)
    return np.array([math.cos(p), math.sin(p)]), np.array([-math.sin(p), math.cos(p)])


NORTH = np.array([0.0, 1.0])
READ = []
for phi in PHI:
    ex, ey = axes_of(phi)
    h = H * np.array([NORTH @ ex, NORTH @ ey])               # the field of the Earth in the frame of the phone
    p = math.radians(phi)
    assert np.allclose(h, H * np.array([math.sin(p), math.cos(p)]))
    READ.append(B0 + h)
READ = np.array(READ)
assert all(abs(np.linalg.norm(r - B0) - H) < 1e-9 for r in READ)
# the four readings are the extremes of the circle; ex:mag-lab-analysis reads -13.1 to 66.0 and -47.8 to 31.5 from
# the scattered data, within 1 microtesla of these
assert abs(READ[:, 0].min() + 13.1) < 1 and abs(READ[:, 0].max() - 66.0) < 1
assert abs(READ[:, 1].min() + 47.8) < 1 and abs(READ[:, 1].max() - 31.5) < 1

ALT = ("Two panels. The first, seen from above, shows the same phone four times, numbered 1 to 4, turned a quarter "
       "turn counterclockwise each time, with its x and y axes drawn on it. Beside each phone an arrow H points up, "
       "toward the north, the same for all four. The second is a plot of By against Bx in microtesla, in the frame "
       "of the phone. An arrow B0 goes from the origin to the centre of a dashed circle, at about 26 and minus 8. "
       "From the centre, four arrows H of the same length point up, right, down and left to the points 1 to 4 on "
       "the circle: as the phone turns counterclockwise, the field of the Earth turns clockwise in its frame. An "
       "arrow B from the origin to point 1 is the reading of the sensor, the sum of B0 and H.")

PW, PL = 0.5, 0.82          # the phone, in the units of panel (a)
CENTRES = [(0.0, 1.4), (1.55, 1.4), (0.0, 0.0), (1.55, 0.0)]


@figure("e1-07-phone-offset", size=(FULL * 0.9, 2.5), panels=2, share=False, ratios=(0.85, 1.0), alt=ALT)
def phone_offset(a, b):
    # (a) four headings, seen from above; north is up the page
    for k, (phi, c0) in enumerate(zip(PHI, CENTRES, strict=True)):
        c0 = np.array(c0)
        ex, ey = axes_of(phi)
        corners = [c0 + sx * PW / 2 * ex + sy * PL / 2 * ey for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        a.polygon(corners, color="ink", width=1.2)
        top = c0 + 0.43 * PL * ey                          # the slot of the speaker marks the top of the phone
        a.segment(top - 0.08 * ex, top + 0.08 * ex, color="ink", width=1.2)
        a.arrow(c0, c0 + 0.19 * ex, color="ink", width=style.CTRL)
        a.arrow(c0, c0 + 0.25 * ey, color="ink", width=style.CTRL)
        if k == 0:
            a.label(c0 + 0.19 * ex, "x", pos="below", size="small")
            a.label(c0 + 0.25 * ey, "y", pos="left", size="small")
        a.arrow(c0 + (0.66, -0.3), c0 + (0.66, 0.3), color="accent", width=style.VECTOR)
        a.label(c0 + (0.66, 0.0), "H", pos="right", color="accent")
        a.label(c0 + (0.0, -0.58), str(k + 1), pos="center")
    a.caption = "seen from above"

    # (b) the readings in the frame of the phone
    f = ph.Frame(b, (-20, 70), (-55, 35), box=(0, 0, 2.4, 2.4))
    f.axes(r"B_x\;(\mu\mathrm{T})", r"B_y\;(\mu\mathrm{T})", xticks=[-20, 0, 20, 40, 60], yticks=[-40, -20, 0, 20],
           grid=True)
    t = np.linspace(0, 2 * math.pi, 181)
    b.path(f.pts(B0[0] + H * np.cos(t), B0[1] + H * np.sin(t)), color="muted", width=style.CONSTR, dash="dashed")
    o, c0 = f(0, 0), f(*B0)
    b.arrow(o, c0, color="ink", width=style.VECTOR)
    b.label(o + 0.6 * (c0 - o), r"\mathbf{B}_0", pos="above")
    for k, r in enumerate(READ):
        b.arrow(c0, f(*r), color="accent", width=style.VECTOR)
        d = (r - B0) / H
        b.label(f(*(r + 5 * d)), str(k + 1), pos="center")
    b.label(f(*(B0 + 0.5 * (READ[1] - B0))), "H", pos="below", color="accent")
    b.arrow(o, f(*READ[0]), color="ink", width=1.1)
    b.label((o + f(*READ[0])) / 2, r"\mathbf{B}", pos="left")
    b.caption = "in the frame of the phone"

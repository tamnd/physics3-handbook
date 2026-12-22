"""Q1, Chapter 5, fig:xry-spectrometer. The X-ray spectrometer of the Braggs (1913), a view from above, a scheme not to
scale: the tube, a slit in lead, the crystal on its table turned through theta, and the ionization chamber on an arm
turned through 2 theta, with a scale of degrees, drawn at theta = 12 degrees."""

import math

from phb.figlib import FULL, figure, style

ALT = ("A view from above. On the left a box labelled X-ray tube sends a narrow beam to the right through a slit in "
       "a block labelled lead. At the centre a small rectangle labelled crystal stands on a circle labelled table, "
       "turned at the angle theta to the beam. The reflected beam goes to the upper right, through a second slit, "
       "into a long tube labelled ionization chamber on an arm that turns about the centre. The angle between the "
       "straight-on direction of the beam, drawn dotted, and the arm is labelled 2 theta. A scale of degrees runs "
       "along part of a large circle around the centre.")

TH = 12.0                   # degrees, the glancing angle of the drawing
R0, R1 = 1.9, 3.5           # the chamber along the arm, from R0 to R1
RS = 3.9                    # the radius of the scale


def polar(r: float, deg: float) -> tuple[float, float]:
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def box(r0: float, r1: float, w: float, deg: float):
    """The corners of a rectangle along the direction deg from the radius r0 to r1, of half width w."""
    u, n = polar(1, deg), polar(1, deg + 90)
    return [(r * u[0] + s * w * n[0], r * u[1] + s * w * n[1]) for r, s in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]


@figure("q1-05-spectrometer", size=(FULL, 2.6), alt=ALT)
def spectrometer(c):
    c.rounded_rect(-5.0, -0.35, -3.9, 0.35, 0.08, color="ink", width=style.VECTOR)
    c.text((-4.45, -0.35), "X-ray tube", pos="below", gap=4)
    for y0, y1 in ((0.05, 0.45), (-0.45, -0.05)):
        c.region([(-2.9, y0), (-2.6, y0), (-2.6, y1), (-2.9, y1)], color="ink", k=0.55)
    c.text((-2.75, 0.45), "lead", pos="above", gap=3)
    c.segment((-3.9, 0.0), (0.0, 0.0), color="accent", width=style.VECTOR)
    c.segment((0.0, 0.0), (RS + 0.2, 0.0), color="ink", width=style.CTRL, dash="dotted")
    c.circle((0.0, 0.0), 0.9, color="ink", width=style.CTRL)
    c.text((0.0, -0.9), "table", pos="below", gap=3)
    c.polygon(box(-0.45, 0.45, 0.06, TH), color="ink", width=style.VECTOR, fill="white")
    c.text((0.0, -0.12), "crystal", pos="below", gap=3)
    c.segment(polar(0.45, 180 + TH), polar(1.8, 180 + TH), color="ink", width=style.CTRL, dash="dotted")
    c.angle((0.0, 0.0), (-1.0, 0.0), polar(1, 180 + TH), r=60, label=r"\theta")
    c.region(box(0.9, R1 + 0.15, 0.1, 2 * TH), color="ink", k=0.8)
    c.segment((0.0, 0.0), polar(R0, 2 * TH), color="accent", width=style.VECTOR)
    for s in (-1, 1):
        a, b = polar(R0 - 0.25, 2 * TH + s * 2.5), polar(R0 - 0.25, 2 * TH + s * 7)
        c.segment(a, b, color="ink", width=1.6)
    c.polygon(box(R0, R1, 0.22, 2 * TH), color="ink", width=style.VECTOR)
    c.text(polar(R1, 2 * TH), "ionization chamber", pos="above left", gap=10)
    c.angle((0.0, 0.0), (1.0, 0.0), polar(1, 2 * TH), r=80, label=r"2\theta")
    c.arc((0.0, 0.0), RS, -8, 60, color="ink", width=style.CTRL)
    for deg in range(-5, 61, 5):
        a, b = polar(RS, deg), polar(RS + (0.15 if deg % 10 == 0 else 0.08), deg)
        c.segment(a, b, color="ink", width=style.CTRL)

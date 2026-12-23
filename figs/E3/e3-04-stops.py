"""E3, Chapter 4, fig:opi-stops. Not to scale, in drawing units.
(a) A camera lens of three elements focused on a far scene. For the rays it is two thin lenses (paraxial): the front
element, f1 = 4 at x = -0.9, and a cemented doublet, f3 = 4 at x = 0.8, with the iris, the aperture stop, at x = 0
between them. The system has f = 2.54 (asserted), and the sensor stands in its back focal plane, 1.46 behind the
doublet; f is marked from the rear principal plane H' to the sensor. The entrance pupil is the image of the iris in
the front element (thin_image): 0.26 behind the iris and 1.29 times as wide. The opening of the iris is chosen so
that D = f/2 (f/2, as in (b)). Two parallel beams, along the axis and at 14 degrees, are each aimed at the top, the
centre and the bottom of the entrance pupil; they pass the edges and the centre of the iris and meet at one point of
the sensor, f tan(theta) from the axis (asserted).
(b) The iris seen from the front at f/2 and at f/4: a seven-sided opening between the blades, the f/4 opening half as
wide as the f/2 one, and the blades out to the barrel.
"""

import math

import numpy as np

from _e3_04 import W, axis, glass, lens, leader, ray, thin_image
from phb.figlib import figure, style

F1, F3 = 4.0, 4.0
X1, X3 = -0.9, 0.8                       # the front element and the doublet; the iris at x = 0
P = 1 / F1 + 1 / F3 - (X3 - X1) / (F1 * F3)
F = 1 / P
XS = X3 + F * (1 - (X3 - X1) / F1)       # the sensor, the back focal plane
XH = XS - F                              # the rear principal plane
S_EP = thin_image(-X1, F1)               # the image of the iris in the front element (negative: virtual)
X_EP = X1 - S_EP
M_EP = -S_EP / (-X1)
A = F / 2 / 2 / M_EP                     # the radius of the opening of the iris, for D = f/2
D = 2 * A * M_EP
TH = math.radians(14.0)
X0 = -3.7
BARREL = 1.3
assert round(F, 2) == 2.54 and round(XS - X3, 2) == 1.46 and round(X_EP, 2) == 0.26 and round(M_EP, 2) == 1.29
assert abs(F / D - 2.0) < 1e-12

ALT = ("Two drawings of a camera lens, not to scale. (a) The lens from the side: a front element, an iris and a "
       "pair of elements cemented together, in a barrel, with the sensor behind. The iris is the aperture stop; its "
       "image seen from the front, the entrance pupil, is a little wider and of diameter D. A parallel beam along "
       "the axis and a parallel beam at an angle each fill the entrance pupil, pass the opening of the iris and "
       "meet at one point of the sensor, which stands at the focal length f behind the lens. (b) The iris seen from "
       "the front at f/2 and at f/4: the blades leave a seven-sided opening, half as wide at f/4.")


def trace(y, u):
    """A ray at the height y on the front element with the slope u: its points on the elements, the iris and the
    sensor."""
    pts = [(X1, y)]
    u -= y / F1
    y += u * (0.0 - X1)
    pts.append((0.0, y))
    y += u * X3
    pts.append((X3, y))
    u -= y / F3
    y += u * (XS - X3)
    pts.append((XS, y))
    return pts


def doublet(c, x, half):
    """A cemented doublet: a convex element and a concave one behind it."""
    b = 0.12 * half
    ys = np.linspace(-half, half, 41)
    mid = [(x + 0.02 + b * (1 - (y / half) ** 2), y) for y in ys]
    front = [(x - 0.2 - b * (1 - (y / half) ** 2), y) for y in ys[::-1]]
    back = [(x + 0.3 - 0.06 * (1 - (y / half) ** 2), y) for y in ys[::-1]]
    for pts in (mid + front, mid + back):
        glass(c, pts, k=0.72 if pts[-1] in back else 0.8)
        c.polygon(pts, color="ink", width=style.VECTOR)


def iris_face(c, cx, r_open, r_out=1.0, n=7):
    """The iris from the front: the blades (dark) between a regular opening of n sides and the barrel."""
    t0 = math.pi / 2
    verts = [np.array([cx + r_open * math.cos(t0 + 2 * math.pi * k / n), r_open * math.sin(t0 + 2 * math.pi * k / n)])
             for k in range(n)]
    # the blades: the barrel counterclockwise, then the opening clockwise (a ring under the nonzero rule)
    ring = [(cx + r_out * math.cos(t), r_out * math.sin(t)) for t in np.linspace(t0, t0 + 2 * math.pi, 145)]
    hole = [tuple(verts[0])] + [tuple(v) for v in verts[:0:-1]] + [tuple(verts[0])]
    c.region(ring + hole, color="ink", k=0.45)
    c.region([tuple(v) for v in verts], color="accent", k=0.9)
    # the edge of each blade: a side of the opening, carried on to the barrel
    for k in range(n):
        p, q = verts[k], verts[(k + 1) % n]
        d = (q - p) / np.linalg.norm(q - p)
        o = q - np.array([cx, 0.0])
        b = float(o @ d)
        t = -b + math.sqrt(b * b - (float(o @ o) - (0.97 * r_out) ** 2))
        c.segment(p, q + t * d, color="light", width=style.CTRL)
    c.polygon([tuple(v) for v in verts], color="ink", width=style.CTRL)
    c.circle((cx, 0.0), r_out, color="ink", width=style.VECTOR)


@figure("e3-04-stops", size=(W(1.0), 2.05), panels=2, ratios=(2.5, 1.0), share=False, alt=ALT)
def stops(a, b):
    # (a) the lens from the side
    axis(a, X0 - 0.1, XS + 0.45)
    for s in (1, -1):
        a.segment((X1 - 0.3, s * BARREL), (X3 + 0.45, s * BARREL), color="ink", width=style.CURVE)
        a.segment((0.0, s * A), (0.0, s * BARREL), color="ink", width=2.2)
    lens(a, X1, 1.15)
    doublet(a, X3 + 0.05, 1.0)
    a.region([(XS, -1.0), (XS + 0.12, -1.0), (XS + 0.12, 1.0), (XS, 1.0)], color="ink", k=0.55)
    a.polygon([(XS, -1.0), (XS + 0.12, -1.0), (XS + 0.12, 1.0), (XS, 1.0)], color="ink", width=style.CTRL)
    # the entrance pupil
    a.segment((X_EP, -D / 2), (X_EP, D / 2), color="muted", width=style.CTRL, dash="dashed")
    for s in (1, -1):
        a.segment((X_EP - 0.07, s * D / 2), (X_EP + 0.07, s * D / 2), color="ink", width=style.VECTOR)
    for th, col, w in ((0.0, "muted", style.VECTOR), (TH, "accent", style.VECTOR)):
        u0 = -math.tan(th)
        ends = []
        for yp in (D / 2, 0.0, -D / 2):
            y1 = yp + u0 * (X1 - X_EP)
            pts = trace(y1, u0)
            assert abs(pts[1][1] - yp / M_EP) < 1e-12                # through the iris, at the image of the pupil
            assert abs(pts[0][1]) < 1.15 and abs(pts[2][1]) < 1.0
            ends.append(pts[-1][1])
            ray(a, (X0, yp + u0 * (X0 - X_EP)), pts[0], color=col, width=w, at=0.45)
            a.path(pts, color=col, width=w)
            a.segment(pts[0], (X_EP, yp), color=col, width=style.CONSTR, dash="dotted")
        assert max(ends) - min(ends) < 1e-12 and abs(ends[0] - F * u0) < 1e-12
    # D, the width of the beam along the axis, which fills the pupil
    xd = X0 + 0.25
    a.arrow((xd, -D / 2), (xd, D / 2), color="ink", width=style.CTRL, both=True)
    a.label((xd, -D / 4), "D", pos="left")
    # f, from the rear principal plane to the sensor
    yf = -1.62
    a.arrow((XH, yf), (XS, yf), color="ink", width=style.CTRL, both=True)
    for x in (XH, XS):
        a.segment((x, yf - 0.12), (x, yf + 0.12 if x == XH else -1.0), color="muted", width=style.CONSTR)
    a.label(((XH + XS) / 2, yf), "f", pos="below")
    leader(a, (0.0, 0.95 * BARREL), (0.55, 1.85), "iris (aperture stop)", "above")
    leader(a, (X_EP, -D / 2 - 0.05), (-0.75, -1.95), "entrance pupil", "below")
    a.text((XS + 0.06, 1.0), "sensor", pos="above")
    a.caption = "the lens from the side"

    # (b) the iris from the front
    for cx, n_f, text in ((0.0, 2.0, "f/2"), (2.5, 4.0, "f/4")):
        iris_face(b, cx, 0.55 * 2.0 / n_f)
        b.text((cx, -1.0), text, pos="below")
    b.caption = "the iris from the front"

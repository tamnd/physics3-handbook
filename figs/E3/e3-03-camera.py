"""E3, Chapter 3, fig:lns-camera. One converging lens used two ways; lengths in units of f = 1, not to scale.
(a) A camera: a far object (drawn at s_o = 4 f, with a break in the axis) gives a small real image at s_i = 4/3 f,
m = -1/3 (asserted), close to the focal plane, on the sensor. A double arrow at the lens shows that it moves to focus.
(b) A projector: a slide at s_o = 1.25 f, just outside F, gives a large real image at s_i = 5 f, m = -4 (asserted), on a
far screen (a break in the axis). Both images are upside down. The rays are the principal rays of the thin lens.
"""

import numpy as np

from _e3_03 import W, axis, lens, magnification, obj, ray, thin_image
from phb.figlib import figure, style

F = 1.0
SO_A, H_A = 4.0, 1.0
SO_B, H_B = 1.25, 0.35
SI_A, SI_B = thin_image(SO_A, F), thin_image(SO_B, F)
M_A, M_B = magnification(SO_A, SI_A), magnification(SO_B, SI_B)
assert abs(SI_A - 4 / 3) < 1e-9 and abs(M_A + 1 / 3) < 1e-9
assert abs(SI_B - 5.0) < 1e-9 and abs(M_B + 4.0) < 1e-9
assert SO_B > F and SI_A < 1.5 * F

ALT = ("Two drawings of a lens, not to scale. (a) A camera. A tall object far away on the left sends rays through the "
       "lens. They meet close behind the lens, on the sensor, in a small image upside down. A double arrow at the lens "
       "shows that the lens moves to focus. (b) A projector. A lamp lights a small slide just outside the focal point "
       "F. The rays from the slide pass through the lens and spread to a far screen, where they make a large image "
       "upside down.")


def rays_from(so, h, f):
    """The principal rays from the top of an object at s_o: the point on the lens and the direction after it."""
    out = [((0.0, h), np.array([f, -h])), ((0.0, 0.0), np.array([so, -h]))]
    if so > 2 * f:
        out.append(((0.0, h * f / (f - so)), np.array([1.0, 0.0])))
    return [(np.array(q, float), d / np.linalg.norm(d)) for q, d in out]


def broken_axis(c, x0, x1, xb, gap, s):
    """The axis from x0 to x1 with a break mark (two slanted strokes) at xb."""
    axis(c, x0, xb - gap)
    axis(c, xb + gap, x1)
    for x in (xb - gap, xb + gap):
        c.segment((x - 0.4 * s, -s), (x + 0.4 * s, s), color="ink", width=style.VECTOR)


def strip(c, x, y0, y1, w):
    c.region([(x, y0), (x + w, y0), (x + w, y1), (x, y1)], color="muted", k=0.6)


@figure("e3-03-camera", size=(W(1.0), 1.9), panels=2, ratios=(6.3, 8.0), alt=ALT)
def camera(a, b):
    # (a) the camera
    broken_axis(a, -4.3, 1.85, -2.3, 0.09, 0.14)
    lens(a, 0.0, 1.15, label=None)
    strip(a, SI_A, -0.5, 0.5, 0.1)
    p = np.array([-SO_A, H_A])
    top = np.array([SI_A, M_A * H_A])
    for q, d in rays_from(SO_A, H_A, F):
        assert abs((top - q)[0] * d[1] - (top - q)[1] * d[0]) < 1e-9
        ray(a, p, q, width=style.VECTOR)
        a.segment(q, top, color="accent", width=style.VECTOR)
    obj(a, -SO_A, H_A)
    obj(a, SI_A, M_A * H_A)
    a.label((-SO_A, 0.0), "O", pos="below")
    a.point((-F, 0.0), "F", pos="below left")
    a.text((0.0, 1.15), "lens", pos="above")
    a.text((SI_A + 0.05, 0.5), "sensor", pos="above")
    a.arrow((-0.45, -1.4), (0.15, -1.4), both=True)
    a.caption = "camera"

    # (b) the projector
    broken_axis(b, -2.6, 5.4, 3.1, 0.09, 0.14)
    lens(b, 0.0, 0.6)
    strip(b, SI_B, -1.75, 0.55, 0.1)
    c0 = np.array([-2.15, 0.0])
    b.circle(c0, 0.2, color="ink", width=style.VECTOR, fill="white")
    for ang in (-50, 0, 50):
        u = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        b.segment(c0 + 0.28 * u, c0 + 0.42 * u, color="ink", width=style.CTRL)
    b.text((c0[0], -0.2), "lamp", pos="below")
    p = np.array([-SO_B, H_B])
    top = np.array([SI_B, M_B * H_B])
    for q, d in rays_from(SO_B, H_B, F):
        assert abs((top - q)[0] * d[1] - (top - q)[1] * d[0]) < 1e-9
        ray(b, p, q, width=style.VECTOR)
        ray(b, q, top, width=style.VECTOR, at=0.3)
    obj(b, -SO_B, H_B)
    obj(b, SI_B, M_B * H_B)
    b.text((-SO_B, H_B), "slide", pos="above")
    b.point((-F, 0.0), "F", pos="below")
    b.point((F, 0.0), "F'", pos="above right")
    b.text((SI_B + 0.05, 0.55), "screen", pos="above")
    b.caption = "projector"

"""E3, Chapter 3, fig:lns-real-virtual. A converging lens with f = 100 mm; lengths in mm, the object 30 mm tall.
(a) The object at s_o = 150 mm gives a real image at s_i = 300 mm with m = -2 (asserted), upside down. The three
principal rays from the top of the object (parallel, through the centre, through F) meet at the top of the image.
(b) The object at s_o = 60 mm, inside F, gives a virtual image at s_i = -150 mm with m = +2.5 (asserted), upright. The
three rays leave the lens spreading; their lines drawn back (dashed) meet at the top of the image, which the eye sees.
"""

import numpy as np

from _e3_03 import W, axis, lens, magnification, obj, ray, thin_image
from phb.figlib import figure, style

F = 100.0
H = 30.0
SO_A, SO_B = 150.0, 60.0
SI_A, SI_B = thin_image(SO_A, F), thin_image(SO_B, F)
M_A, M_B = magnification(SO_A, SI_A), magnification(SO_B, SI_B)
assert abs(SI_A - 300.0) < 1e-9 and abs(M_A + 2.0) < 1e-9
assert abs(SI_B + 150.0) < 1e-9 and abs(M_B - 2.5) < 1e-9

ALT = ("Two drawings of a converging lens with its focal points F and F' on the axis. (a) An upright object arrow O "
       "stands outside F on the left. Three rays from its top pass through the lens and meet on the right at the top "
       "of a larger image arrow I, upside down: a real image. (b) The object O stands inside F. The three rays leave "
       "the lens spreading towards an eye on the right. Dashed lines continue them back to the left, where they meet "
       "at the top of a larger upright image I, in front of the lens: a virtual image.")


def principal(so, h, f):
    """The three principal rays from the top of an object at s_o: the point where each meets the lens (x = 0) and
    its unit direction after the lens."""
    p = np.array([-so, h])
    out = []
    q = np.array([0.0, h])
    d = np.array([f, 0.0]) - q
    out.append((q, d / np.linalg.norm(d)))
    d = -p
    out.append((np.array([0.0, 0.0]), d / np.linalg.norm(d)))
    q = np.array([0.0, h * f / (f - so)])
    out.append((q, np.array([1.0, 0.0])))
    return p, out


def on_line(q, d, pt):
    v = np.asarray(pt, float) - q
    return abs(v[0] * d[1] - v[1] * d[0]) < 1e-9 * max(1.0, float(np.hypot(*v)))


def eye(c, p, r):
    c.circle(p, r, color="ink", width=style.VECTOR, fill="white")
    c.point((p[0] - 0.55 * r, p[1]), r=1.6)
    c.text((p[0], p[1] - r), "eye", pos="below")


@figure("e3-03-real-virtual", size=(W(1.0), 2.0), panels=2, ratios=(52, 40), alt=ALT)
def real_virtual(a, b):
    # (a) the real image
    axis(a, -175.0, 335.0)
    lens(a, 0.0, 72.0)
    p, rays = principal(SO_A, H, F)
    top = np.array([SI_A, M_A * H])
    for i, (q, d) in enumerate(rays):
        assert on_line(q, d, top)
        end = q + (325.0 - q[0]) / d[0] * d
        ray(a, p, q, width=style.VECTOR)
        ray(a, q, end, width=style.VECTOR, at=0.45)
    obj(a, -SO_A, H)
    obj(a, SI_A, M_A * H)
    a.label((-SO_A, 0.0), "O", pos="below")
    a.label((SI_A, 0.0), "I", pos="above")
    a.point((-F, 0.0), "F", pos="below left")
    a.point((F, 0.0), "F'", pos="above right")
    a.caption = "real image"

    # (b) the virtual image
    axis(b, -165.0, 215.0)
    lens(b, 0.0, 85.0)
    p, rays = principal(SO_B, H, F)
    top = np.array([SI_B, M_B * H])
    b.segment((-F, 0.0), p, color="muted", width=style.CONSTR, dash="dotted")
    for q, d in rays:
        assert on_line(q, d, top)
        end = q + (150.0 - q[0]) / d[0] * d
        ray(b, p, q, width=style.VECTOR)
        ray(b, q, end, width=style.VECTOR)
        b.segment(q, top, color="muted", width=style.CTRL, dash="dashed")
    obj(b, -SO_B, H)
    obj(b, SI_B, M_B * H, virtual=True)
    b.label((-SO_B, 0.0), "O", pos="below")
    b.label((SI_B, 0.0), "I", pos="below")
    b.point((-F, 0.0), "F", pos="below")
    b.point((F, 0.0), "F'", pos="above right")
    eye(b, (195.0, 0.0), 14.0)
    b.caption = "virtual image"

"""E3, Chapter 3, fig:lns-principal-rays. The three principal rays from the top of an object, in units of |f|.

(a) A converging lens, f = 1: the object O at s_o = 1.6 with the height 0.5 gives a real image I at s_i = 2.667 with
the height -0.833 (thin_image, magnification). F is at x = -1 and F' at x = +1.
(b) A diverging lens, f = -1: the object at s_o = 2 with the height 0.6 gives a virtual image at s_i = -0.667 with the
height 0.2. F' is now in front (x = -1) and F behind (x = +1). The rays that leave the lens are drawn back (dashed)
to the top of the virtual image.
Each ray is a straight line through the computed points; the code asserts that the rays meet at the image top.
"""

import numpy as np

from _e3_03 import W, axis, lens, magnification, obj, ray, thin_image
from phb.figlib import figure, style

SO_A, H_A, F_A = 1.6, 0.5, 1.0
SI_A = thin_image(SO_A, F_A)
HI_A = H_A * magnification(SO_A, SI_A)
assert round(SI_A, 3) == 2.667 and round(HI_A, 3) == -0.833

SO_B, H_B, F_B = 2.0, 0.6, -1.0
SI_B = thin_image(SO_B, F_B)
HI_B = H_B * magnification(SO_B, SI_B)
assert round(SI_B, 3) == -0.667 and round(HI_B, 3) == 0.2


def line_y(p, q, x):
    """The height at x of the line through p and q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    return p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])


ALT = ("Two drawings of the three principal rays from the top of an object arrow O. (a) A converging lens. The ray "
       "parallel to the axis bends through the focal point F' behind the lens. The ray through the centre goes "
       "straight on. The ray through the focal point F in front of the lens leaves parallel. The three rays meet "
       "below the axis at the top of a real image I, upside down and larger. (b) A diverging lens. The ray parallel "
       "to the axis leaves as if it came from F', which is now in front of the lens. The ray aimed at F behind the "
       "lens leaves parallel. The ray through the centre goes straight on. Dashed lines drawn back meet at the top "
       "of a virtual image I in front of the lens, upright and smaller.")


@figure("e3-03-principal-rays", size=(W(1.0), 2.3), panels=2, alt=ALT)
def principal(a, b):
    a.view(-2.05, 3.25, -1.25, 1.2)
    axis(a, -2.0, 3.2)
    lens(a, 0.0, 1.05, bulge=0.1)
    top, img = np.array([-SO_A, H_A]), np.array([SI_A, HI_A])
    obj(a, -SO_A, H_A, "O", pos="left")
    obj(a, SI_A, HI_A, "I", pos="below left")
    xe = 3.15
    ray(a, top, (0.0, H_A), width=style.VECTOR, at=0.6)
    assert abs(line_y((0.0, H_A), (F_A, 0.0), SI_A) - HI_A) < 1e-12
    ray(a, (0.0, H_A), (xe, line_y((0.0, H_A), (F_A, 0.0), xe)), width=style.VECTOR, at=0.3)
    assert abs(line_y(top, (0.0, 0.0), SI_A) - HI_A) < 1e-12
    ray(a, top, (xe, line_y(top, (0.0, 0.0), xe)), width=style.VECTOR, at=0.3)
    y_f = line_y(top, (-F_A, 0.0), 0.0)
    assert abs(y_f - HI_A) < 1e-12
    ray(a, top, (0.0, y_f), width=style.VECTOR, at=0.35)
    ray(a, (0.0, y_f), (xe, y_f), width=style.VECTOR, at=0.4)
    a.point((-F_A, 0.0), "F", pos="below left")
    a.point((F_A, 0.0), "F'", pos="above right")
    a.caption = "converging lens"

    b.view(-2.35, 1.9, -0.75, 1.7)
    axis(b, -2.3, 1.85)
    lens(b, 0.0, 0.9, kind="concave", bulge=0.12)
    top, img = np.array([-SO_B, H_B]), np.array([SI_B, HI_B])
    fp, ff = np.array([F_B, 0.0]), np.array([-F_B, 0.0])
    obj(b, -SO_B, H_B, "O", pos="left")
    obj(b, SI_B, HI_B, virtual=True)
    b.label((SI_B, 0.0), "I", pos="below")
    xe = 1.75
    ray(b, top, (0.0, H_B), width=style.VECTOR, at=0.6)
    assert abs(line_y(fp, (0.0, H_B), SI_B) - HI_B) < 1e-12
    ray(b, (0.0, H_B), (xe, line_y(fp, (0.0, H_B), xe)), width=style.VECTOR, at=0.5)
    b.segment(fp, (0.0, H_B), color="accent", width=style.CTRL, dash="dashed")
    y_f = line_y(top, ff, 0.0)
    assert abs(y_f - HI_B) < 1e-12
    ray(b, top, (0.0, y_f), width=style.VECTOR, at=0.5)
    b.segment((0.0, y_f), ff, color="muted", width=style.CTRL, dash="dotted")
    ray(b, (0.0, y_f), (xe, y_f), width=style.VECTOR, at=0.6)
    b.segment(img, (0.0, y_f), color="accent", width=style.CTRL, dash="dashed")
    assert abs(line_y(top, (0.0, 0.0), SI_B) - HI_B) < 1e-12
    ray(b, top, (xe, line_y(top, (0.0, 0.0), xe)), width=style.VECTOR, at=0.3)
    b.point(fp, "F'", pos="below left")
    b.point(ff, "F", pos="below right")
    b.caption = "diverging lens"

"""E3, Chapter 5, fig:pol-exr-sunstone (an exercise, exr:pol-sunstone). A crystal of calcite held against a patch of
sky, seen from the front: a rhomb outline, with a round hole on its far side, over a tinted patch of sky. The crystal
shows two images of the hole, the o image and the e image, shifted from each other along the principal plane
(horizontal here). A double arrow on each image shows the direction of its field: the e field in the principal plane
(horizontal), the o field at a right angle to it (vertical, asserted). The dashed double arrow through the centre of
the o image shows the field of the polarized part of the sky, at the angle alpha = 30 degrees (chosen for the drawing)
to the field of the o image; a dotted line carries the direction of the o field past the rim of the image, and alpha
is marked between it and the dashed arrow, outside the image.
"""

import numpy as np

from _e3_05 import W, stroke, unit
from phb.figlib import figure, style

ALPHA = 30.0
O_DIR, E_DIR = 90.0, 0.0                    # the directions of the fields of the o and e images, from x
assert abs(np.dot(unit(O_DIR), unit(E_DIR))) < 1e-12
SKY_DIR = O_DIR + ALPHA                     # the polarized part of the sky, turned by alpha from the o field
R = 0.42                                    # the radius of an image
CO, CE = np.array([1.05, 1.0]), np.array([2.3, 1.0])
assert abs((CE - CO)[1]) < 1e-12 and np.linalg.norm(CE - CO) > 2 * R + 0.3     # shifted along the principal plane
HALF_IMG, HALF_SKY = 0.3, 0.82              # the half lengths of the double arrows
RHOMB = [(-1.0, 0.0), (3.6, 0.0), (4.35, 2.05), (-0.25, 2.05)]
ARC = 0.62                                  # the radius of the mark of alpha, outside the image
assert ARC > R + 0.12 and HALF_SKY > ARC + 0.12
# the dashed arrow stays clear of the e image
_tip = CO + HALF_SKY * unit(SKY_DIR)
assert np.linalg.norm(_tip - CE) > R + 0.2

ALT = ("A front view of a crystal of calcite held against a patch of sky. The crystal is a slanted four-sided outline. "
       "Inside it are two bright round images of a hole side by side: the o image at the left and the e image at the "
       "right. A double arrow on the o image is vertical; a double arrow on the e image is horizontal, at a right "
       "angle to it. A longer dashed double arrow through the centre of the o image leans 30 degrees to the left "
       "of the vertical: the field of the polarized part of the sky. The angle alpha between it and the vertical "
       "direction of the o field is marked just above the o image.")


@figure("e3-05-exr-sunstone", size=(W(0.7), 2.2), alt=ALT)
def exr_sunstone(c):
    # the sky, the crystal, the two images
    c.polygon([(-1.4, -0.35), (4.75, -0.35), (4.75, 2.4), (-1.4, 2.4)], fill="muted!10", color="muted",
              width=style.CONSTR)
    c.polygon(RHOMB, fill="muted!35", color="ink", width=style.VECTOR)
    for p in (CO, CE):
        c.circle(p, R, color="ink", width=style.CTRL, fill="white")
    # the fields of the images
    stroke(c, CO, HALF_IMG * unit(O_DIR), width=style.CURVE)
    stroke(c, CE, HALF_IMG * unit(E_DIR), width=style.CURVE)
    # the field of the polarized part of the sky, and alpha
    d = HALF_SKY * unit(SKY_DIR)
    c.arrow(CO - d, CO + d, color="ink", width=style.VECTOR, dash="dashed", both=True)
    c.segment(CO + (R + 0.03) * unit(O_DIR), CO + HALF_SKY * unit(O_DIR), color="ink", width=style.CTRL,
              dash="dotted")
    c.arc(CO, ARC, O_DIR, SKY_DIR, color="ink", width=style.CTRL)
    c.label(CO + (ARC + 0.02) * unit(0.5 * (SKY_DIR + O_DIR)), r"\alpha", pos=0.5 * (SKY_DIR + O_DIR), gap=2.0)
    # the names
    c.text(CO - (R, 0.0), "o image", pos="left", gap=3.0)
    c.text(CE + (R, 0.0), "e image", pos="right", gap=3.0)
    c.text((2.75, 0.0), "calcite", pos="above", gap=3.0)
    c.text((-1.4, 2.4), "sky", pos="below right", gap=3.0)

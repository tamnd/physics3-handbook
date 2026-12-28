"""F4, Chapter 12, fig:tns-ellipse. The ellipse of inertia of the phone in the plane of its face, over its outline.

The phone is drawn to 10 units per metre. The ellipse x_i I_ij x_j = 1 is drawn with the semi-axis 1/sqrt(I1)
scaled to 0.9 units along the long edge; along the short edge it is sqrt(I1/I2) = 1/2.05 of that, 0.439 units, and
along the diagonal of the face, 25.9 degrees from the long edge, it is 0.9 sqrt(I1/In) = 0.709 units with
In = 1.19e-4 kg m^2 (asserted in _f4_12). The ratio of the sides of the phone is 2.06.
"""

import math

import numpy as np

from _f4_12 import DIAG, PA, PB, PI1, PI2, moment, phone

from phb.figlib import WIDE, figure, style

S, R1 = 10.0, 0.9
R2 = R1 * math.sqrt(PI1 / PI2)
RN = R1 * math.sqrt(PI1 / moment(DIAG))
assert round(R1 / R2, 2) == 2.05 and round(PA / PB, 2) == 2.06 and round(RN, 3) == 0.709
_t = math.radians(DIAG)
assert abs((RN * math.cos(_t) / R1) ** 2 + (RN * math.sin(_t) / R2) ** 2 - 1) < 1e-9

ALT = ("The phone seen face on, its long edge across, with an ellipse drawn over it, centred on its centre. The "
       "ellipse is longest along the long edge, where its radius is marked one over the square root of I 1, and about "
       "half as tall along the short edge, marked one over the square root of I 2; its shape is close to that of the "
       "phone. A dashed line along the diagonal of the face meets the ellipse at a point marked one over the square "
       "root of I n.")


@figure("f4-12-ellipse", size=(WIDE, 2.0), alt=ALT)
def ellipse(c):
    phone(c, S * PA, S * PB)
    a = np.radians(np.linspace(0, 360, 181))
    c.path(np.stack([R1 * np.cos(a), R2 * np.sin(a)], axis=1), color="accent", width=style.CURVE, closed=True)
    c.path([(0, 0), (R1, 0)], color="ink", width=style.CTRL)
    c.label((R1, 0), "1/\\sqrt{I_1}", pos="right", gap=3)
    c.path([(0, 0), (0, -R2)], color="ink", width=style.CTRL)
    c.label((0, -R2), "1/\\sqrt{I_2}", pos="below", gap=3)
    d = np.array([math.cos(_t), math.sin(_t)])
    c.path([-1.3 * RN * d, 1.3 * RN * d], color="muted", width=style.CTRL, dash="dashed")
    c.point(RN * d, r=1.7)
    c.label(1.3 * RN * d, "1/\\sqrt{I_{\\hat{n}}}", pos="right", gap=3)
    c.point((0, 0), r=1.2)

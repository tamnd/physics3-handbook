"""E3, Chapter 12, fig:grt-exr-littrow (exercise exr:grt-dvd-littrow). A DVD as a reflection grating near the
Littrow arrangement, a sketch seen from above, not to scale.

A piece of DVD with its metal layer lies along the page x (a grey bar whose top, the metal, is drawn as a row of
small teeth: the grooves of a reflection grating seen edge on). The light meets it at P, where its normal stands
dashed. The tube, with the slit at its far end and a short arrow of light going into the slit, and the phone lie
side by side; both point at P at the angle theta_L from the normal (an arc between the normal and the axis of the
tube, labelled theta_L; no value is printed). The light comes down the tube to P (a ray with an arrow). The order
m = 2 goes back along it, into the lens of the phone (a dot on the face of the phone beside the end of the tube), a
few degrees from the light because the phone sits beside the tube (near the Littrow arrangement, not at it). The
order 0 leaves on the mirror side, at theta_L on the other side of the normal ("m = 0").

The angle is drawn at THETA_L = asin(589.29/740) = 52.8 degrees (calc11.py: the second order of the D lines of a DVD
of d = 740 nm comes back along the light when 2 d sin(theta_L) = 2 lambda, so sin(theta_L) = lambda/d; asserted).
The phone's lens lies 0.42 units beside the axis of the tube at 2.6 units from P, so the order 2 drawn makes 9.2
degrees with the light (asserted below 12 degrees). Labels: slit, tube, phone, DVD, m = 2, m = 0, theta_L.
"""

import math

import numpy as np

from _e3_12b import W, ray
from phb.figlib import figure, style

D, LAM = 740.0, 589.29
THETA_L = math.degrees(math.asin(LAM / D))
assert round(THETA_L, 1) == 52.8
assert abs(2 * D * math.sin(math.radians(THETA_L)) - 2 * LAM) < 1e-9     # the order 2 goes back along the light
P = np.array([0.0, 0.0])
th = math.radians(THETA_L)
A = np.array([-math.sin(th), math.cos(th)])          # from P up the tube
N = np.array([math.cos(th), math.sin(th)])           # across the tube, towards the normal
M0 = np.array([math.sin(th), math.cos(th)])          # the order 0, the mirror direction
HW = 0.18                                            # the half width of the tube
T0, T1 = 2.4, 5.0                                    # the near and the far end of the tube, from P
LENS = P + 2.6 * A - 0.42 * N
GAP = math.degrees(math.atan2(0.42, 2.6))
assert round(GAP, 1) == 9.2 and GAP < 12

ALT = ("A sketch seen from above, not to scale. A piece of DVD lies along the bottom, a grey bar whose top is a row "
       "of small teeth, the grooves of its metal layer. A dashed normal stands on it. A tube with a slit at its far "
       "end and a phone lie side by side at the upper left, both pointing down at the same point of the DVD, at "
       "the angle theta L from the normal. Light comes down the tube to the DVD; the second order, m = 2, goes back "
       "up along it into the lens of the phone, beside the end of the tube. The order 0, m = 0, leaves to the upper "
       "right, on the other side of the normal, as from a mirror.")


@figure("e3-12-exr-littrow", size=(W(0.8), 2.5), alt=ALT)
def exr_littrow(c):
    # the DVD: a bar with the grooves of its metal on top
    x0, x1, h = -1.7, 2.7, 0.16
    c.polygon([(x0, -h), (x1, -h), (x1, 0.0), (x0, 0.0)], fill="muted!45", color="ink", width=style.CONSTR)
    teeth, p, x = [], 0.09, x0
    while x < x1 - 1e-9:
        teeth += [(x, 0.0), (x + 0.7 * p, 0.035)]
        x += p
    teeth.append((x1, 0.0))
    c.path(teeth, color="ink", width=style.CTRL)
    c.text((x1, -h / 2), "DVD", pos="right", gap=3)
    # the normal and the angle
    c.segment(P, P + (0.0, 3.1), color="muted", width=style.CTRL, dash="dashed")
    c.angle(P, P + (0.0, 1.0), P + A, r"\theta_\mathrm{L}", r=34)
    # the tube with its slit
    q = [P + T0 * A + HW * N, P + T1 * A + HW * N, P + T1 * A - HW * N, P + T0 * A - HW * N]
    c.segment(q[0], q[1], color="ink", width=style.CURVE)
    c.segment(q[3], q[2], color="ink", width=style.CURVE)
    for s in (1, -1):
        c.segment(P + T1 * A + s * HW * N, P + T1 * A + s * 0.05 * N, color="ink", width=style.CURVE)
    c.text(P + T1 * A + HW * N, "slit", pos=math.degrees(math.atan2(N[1], N[0])), gap=3)
    c.text(P + 3.7 * A + HW * N, "tube", pos=math.degrees(math.atan2(N[1], N[0])), gap=3)
    # the phone, beside the near end of the tube, its lens looking down at P
    ph = [P + 2.6 * A - 0.26 * N, P + 2.6 * A - 1.55 * N, P + 2.78 * A - 1.55 * N, P + 2.78 * A - 0.26 * N]
    c.polygon(ph, fill="light", color="ink", width=style.CTRL)
    c.circle(LENS, 0.04, fill="ink", color="ink", width=style.CONSTR)
    c.text(P + 2.69 * A - 1.55 * N, "phone", pos=math.degrees(math.atan2(-N[1], -N[0])), gap=3)
    # the light, the order 2 and the order 0
    ray(c, P + 5.8 * A, P + T1 * A, at=0.75)
    ray(c, P + T1 * A, P, at=0.7)
    ray(c, P, LENS - 0.06 * (LENS - P) / np.linalg.norm(LENS - P), at=0.45)
    c.label(P + 1.5 * (LENS - P) / np.linalg.norm(LENS - P), "m = 2", pos=math.degrees(math.atan2(-N[1], -N[0])),
            gap=4)
    ray(c, P, P + 2.6 * M0, at=0.6)
    c.label(P + 2.6 * M0, "m = 0", pos="right", gap=3)

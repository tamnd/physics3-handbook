"""F3, Chapter 8, fig:ith-faraday-loop. The induced electric field inside a long coil whose field grows.

A view along the axis of the coil, from +z (drawn in centimetres). The coil is the grey circle of radius 8 cm. The
magnetic field inside is uniform, along +z, out of the page (dots in small circles), and grows at dB/dt = 0.50 T/s.
The induced field E = (1/2) (dB/dt) (y, -x) is drawn as arrows tangent to the circles of radius 2, 4 and 6 cm about
the axis, clockwise as seen from +z, each centred on its point, with the length 1.2 cm per 0.01 V/m, so that the length
grows in proportion to the distance r. The circle r = 4.0 cm is in the accent, with the emf
pi r^2 dB/dt = 2.513 mV and the field r (dB/dt)/2 = 0.010 V/m on it. Asserted: pi (0.04)^2 (0.5) = 2.513e-3 V;
0.04 x 0.5/2 = 0.010 V/m; the integral of E around that circle, counterclockwise, by the trapezoid rule, is
-2.513e-3 V (the field runs clockwise, against the right-hand rule with +z, as Lenz's rule asks); the z component of
the curl of E by central differences is -dB/dt.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

BDOT, R_LOOP, R_COIL = 0.50, 0.040, 8.0


def efield(x, y):
    """The induced field in V/m at (x, y) in metres."""
    return 0.5 * BDOT * np.array([y, -x])


EMF = math.pi * R_LOOP ** 2 * BDOT
assert round(EMF, 6) == 2.513e-3
E_LOOP = R_LOOP * BDOT / 2
assert abs(E_LOOP - 0.010) < 1e-15
_t = np.linspace(0.0, 2 * math.pi, 401)[:-1]
_p = R_LOOP * np.stack([np.cos(_t), np.sin(_t)])
_dp = R_LOOP * np.stack([-np.sin(_t), np.cos(_t)])
_line = float(np.mean(np.sum(efield(*_p) * _dp, axis=0))) * 2 * math.pi
assert abs(_line + EMF) < 1e-15
_h, _x, _y = 1e-5, 0.03, -0.02
_curl = ((efield(_x + _h, _y)[1] - efield(_x - _h, _y)[1])
         - (efield(_x, _y + _h)[0] - efield(_x, _y - _h)[0])) / (2 * _h)
assert abs(_curl + BDOT) < 1e-9

K = 120.0                       # cm of the drawing per (V/m)
RINGS = ((2.0, 6, 0.0), (4.0, 8, 22.5), (6.0, 12, 0.0))
DOTS = ((0.0, 1, 0.0), (3.0, 6, 0.0), (5.0, 10, 9.0), (7.0, 14, 6.0))

ALT = ("A view along the axis of a long coil, drawn as a grey circle. Inside it, small circles with dots show the "
       "magnetic field coming out of the page, growing at 0.50 tesla per second. Arrows of the induced electric field "
       "lie on circles about the centre at three distances; they run clockwise, and the arrows on the outer circles "
       "are longer, in proportion to the distance. The circle of radius 4.0 cm is drawn in the accent colour. Beside "
       "the coil: the emf around that circle, pi r squared times dB/dt, is 2.513 mV, and the field on it, r times "
       "dB/dt over 2, is 0.010 V/m.")


def outof(c, p, r=0.32):
    c.circle(p, r, color="muted", width=style.CONSTR)
    c.point(p, color="muted", r=0.9)


@figure("f3-08-faraday-loop", size=(WIDE, 2.4), alt=ALT)
def faraday_loop(c):
    c.circle((0, 0), R_COIL, color="muted", width=style.CURVE)
    c.text((R_COIL * math.cos(2.4), R_COIL * math.sin(2.4)), "coil", pos="above left", color="muted", gap=2)
    for r, n, a0 in DOTS:
        for k in range(n):
            t = math.radians(a0 + 360 * k / n)
            outof(c, (r * math.cos(t), r * math.sin(t)))
    c.circle((0, 0), 100 * R_LOOP, color="accent", width=style.CURVE)
    for r, n, a0 in RINGS:
        for k in range(n):
            t = math.radians(a0 + 360 * k / n)
            p = np.array([r * math.cos(t), r * math.sin(t)])
            w = K * efield(*(p / 100))
            c.arrow(p - w / 2, p + w / 2, color="ink", width=style.VECTOR)
    t = math.radians(-60)
    c.label((6.0 * math.cos(t), 6.0 * math.sin(t)), "\\mathbf{E}", pos="below right", gap=4)
    c.segment((0, 0), (0, 4.0), color="accent", width=style.CONSTR)
    c.label((0, 2.6), "r", pos="right", color="accent", gap=2)
    x0 = 10.0
    c.text((x0, 6.5), "$\\mathbf{B}$ out of the page", pos="right", gap=0)
    c.label((x0, 4.2), "\\mathrm{d}B/\\mathrm{d}t = 0.50\\ \\mathrm{T/s}", pos="right", gap=0)
    c.label((x0, 0.6), "r = 4.0\\ \\mathrm{cm}", pos="right", gap=0, color="accent")
    c.text((x0, -1.7), "emf $= \\pi r^2\\,\\mathrm{d}B/\\mathrm{d}t = 2.513$ mV", pos="right", gap=0, color="accent")
    c.label((x0, -4.0), "E = r\\,(\\mathrm{d}B/\\mathrm{d}t)/2 = 0.010\\ \\mathrm{V/m}", pos="right", gap=0,
            color="accent")

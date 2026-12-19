"""M1, Chapter 7, fig:contact-force-time. The model of ex:tennis-ball-force: the force of a hard floor on a tennis ball
rises and falls like half a sine wave, F(t) = F_max sin(pi t / Dt), over the contact time Dt = 5.0 ms. The numbers:
m = 57 g, h = 2.54 m, e = 0.75 and g = g_n. So v1 = sqrt(2 g h) = 7.06 m/s and J = m (1 + e) v1 = 0.704 N s. The mean
force is J/Dt = 141 N, and F_max = pi/2 times the mean = 221 N. The weight m g = 0.559 N is about 400 times smaller than
the peak. The weight is drawn to scale, so it lies close to the zero of the force."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 9.80665                        # m/s^2, g_n as in the text
M, H, E, DT = 0.057, 2.54, 0.75, 5.0e-3
V1 = math.sqrt(2 * G * H)
J = M * (1 + E) * V1
FBAR = J / DT
FMAX = math.pi * FBAR / 2
W = M * G
assert f"{V1:.2f}" == "7.06" and f"{J:.3f}" == "0.704" and f"{FBAR:.0f}" == "141" and f"{FMAX:.0f}" == "221"
assert f"{W:.3f}" == "0.559" and round(FMAX / W, -2) == 400


def force(t_ms):
    return FMAX * math.sin(math.pi * t_ms * 1e-3 / DT) if 0 <= t_ms <= DT * 1e3 else 0.0


# the area under the half sine is the impulse: 2 F_max Dt / pi = J
_n = 2000
_area = sum(force(5.0 * (i + 0.5) / _n) for i in range(_n)) * (DT / _n)
assert abs(_area - J) < 1e-6

ALT = ("A graph of the force F in newtons against the time t in milliseconds during one bounce of a tennis ball. The "
       "force rises from 0 at 0 milliseconds to a peak of 221 newtons at 2.5 milliseconds and falls to 0 at 5 "
       "milliseconds, like half a sine wave. The shaded area under the curve is the impulse J of 0.704 newton "
       "seconds. A dashed line at 141 newtons marks the mean force. A dotted line at 0.559 newtons, close to the "
       "time axis, marks the weight of the ball.")


@figure("m1-07-contact-force-time", size=(FULL, 2.4), alt=ALT)
def contact(c):
    f = ph.Frame(c, (-1.0, 7.0), (-20, 240), box=(0, 0, 8.6, 3.3))
    f.axes("t", "F", "ms", "N", xticks=range(0, 7), yticks=(0, 50, 100, 150, 200), over=0.3)
    ts = [5.0 * i / 200 for i in range(201)]
    pts = f.pts(ts, [force(t) for t in ts])
    c.region([f(0, 0), *pts, f(5.0, 0)], color="accent", k=0.8)
    c.curve(pts, color="accent")
    c.segment(f(0, FBAR), f(5.0, FBAR), color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(5.0, FBAR), rf"\bar{{F}} = {FBAR:.0f}\ \mathrm{{N}}", pos="right", gap=3)
    c.point(f(2.5, FMAX), r=1.8, color="accent")
    c.label(f(2.5, FMAX), rf"F_\mathrm{{max}} = {FMAX:.0f}\ \mathrm{{N}}", pos="above", gap=3)
    c.label(f(2.5, 62), rf"J = {J:.3f}\ \mathrm{{N\,s}}", pos="center")
    c.segment(f(-1.0, W), f(7.0, W), color="ink", width=style.VECTOR, dash="dotted")
    c.label(f(6.1, W), rf"m g = {W:.3f}\ \mathrm{{N}}", pos="above", gap=3)

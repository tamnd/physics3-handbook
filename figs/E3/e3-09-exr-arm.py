"""E3, Chapter 9, fig:fpi-exr-arm (exr:fpi-arm-phase). An arm cavity of LIGO.

(a) A sketch: the input mirror on the left, with the field reflection -r on its outside face and r on its inside
    face, and the transmissions t, t' (t t' = 1 - r^2); the far mirror on the right, which reflects all the light;
    L between them. The incident field E_0 comes from the left and the reflected field E_r leaves to the left (the
    beams are drawn apart; they run along the normal).
(b) The phase phi of E_r = E_0 (e^{i delta} - r) / (1 - r e^{i delta}) against delta from -pi to pi, for
    T = 1 - r^2 = 0.014, r = sqrt(0.986) = 0.99297: unwrapped, 0 at delta = 0. In closed form
    phi = 2 atan((1 + r)/(1 - r) tan(delta/2)) (checked against the angle of the formula to 1e-9), so phi runs
    from -pi to pi, flat near -pi, then up by a whole turn near delta = 0, then flat near pi. Its slope at 0 is
    (1 + r)/(1 - r) = 283.7, close to 4/T = 285.7 (asserted). The dashed line phi = delta, of slope 1, is the phase
    of one round trip.
"""

import math

import numpy as np

from _e3_07 import W, ray
from _e3_09 import mirror
from phb.figlib import figure, style
from phb.figlib import physics as ph

T_IN = 0.014
R_F = math.sqrt(1 - T_IN)
SLOPE = (1 + R_F) / (1 - R_F)
assert round(SLOPE, 1) == 283.7 and round(4 / T_IN, 1) == 285.7


def phase(d):
    """The unwrapped phase of E_r / E_0, 0 at d = 0."""
    return 2 * np.arctan(SLOPE * np.tan(np.asarray(d, float) / 2))


_d = np.concatenate([np.linspace(-math.pi + 1e-6, -0.05, 400), np.linspace(-0.05, 0.05, 2001),
                     np.linspace(0.05, math.pi - 1e-6, 400)])
_z = (np.exp(1j * _d) - R_F) / (1 - R_F * np.exp(1j * _d))
assert np.all(np.abs(np.abs(_z) - 1) < 1e-9)
assert np.all(np.abs(np.angle(np.exp(1j * (phase(_d) - np.angle(_z))))) < 1e-9)
_h = 1e-7
assert abs((phase(_h) - phase(-_h)) / (2 * _h) - SLOPE) < 1e-3
D = np.unique(np.concatenate([np.linspace(-math.pi, math.pi, 201), np.linspace(-0.08, 0.08, 321)]))
PHI = phase(np.clip(D, -math.pi + 1e-12, math.pi - 1e-12))

# (a)
MT, MH = 0.12, 1.0
XF = 2.0                    # the coated face of the far mirror
YB = 0.14                   # the beams drawn apart

ALT = ("Two panels. (a) A sketch of an arm cavity: an input mirror on the left, marked minus r on its outside face "
       "and r on its inside face, with t and t prime written below it, and a far mirror on the right that reflects "
       "all the light, a distance L away. The incident field E 0 arrives from the left and the reflected field E r "
       "leaves to the left. (b) A graph of the phase of E r against delta, both from minus pi to pi. The curve stays "
       "flat near minus pi, rises steeply by a whole turn near delta = 0, and stays flat near pi. A dashed straight "
       "line of slope 1 joins the corners, the phase of one round trip.")


@figure("e3-09-exr-arm", size=(W(0.75), 1.85), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def exr_arm(a, b):
    # ------------------------------------------------------------------------------------- (a) the arm
    mirror(a, MT, 1, mt=MT, mh=MH)
    mirror(a, XF, -1, mt=MT, mh=MH)
    x0 = -0.9
    ray(a, (x0, YB), (0.0, YB), at=0.55)
    ray(a, (0.0, -YB), (x0, -YB), at=0.55)
    a.segment((MT, YB), (XF, YB), color="accent", width=style.CTRL)
    a.segment((MT, -YB), (XF, -YB), color="accent", width=style.CTRL)
    a.label((x0, YB), r"E_0", pos="above right", gap=3)
    a.label((x0, -YB), r"E_\mathrm{r}", pos="below right", gap=3)
    a.label((0.0, MH / 2), r"-r", pos="above left", gap=2)
    a.label((MT, MH / 2), r"r", pos="above right", gap=2)
    a.label((MT / 2, -MH / 2), r"t,\ t'", pos="below", gap=3)
    a.text((XF + MT / 2, -MH / 2), "reflects all", pos="below", gap=3)
    ph.dimension(a, (MT, 0.42), (XF, 0.42), "L")
    # ------------------------------------------------------------------------------------- (b) the phase
    pi = math.pi
    f = ph.Frame(b, (-pi, pi), (-pi, pi), box=(0.0, 0.0, 1.7, 1.7))
    f.axes(r"\delta", r"\varphi", xticks=[-pi, 0, pi], yticks=[-pi, 0, pi], xticklabels=[r"-\pi", "0", r"\pi"],
           yticklabels=[r"-\pi", "0", r"\pi"], grid=False)
    f.curve(([-pi, pi], [-pi, pi]), color="ink", width=style.CTRL, dash="dashed")
    f.curve((D, PHI), color="accent", width=style.CURVE)
    b.text(f(0.9, 0.45), "one round trip", pos="below right", gap=2)

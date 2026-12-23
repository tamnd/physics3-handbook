"""F4, Chapter 5, fig:lpl-pole-response. A pair of poles and the impulse response it gives.

H(s) = 1/((s - sigma)^2 + omega^2) has the poles sigma +- i omega and the impulse response h(t) = e^(sigma t)
sin(omega t)/omega. Drawn at the start of the moving figure pole-response: sigma = -0.3 1/s and omega = 2 rad/s.
(a) The s plane (units 1/s), the left half plane shaded as stable, the two poles (accent crosses). (b) h(t) for
0 <= t <= 20 s (accent) with the envelope +-e^(sigma t)/omega (ink, dashed); the first peak is at t = atan(omega/
(-sigma))/omega = 0.7110 s with the height 0.3995 (asserted).
"""

import math

import numpy as np
from _f4_05 import cross, splane

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIG, OM = -0.3, 2.0
T = np.linspace(0, 20, 2001)
H = np.exp(SIG * T) * np.sin(OM * T) / OM
ENV = np.exp(SIG * T) / OM
T1 = math.atan(OM / -SIG) / OM
H1 = math.exp(SIG * T1) * math.sin(OM * T1) / OM
assert round(T1, 4) == 0.7110 and round(H1, 4) == 0.3995 and abs(float(H.max()) - H1) < 1e-4

ALT = ("(a) A plane with the axes Re s and Im s; the half to the left of the vertical axis is shaded and marked "
       "stable. Two crosses sit in it a little left of the axis, at heights 2 and minus 2. (b) A graph of the "
       "response against time from 0 to 20 seconds: an oscillation that starts at 0, peaks near 0.4 and shrinks "
       "inside two dashed curves that close in towards 0.")


@figure("f4-05-pole-response", size=(FULL, 2.0), panels=2, ratios=(0.8, 1.5), share=False, alt=ALT)
def pole_response(a, b):
    a.view(-1.8, 2.5, -2.8, 3.3)
    a.region([(-1.6, -2.5), (0.0, -2.5), (0.0, 2.5), (-1.6, 2.5)], color="muted", k=0.85)
    splane(a, -1.6, 1.2, -2.5, 2.5, xticks=[-1, 1], yticks=[-2, 2], zero="", yside="right")
    for y in (OM, -OM):
        cross(a, (SIG, y), 0.13)
    a.text((-0.85, 1.0), "stable", size="small")
    a.caption = "the poles $\\sigma \\pm i\\omega$"

    f = ph.Frame(b, (0, 20), (-0.5, 0.5), box=(0, 0, 3.0, 1.6))
    f.axes("t", "h", "s", "", xticks=[0, 5, 10, 15, 20], yticks=[-0.5, 0, 0.5], grid=False, xat=-0.5)
    b.path([f(0, 0), f(20, 0)], color="light", width=style.GRID)
    for s in (1, -1):
        f.curve((T, s * ENV), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, H), color="accent", width=style.CURVE)
    b.caption = "the impulse response"

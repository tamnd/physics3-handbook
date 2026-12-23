"""F4, Chapter 6, fig:pde-dalembert. A bump on the guitar string splits in two (the still of interactive/pde-dalembert).

The guitar string of ex:pde-guitar, c = 427.20 m/s, 64.8 cm long with its middle at x = 0. At t = 0 a Gaussian bump
2.0 mm high with sigma = 1.5 cm is held still and let go, so u1 = 0 and u = [u0(x - ct) + u0(x + ct)] / 2.
(a) u in mm against x in cm on the string, -32.4 <= x <= 32.4: t = 0 (muted, dashed) and t = 0.3 ms (accent, the
start value of the moving figure), two halves 1.0 mm high with peaks at +-12.8 cm (asserted). For t <= 0.6 ms the
halves stay clear of the fixed ends (u < 1e-3 mm there, asserted), so the ends play no part yet.
(b) The plane of x (cm) and t (ms), 0 <= t <= 0.6 ms: the lines x = +-ct (ink), the level t = 0.3 ms (dashed), and the
two peaks there as accent dots.
"""

import numpy as np
from _f4_06 import C_G, L_G, gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, S, T, TM = 2.0, 1.5, 0.3e-3, 0.6e-3
XE = L_G / 2 * 100
X = np.linspace(-XE, XE, 521)


def shape(t):
    d = C_G * t * 100
    return 0.5 * (gauss(X - d, S, H) + gauss(X + d, S, H))


D3 = C_G * T * 100
assert round(D3, 1) == 12.8 and round(2 * D3, 1) == 25.6
assert abs(0.5 * (H + float(gauss(2 * D3, S, H))) - 1.0) < 1e-6 and abs(shape(T).max() - 1.0) < 1e-3
assert float(shape(TM)[0]) < 1e-3 and float(shape(TM)[-1]) < 1e-3
assert round(L_G / 2 / C_G * 1e3, 2) == 0.76

ALT = ("(a) A string from minus 32.4 to 32.4 cm, with the displacement in millimetres. A dashed narrow bump 2 mm high "
       "sits at the middle at time zero. At 0.3 ms two highlighted bumps, each 1 mm high and the same width, sit at "
       "about minus 13 and plus 13 cm. (b) The plane of position and time, time upwards to 0.6 ms. Two straight lines "
       "start together at the middle at time zero and run apart, one to each side; a dashed level at 0.3 ms crosses "
       "them at two dots.")


@figure("f4-06-dalembert", size=(FULL, 2.1), panels=2, ratios=(1.5, 1.0), share=False, alt=ALT)
def dalembert(a, b):
    f = ph.Frame(a, (-XE, XE), (0, 2.2), box=(0, 0, 2.8, 1.5))
    f.axes("x", "u", "cm", "mm", xticks=[-30, -15, 0, 15, 30], yticks=[0, 1, 2], grid=False)
    f.curve((X, shape(0.0)), color="muted", width=style.CTRL, dash="dashed")
    f.curve((X, shape(T)), color="accent", width=style.CURVE)
    for x in (-XE, XE):
        a.path([f(x, 0), f(x, 0.6)], color="ink", width=style.VECTOR)
    a.label(f(1.2, H), "t = 0", pos="right", size="small", gap=3)
    a.label(f(D3 + 1.5, 1.0), "t = 0.3\\,\\mathrm{ms}", pos="above right", size="small", color="accent", gap=2)
    a.caption = "the string"

    g = ph.Frame(b, (-XE, XE), (0, 0.6), box=(0, 0, 1.8, 1.5))
    g.axes("x", "t", "cm", "ms", xticks=[-30, 0, 30], yticks=[0, 0.3, 0.6], grid=False, yat=-XE)
    tt = np.array([0.0, TM])
    for s in (-1, 1):
        g.curve((s * C_G * tt * 100, tt * 1e3), color="ink", width=style.VECTOR)
        g.point(s * D3, T * 1e3, r=2.2, color="accent")
    b.path([g(-XE, 0.3), g(XE, 0.3)], color="muted", width=style.CTRL, dash="dashed")
    b.label(g(C_G * 0.12e-3 * 100, 0.12), "x = ct", pos="right", size="small", gap=4)
    b.label(g(-C_G * 0.12e-3 * 100, 0.12), "x = -ct", pos="left", size="small", gap=4)
    b.caption = "the paths of the peaks"

"""F4, Chapter 6, fig:pde-xt. Spreading and travel in the plane of x and t.

(a) The hot spot on the copper rod of fig:pde-profiles (D = 1.16e-4 m^2/s, sigma0 = 2.0 mm), t from 0 to 1 s upwards
and x in mm across: the band |x| < 2 sigma(t) (light accent) and |x| < sigma(t) (darker), sigma = sqrt(4 + 232 t) mm,
so 15.4 mm at 1 s (asserted). Its edges are parabolas on their side: the band widens as sqrt(t) and slows.
(b) The bump on the guitar string of fig:pde-dalembert (c = 427.20 m/s, sigma = 1.5 cm), t from 0 to 0.6 ms and x in
cm: the bands |x -+ ct| < 2 sigma and < sigma around the lines x = +-ct, of fixed width.
"""

import numpy as np
from _f4_06 import C_G, D_CU, S0_CU

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 1, 201)
SIG = np.sqrt((S0_CU * 1e3) ** 2 + 2 * D_CU * 1e6 * T)
assert round(float(SIG[-1]), 1) == 15.4
TS = np.linspace(0, 0.6, 61)
S = 1.5
RUN = C_G * TS * 1e-3 * 100
assert round(float(RUN[-1]), 1) == 25.6


def band(lo, hi, t):
    return np.concatenate([np.stack([lo, t], 1), np.stack([hi[::-1], t[::-1]], 1)])


ALT = ("(a) Time upwards from 0 to 1 s, position across in millimetres. A shaded band about the middle, narrow at the "
       "bottom, widens quickly at first and then more and more slowly, to about plus and minus 15 mm for one width and "
       "30 mm for two widths at 1 s. (b) Time upwards from 0 to 0.6 ms, position across in centimetres. Two shaded "
       "bands of fixed width start together at the middle and run apart along straight lines to plus and minus 26 cm.")


@figure("f4-06-xt", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def xt(a, b):
    f = ph.Frame(a, (-40, 40), (0, 1), box=(0, 0, 2.0, 1.5))
    for k, m in ((0.82, 2), (0.45, 1)):
        a.region([f(x, t) for x, t in band(-m * SIG, m * SIG, T)], color="accent", k=k)
    f.axes("x", "t", "mm", "s", xticks=[-40, -20, 0, 20, 40], yticks=[0, 0.5, 1], grid=False, yat=-40)
    a.label(f(SIG[-1] / 2, 0.92), "\\sigma", pos="center", size="small")
    a.label(f(1.5 * SIG[-1], 0.92), "2\\sigma", pos="center", size="small")
    a.caption = "heat on the copper rod"

    g = ph.Frame(b, (-32.4, 32.4), (0, 0.6), box=(0, 0, 2.0, 1.5))
    for k, m in ((0.82, 2), (0.45, 1)):
        for s in (-1, 1):
            b.region([g(x, t) for x, t in band(s * RUN - m * S, s * RUN + m * S, TS)], color="accent", k=k)
    g.axes("x", "t", "cm", "ms", xticks=[-30, 0, 30], yticks=[0, 0.3, 0.6], grid=False, yat=-32.4)
    r = C_G * 0.15e-3 * 100 + 2 * S
    b.label(g(r, 0.15), "x = ct", pos="right", size="small", gap=3)
    b.label(g(-r, 0.15), "x = -ct", pos="left", size="small", gap=3)
    b.caption = "a bump on the guitar string"

"""F4, Chapter 4, fig:dlt-square-push. The answer to a steady push of fixed length, ex:dlt-square-push.

The mode of ex:dlt-kick-ring (m = 0.10 kg, f0 = 880 Hz, Q = 50) feels F0 = 1.0 N from t = 0 to t = T. The motion is
x = F0 [s(t) - s(t - T)], with s the answer to a unit step. F0/k = 0.32710 um (asserted). (a) T = pi/omega_d =
0.568 ms, half a period: the ring left has the amplitude 0.6441 um (asserted, from the complex amplitude and from the
largest |x| after the push). (b) T = 2 pi/omega_d = 1.136 ms: the ring left is 0.01992 um (asserted). x in um (accent)
against t in ms from -0.2 to 3.0; the push is shaded and the centre F0/k is dashed while the force acts.
"""

import cmath
import math

import numpy as np
from _f4_04b import GAMMA, M, Q, W0, WD, step_resp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F0 = 1.0
XC = F0 / (M * W0 * W0)
assert round(XC * 1e6, 5) == 0.32710
T = np.linspace(-0.2e-3, 3.0e-3, 2401)
CASES = []
for tp, want in ((math.pi / WD, 0.6441), (2 * math.pi / WD, 0.01992)):
    amp = XC * math.sqrt(1 + (GAMMA / WD) ** 2) * abs(cmath.exp((-GAMMA + 1j * WD) * tp) - 1)
    assert round(amp * 1e6, len(str(want)) - 2) == want
    x = F0 * (step_resp(T, M, W0, Q) - step_resp(T - tp, M, W0, Q))
    assert abs(abs(x[T > tp]).max() - amp) < 0.03 * amp
    CASES.append((tp, x))
assert [round(c[0] * 1e3, 3) for c in CASES] == [0.568, 1.136]

ALT = ("Two graphs of the displacement in micrometres against time in milliseconds from minus 0.2 to 3. A shaded "
       "band marks the push. (a) The push lasts 0.57 milliseconds: the mass rises to about 0.64 and then keeps "
       "swinging between plus and minus 0.64. (b) The push lasts 1.14 milliseconds: the mass swings up and back "
       "to zero once during the push and then stays almost still. A dashed line at 0.33 marks the centre of the "
       "swing while the force acts.")


def panel(c, tp, x, cap):
    f = ph.Frame(c, (-0.2, 3.0), (-0.75, 0.75), box=(0, 0, 2.3, 1.6))
    f.axes("t", "x", "ms", "\\mu m", xticks=[0, 1, 2, 3], yticks=[-0.6, -0.3, 0, 0.3, 0.6], grid=False, xat=-0.75)
    c.region([tuple(f(0, -0.75)), tuple(f(tp * 1e3, -0.75)), tuple(f(tp * 1e3, 0.75)), tuple(f(0, 0.75))],
             color="muted", k=0.85)
    c.path([f(-0.2, 0.0), f(3.0, 0.0)], color="muted", width=style.GRID)
    c.path([f(0, XC * 1e6), f(tp * 1e3, XC * 1e6)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, x * 1e6), color="accent", width=style.CURVE)
    c.caption = cap


@figure("f4-04-square-push", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def square_push(a, b):
    panel(a, CASES[0][0], CASES[0][1], "half a period")
    panel(b, CASES[1][0], CASES[1][1], "a whole period")

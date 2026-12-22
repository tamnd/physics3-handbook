"""F4, Chapter 4, fig:dlt-kicks. Kicks add: the sum of the rings of three equal kicks.

An oscillator with Q = 10 gets three equal kicks at t = 0, T0 and 2.5 T0, T0 = 2 pi/omega_0. Each starts the ring
exp(-gamma (t - t_k)) sin(omega_d (t - t_k)) in units of J/(m omega_d). (a) The kicks (arrows) and the three rings
(series1 to series3, with SERIES_DASH), against t/T0 from -0.2 to 4. (b) Their sum (ink). Its largest size is 0.926
before the second kick and 1.601 between the second and the third; the ring left by the third kick has the amplitude
|sum_k exp((gamma - i omega_d) t_k)| exp(-2.5 gamma T0) = 0.082 at that moment (all asserted). In the moving figure
the reader places the kicks.
"""

import cmath
import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q = 10.0
G = 1 / (2 * Q)
WD = math.sqrt(1 - G * G)
T0 = 2 * math.pi
KICKS = (0.0, 1.0, 2.5)
X = np.linspace(-0.2, 4.0, 2101)


def one(x, k):
    u = np.clip((x - k) * T0, 0, None)
    return np.where(x > k, np.exp(-G * u) * np.sin(WD * u), 0.0)


RINGS = [one(X, k) for k in KICKS]
SUM = sum(RINGS)
assert round(float(abs(SUM[(X > 0) & (X < 1)]).max()), 3) == 0.926
assert round(float(abs(SUM[(X > 1) & (X < 2.5)]).max()), 3) == 1.601
C = sum(cmath.exp((G - 1j * WD) * k * T0) for k in KICKS)
assert round(abs(C) * math.exp(-G * 2.5 * T0), 3) == 0.082

ALT = ("(a) Three arrows standing on the time axis at 0, 1 and 2.5 periods, and from each a damped wave that starts "
       "at its arrow, in three styles. (b) Their sum: a wave that swings to about 0.9 in the first period, grows to "
       "about 1.6 after the second kick, and almost stops after the third kick, which comes against the motion.")


@figure("f4-04-kicks", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def kicks(a, b):
    f = ph.Frame(a, (-0.2, 4.0), (-1.2, 1.2), box=(0, 0, 2.3, 1.6))
    f.axes("t/T_0", "x", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1], grid=False, xat=-1.2)
    g = ph.Frame(b, (-0.2, 4.0), (-1.8, 1.8), box=(0, 0, 2.3, 1.6))
    g.axes("t/T_0", "x", xticks=[0, 1, 2, 3, 4], yticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5],
           yticklabels=["", "-1", "", "0", "", "1", ""], grid=False, xat=-1.8)
    for c, fr in ((a, f), (b, g)):
        c.path([fr(-0.2, 0.0), fr(4.0, 0.0)], color="muted", width=style.GRID)
    for i, (k, r) in enumerate(zip(KICKS, RINGS, strict=True)):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        a.arrow(f(k, 0.0), f(k, 1.1), color=col, width=style.CURVE)
        f.curve((X, r), color=col, width=style.VECTOR, dash=dash)
        b.arrow(g(k, 0.0), g(k, 0.6), color=col, width=style.VECTOR)
    g.curve((X, SUM), color="ink", width=style.CURVE)
    a.caption = "three kicks and their rings"
    b.caption = "the sum of the rings"

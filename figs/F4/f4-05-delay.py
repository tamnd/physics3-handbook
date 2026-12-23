"""F4, Chapter 5, fig:lpl-delay. A delay in time, and a square pulse as the difference of two steps.

(a) The signal f(t) = t e^(1 - t), which peaks at 1 when t = 1 (ink), and the same signal delayed by d = 2,
f(t - 2) Theta(t - 2) (accent), on 0 <= t <= 7. (b) The step switched on at t = 1 (ink, solid), minus the step
switched on at t = 3 (ink, dashed, at -1 from t = 3) and their sum, the pulse of height 1 from t = 1 to t = 3 (accent).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 7, 561)
F = T * np.exp(1 - T)
D = 2.0
FD = np.where(T > D, (T - D) * np.exp(1 - (T - D)), 0.0)
assert abs(F.max() - 1) < 1e-4 and abs(FD.max() - 1) < 1e-4 and abs(T[np.argmax(FD)] - 3) < 0.02
S1 = np.where(T >= 1, 1.0, 0.0)
S2 = np.where(T >= 3, -1.0, 0.0)
PULSE = S1 + S2
assert PULSE[np.searchsorted(T, 2)] == 1 and PULSE[-1] == 0

ALT = ("(a) A graph of two humps against time. A solid hump rises from 0, peaks at 1 when t is 1 and decays. A "
       "coloured copy of it is shifted right by d equals 2 and peaks when t is 3. (b) A coloured square pulse of "
       "height 1 runs from t equals 1 to 3. A solid step rises to 1 at t equals 1, and a dashed step falls to "
       "minus 1 at t equals 3.")


@figure("f4-05-delay", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def delay(a, b):
    f = ph.Frame(a, (0, 7), (0, 1.3), box=(0, 0, 2.2, 1.4))
    f.axes("t", "", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 1], grid=False)
    f.curve((T, F), color="ink", width=style.VECTOR)
    f.curve((T, FD), color="accent", width=style.CURVE)
    a.label(f(1.0, 1.0), "f(t)", pos="above", size="small")
    a.label(f(3.6, 0.95), "f(t - d)", pos="right", size="small", color="accent")
    a.caption = "a delay by $d = 2$"

    g = ph.Frame(b, (0, 5), (-1.3, 1.3), box=(0, 0, 2.2, 1.4))
    g.axes("t", "", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1], grid=False, xat=-1.3)
    b.path([g(0, 0), g(5, 0)], color="light", width=style.GRID)
    g.curve((T[T <= 5], S1[T <= 5]), color="ink", width=style.VECTOR)
    g.curve((T[T <= 5], S2[T <= 5]), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((T[T <= 5], PULSE[T <= 5]), color="accent", width=style.CURVE)
    b.label(g(4.0, 1.0), "\\Theta(t - 1)", pos="above", size="small")
    b.label(g(4.0, -1.0), "-\\Theta(t - 3)", pos="above", size="small")
    b.caption = "a pulse from two steps"

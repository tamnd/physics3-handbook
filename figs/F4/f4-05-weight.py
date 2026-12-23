"""F4, Chapter 5, fig:lpl-weight. The transform as an area under the weight e^(-st).

(a) f(t) = sin t (ink, dashed), the weight e^(-st) for s = 0.5 (ink, dotted) and their product e^(-st) sin t
(accent), with the area under the product shaded, from t = 0 to 14: the area is F(0.5) = 1/(1 + 0.25) = 0.8 (asserted
by the trapezoid rule, less the tail beyond t = 14, below 1e-3). (b) F(s) = 1/(1 + s^2) for 0 <= s <= 4 (accent),
with the dot at s = 0.5, F = 0.8.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S0 = 0.5
T = np.linspace(0, 14, 1401)
W = np.exp(-S0 * T)
G = W * np.sin(T)
AREA = float(np.sum((G[1:] + G[:-1]) / 2 * np.diff(T)))
assert abs(AREA - 0.8) < 1e-3
SS = np.linspace(0, 4, 401)
FS = 1 / (1 + SS * SS)

ALT = ("(a) Three curves against time from 0 to 14: a dashed sine wave between minus 1 and 1, a dotted curve that "
       "falls from 1 towards 0, and a coloured product of the two, a sine whose swings shrink, with the area under it "
       "shaded; the first hump is much larger than the later dips. (b) A coloured curve that falls from 1 at s equals "
       "0 towards 0 at s equals 4, with a dot at s equals 0.5 and height 0.8.")


@figure("f4-05-weight", size=(FULL, 1.9), panels=2, ratios=(1.5, 1.0), share=False, alt=ALT)
def weight(a, b):
    f = ph.Frame(a, (0, 14), (-1.1, 1.1), box=(0, 0, 3.0, 1.6))
    f.axes("t", "", "", "", xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    a.path([f(0, 0), f(14, 0)], color="light", width=style.GRID)
    pts = f.pts(T, G)
    a.region(np.vstack([f.pts([0], [0]), pts, f.pts([14], [0])]), color="accent", k=0.8)
    f.curve((T, np.sin(T)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, W), color="ink", width=style.VECTOR, dash="dotted")
    f.curve((T, G), color="accent", width=style.CURVE)
    a.label(f(7.85, 1.0), "\\sin t", pos="above", size="small")
    a.label(f(5.6, 0.12), "e^{-st}", pos="above", size="small")
    a.label(f(1.6, -0.38), "e^{-st}\\sin t", pos="center", color="accent", size="small")
    a.caption = "the weighted signal, $s = 0.5$"

    g = ph.Frame(b, (0, 4), (0, 1.1), box=(0, 0, 1.8, 1.6))
    g.axes("s", "F(s)", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1], grid=False)
    g.curve((SS, FS), color="accent", width=style.CURVE)
    g.point(S0, 0.8, r=1.8)
    b.label(g(S0, 0.8), "0.8", pos="right", size="small", gap=4)
    b.caption = "the transform"

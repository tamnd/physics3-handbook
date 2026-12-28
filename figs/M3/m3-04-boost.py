"""M3, Chapter 4, fig:noe-boost. The carts of @ex:noe-boost: 1.0 kg and 3.0 kg on an air track, joined by a spring
of 12 N/m at its natural length of 0.50 m, started at x = 0 and 0.50 m with 0.40 m/s and -0.20 m/s. Their places
for 3 s (grey) swing at 4.0 rad/s; the centre of mass (ink) moves on the line X = 0.375 m - (0.05 m/s) t."""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

M1, M2, K, L0 = 1.0, 3.0, 12.0, 0.50
M = M1 + M2
W = np.sqrt(K * M / (M1 * M2))
P = M1 * 0.40 + M2 * (-0.20)
T = np.linspace(0.0, 3.0, 600)
X = (M2 * L0 + P * T) / M
U = L0 + (-0.60 / W) * np.sin(W * T)          # the length of the spring
X1, X2 = X - M2 / M * U, X + M1 / M * U
assert abs(W - 4.0) < 1e-12 and abs(P + 0.20) < 1e-12
assert abs(X1[0]) < 1e-12 and abs(X2[0] - 0.50) < 1e-12
assert abs((X1[1] - X1[0]) / (T[1] - T[0]) - 0.40) < 1e-3
assert abs(np.interp(2.0, T, X) - 0.275) < 1e-9
ALT = ("A graph of place along the track against time, from 0 to 3 seconds. Cart 1 starts at 0 and cart 2 at 0.5 "
       "metres; both wiggle, cart 1 widely and cart 2 a little. Between them the centre of mass is a straight black "
       "line that falls slowly from 0.375 metres.")


@figure("m3-04-boost", size=(3.6, 2.4), alt=ALT)
def boost(a):
    f = ph.Frame(a, (0, 3.0), (-0.3, 0.8), box=(0, 0, 3.0, 2.0))
    f.axes("t", "x", xunit="s", yunit="m", xticks=[0, 1, 2, 3], yticks=[-0.2, 0, 0.2, 0.4, 0.6, 0.8], xat=-0.3)
    f.curve((T, X1), color="muted", width=style.VECTOR)
    f.curve((T, X2), color="muted", width=style.VECTOR)
    f.curve((T, X), color="series1", width=style.VECTOR)
    a.label(f(2.2, X2[440]), "cart 2", pos="above", gap=3, color="mutedtext")
    a.label(f(1.15, -0.3), "cart 1", pos="above", gap=2, color="mutedtext")
    a.label(f(1.0, X[200]), "centre of mass", pos="above", gap=3, color="series1")

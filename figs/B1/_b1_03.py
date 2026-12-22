"""B1, Chapter 3: the model tennis ball that the figures of Section 2 share (example ex:bnc-tennis-contact).

A load of 8.165 kg squeezes the ball by 0.65 cm between two plates, so one contact flattens 0.325 cm and has the
stiffness k = F / 0.00325 m. The ball has m = 57.7 g and e = 0.75, and it falls from 2.54 m. In the spring and damper
model x(t) = (v / w_d) exp(-gamma t / 2) sin(w_d t), with gamma / w_d = -2 ln(e) / pi, and the force of the floor is
F = k x + b dx/dt with b = m gamma. g is the value of constants.yaml, 9.81 m/s^2.
"""

from __future__ import annotations

import math

import numpy as np

G = 9.81
M = 0.0577                       # kg
E = 0.75
F_LOAD = 8.165 * G               # N
K = F_LOAD / 0.00325             # N/m, one contact
W0 = math.sqrt(K / M)
RATIO = -2 * math.log(E) / math.pi          # gamma / w_d
WD = W0 / math.sqrt(1 + RATIO ** 2 / 4)
GAMMA = RATIO * WD
B = M * GAMMA                    # N s/m
TC = math.pi / WD
V = math.sqrt(2 * G * 2.54)


def motion(t, damped: bool = True):
    """The squash x (m), its rate dx/dt (m/s) and the force of the floor F (N) at the times t (s)."""
    t = np.asarray(t, float)
    if damped:
        g, w = GAMMA, WD
    else:
        g, w = 0.0, W0
    x = V / w * np.exp(-g * t / 2) * np.sin(w * t)
    xd = V * np.exp(-g * t / 2) * (np.cos(w * t) - g / (2 * w) * np.sin(w * t))
    return x, xd, K * x + (B if damped else 0.0) * xd


T = np.linspace(0, TC, 2001)
X, XD, F = motion(T)
I_PEAK = int(np.argmax(F))
F_PEAK, X_AT_PEAK = float(F[I_PEAK]), float(X[I_PEAK])
KE = 0.5 * M * V ** 2
LOSS = (1 - E ** 2) * KE

assert abs(F_LOAD - 80.10) < 0.005 and abs(K - 24.6e3) < 50 and abs(W0 - 653.6) < 0.05
assert abs(RATIO - 0.1831) < 5e-5 and abs(WD - 650.8) < 0.05 and abs(1000 * TC - 4.83) < 0.005
assert abs(GAMMA - 119.2) < 0.05 and abs(V - 7.06) < 0.005 and abs(B * V - 48.6) < 0.05
X_MAX = float(X.max())
assert abs(F_PEAK - 236) < 0.5 and abs(1000 * X_AT_PEAK - 9.3) < 0.05 and abs(1000 * X_MAX - 9.4) < 0.05
assert abs(-XD[-1] / V - E) < 1e-9                                         # the ball leaves at e v
assert abs(KE - 1.438) < 5e-4 and abs(LOSS - 0.629) < 5e-4 and abs(1 - E ** 2 - 0.4375) < 1e-12
assert abs(M * (1 + E) * V / TC - 148) < 0.5 and abs(F_PEAK / (M * G) - 420) < 5

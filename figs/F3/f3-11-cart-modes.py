"""F3, Chapter 11, fig:eig-cart-modes. The two modes of the carts of ex:eig-carts, and start C.

Carts of m = 0.50 kg and springs of k = 20 N/m: omega1 = sqrt(k/m) = 6.32 rad/s (1.01 Hz) with the shape (1, 1), and
omega2 = sqrt(3k/m) = 10.95 rad/s (1.74 Hz) with the shape (1, -1) (asserted against the eigenvalues of M^-1 K).
(a) The shapes as arrows on two carts: equal and to the right in mode 1, opposite in mode 2. (b) Start C, x(0) = (1, 0)
cm from rest, by @eq:eig-start-c: x1 = (cos omega1 t + cos omega2 t)/2 (ink) and x2 = (cos omega1 t - cos omega2 t)/2
(accent), in centimetres over 5 s. The program checks this sum against a step-by-step solution of M x'' = -K x
(velocity Verlet, step 0.1 ms; the two agree within 1e-4 cm, asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K = 0.50, 20.0
KM = np.array([[2 * K, -K], [-K, 2 * K]])
LAM, VEC = np.linalg.eigh(KM / M)
W1, W2 = np.sqrt(LAM)
assert round(W1, 2) == 6.32 and round(W2, 2) == 10.95
assert round(W1 / (2 * math.pi), 2) == 1.01 and round(W2 / (2 * math.pi), 2) == 1.74
assert np.allclose(np.abs(VEC[:, 0]), (1 / math.sqrt(2),) * 2) and VEC[0, 0] * VEC[1, 0] > 0
assert VEC[0, 1] * VEC[1, 1] < 0

TS = np.linspace(0, 5, 1001)
X1 = (np.cos(W1 * TS) + np.cos(W2 * TS)) / 2
X2 = (np.cos(W1 * TS) - np.cos(W2 * TS)) / 2

x, v, dt = np.array([1.0, 0.0]), np.zeros(2), 1e-4
acc = -KM @ x / M
num = [x.copy()]
for step in range(1, 50001):
    v = v + 0.5 * dt * acc
    x = x + dt * v
    acc = -KM @ x / M
    v = v + 0.5 * dt * acc
    if step % 250 == 0:
        num.append(x.copy())
num = np.array(num)
assert len(num) == 201 and np.abs(num - np.stack([X1[::5], X2[::5]], axis=1)).max() < 1e-4

ALT = ("Two panels. (a) Two rows of two carts. In mode 1, at 1.01 hertz, equal arrows on both carts point to the "
       "right. In mode 2, at 1.74 hertz, the arrow on the left cart points right and the one on the right cart "
       "points left. (b) A graph of the shifts of the two carts in centimetres over 5 seconds after start C. The left "
       "cart, in ink, starts at 1 and the right cart, in the accent, at 0; each swings with a size that grows and "
       "shrinks, and neither repeats a single sine.")


def row(c, y, shape, text, freq):
    W, H, R = 1.0, 0.42, 0.09
    ph.ground(c, -0.2, 3.2, y)
    for i, x in enumerate((0.7, 2.3)):
        ph.cart(c, (x, y), w=W, h=H, r=R, color="muted")
        top = y + 1.5 * R + H + 0.16
        c.arrow((x, top), (x + 0.55 * shape[i], top), color="accent", width=style.CURVE)
    c.text((1.5, y + 1.15), text, pos="center")
    c.label((1.5, y - 0.12), rf"{freq:.2f}\,\mathrm{{Hz}}", pos="below", gap=2)


@figure("f3-11-cart-modes", size=(FULL, 2.6), panels=2, ratios=(0.75, 1.25), share=False, alt=ALT)
def cart_modes(a, b):
    row(a, 1.9, (1, 1), "mode 1", W1 / (2 * math.pi))
    row(a, 0.0, (1, -1), "mode 2", W2 / (2 * math.pi))
    a.caption = "the two shapes"

    f = ph.Frame(b, (0, 5), (-1, 1), box=(0, 0, 4.6, 2.6))
    f.axes("t", "x", "s", "cm", xticks=[0, 1, 2, 3, 4, 5], yticks=[-1, -0.5, 0, 0.5, 1], over=0.25, xat=-1)
    b.path([f(0, 0), f(5, 0)], color="muted", width=style.CONSTR)
    f.curve((TS, X1), color="ink", width=style.VECTOR)
    f.curve((TS, X2), color="accent", width=style.CURVE)
    b.label(f(4.0, 1.0), "x_1", pos="left", gap=5)
    b.label(f(2.0, 1.0), "x_2", pos="right", color="accent", gap=5)
    b.caption = "start C"

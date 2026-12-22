"""F3, Chapter 11, fig:eig-opening. The tower of rulers: a mess at the top, and the three modes behind it.

The model of @eq:eig-tower: three floors of m = 0.200 kg on storeys of k = 800 N/m, so that
K = k [[2, -1, 0], [-1, 2, -1], [0, -1, 1]] and M = m I. The eigenvalues of K/k are 0.198, 1.555 and 3.247, and the
frequencies sqrt(lambda k/m)/(2 pi) are 4.48, 12.55 and 18.14 Hz (asserted; the caption and the labels give them
like this). The shapes, scaled so that the largest entry is 1, are (0.445, 0.802, 1), (-1, -0.445, 0.802) and
(0.802, -1, 0.445) (asserted).

(a) The shift of the top floor x3(t) in millimetres over 1 s after the base floor is pushed 10 mm and let go, the
others at rest: x(t) = sum of c_i a_i cos(omega_i t), with c_i = a_i . x(0) / (a_i . a_i). At t = 0 the top is at 0
(asserted). (b) The three mode shapes, each drawn as a bent tower: the floors at heights 1, 2 and 3 shifted by the
entries of the shape, with the rest line dashed, and the frequency under each.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

M_FLOOR, K_STOREY = 0.200, 800.0
KM = np.array([[2.0, -1.0, 0.0], [-1.0, 2.0, -1.0], [0.0, -1.0, 1.0]])
LAM, VEC = np.linalg.eigh(KM)
OMEGA = np.sqrt(LAM * K_STOREY / M_FLOOR)
FREQ = OMEGA / (2 * np.pi)
SHAPES = []
for i in range(3):
    SHAPES.append(VEC[:, i] / np.abs(VEC[:, i]).max())
SHAPES[0] = SHAPES[0] * np.sign(SHAPES[0][2])
SHAPES[1] = SHAPES[1] * -np.sign(SHAPES[1][0])
SHAPES[2] = SHAPES[2] * np.sign(SHAPES[2][0])
assert np.allclose(np.round(LAM, 3), (0.198, 1.555, 3.247))
assert np.allclose(np.round(FREQ, 2), (4.48, 12.55, 18.14))
assert np.allclose(np.round(SHAPES[0], 3), (0.445, 0.802, 1.0))
assert np.allclose(np.round(SHAPES[1], 3), (-1.0, -0.445, 0.802))
assert np.allclose(np.round(SHAPES[2], 3), (0.802, -1.0, 0.445))

X0 = np.array([10.0, 0.0, 0.0])                    # mm: the base floor pushed and let go
COEF = [float(a @ X0 / (a @ a)) for a in SHAPES]


def top(t):
    return sum(COEF[i] * SHAPES[i][2] * np.cos(OMEGA[i] * t) for i in range(3))


assert abs(top(0.0)) < 1e-9
TS = np.linspace(0, 1, 1601)
XS = top(TS)
assert 6.0 < np.abs(XS).max() < 9.0

ALT = ("Two panels. (a) A graph of the shift of the top floor in millimetres against the time from 0 to 1 second "
       "after the lowest floor is pushed 10 millimetres and let go. The curve wiggles up and down with no single "
       "period, between about minus 8 and plus 8 millimetres. (b) Three bent towers side by side, the three modes. "
       "In mode 1, at 4.48 hertz, all three floors lean the same way, the top most. In mode 2, at 12.55 hertz, the "
       "two lower floors lean one way and the top floor the other. In mode 3, at 18.14 hertz, the floors lean one "
       "way, the other way and back again.")


@figure("f3-11-opening", size=(FULL, 2.6), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (0, 1), (-9, 9), box=(0, 0, 4.4, 3.0))
    f.axes("t", "x_3", "s", "mm", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-8, -4, 0, 4, 8], over=0.25, xat=-9)
    a.path([f(0, 0), f(1, 0)], color="muted", width=style.CONSTR)
    f.curve((TS, XS), color="accent", width=style.CURVE)
    a.caption = "the top floor after a push"

    H, S, GAP = 0.9, 0.42, 1.55
    for i in range(3):
        x0 = i * GAP
        ph.ground(b, x0 - 0.5, x0 + 0.5, 0.0)
        b.path([(x0, 0), (x0, 3 * H)], color="muted", width=style.CONSTR, dash="dashed")
        pts = [(x0, 0.0)] + [(x0 + S * SHAPES[i][j], (j + 1) * H) for j in range(3)]
        b.path(pts, color="accent", width=style.CURVE)
        for j in range(3):
            p = pts[j + 1]
            b.polygon([(p[0] - 0.2, p[1] - 0.07), (p[0] + 0.2, p[1] - 0.07), (p[0] + 0.2, p[1] + 0.07),
                       (p[0] - 0.2, p[1] + 0.07)], fill=tint("muted", 0.8), color="ink", width=style.CTRL)
        b.label((x0, -0.15), rf"{FREQ[i]:.2f}\,\mathrm{{Hz}}", pos="below", gap=2)
        b.text((x0, 3 * H + 0.15), f"mode {i + 1}", pos="above", gap=2)
    b.caption = "the three modes"

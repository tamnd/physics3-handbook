"""E1, Chapter 6, fig:cur-drift-volume. The carriers that cross the end S in a time dt.

A wire of cross-section area A. All the carriers move at the drift speed v_d, so in a time dt each moves v_d dt.
The carriers that cross S in dt are those in the cylinder of length v_d dt behind S: n A v_d dt of them, each with
charge q. So dq = n q A v_d dt and I = n q A v_d. The carriers are drawn positive and moving right; for electrons
both the motion and q change sign, and I is the same.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

ALT = ("A wire drawn as a cylinder seen from the side, with the cross section A at its right end S drawn as an "
       "ellipse. A shaded part of the cylinder, of length v_d dt, lies just behind S. Positive carriers inside it "
       "have short arrows to the right. A dimension line marks the length v_d dt, and a note says that the number "
       "of carriers in the shaded part is n A v_d dt.")


@figure("e1-06-drift-volume", size=(FULL, 1.6), alt=ALT)
def volume(c):
    h, e = 0.45, 0.13
    t = np.linspace(0, 2 * np.pi, 100)
    x0, xs, x1 = 0.0, 3.4, 4.2
    xb = xs - 1.4
    c.region([(xb, -h), (xs, -h), (xs, h), (xb, h)], color="accent", k=0.8)
    c.path([(x0, h), (x1, h)], color="ink", width=style.VECTOR)
    c.path([(x0, -h), (x1, -h)], color="ink", width=style.VECTOR)
    half = t[(t > np.pi / 2) & (t < 3 * np.pi / 2)]
    c.path(np.stack([x0 + e * np.cos(half), h * np.sin(half)], axis=1), color="ink", width=style.VECTOR)
    for x, col, w in ((xb, "muted", style.CTRL), (xs, "accent", style.VECTOR)):
        c.path(np.stack([x + e * np.cos(t), h * np.sin(t)], axis=1), color=col, width=w)
    c.label((xs, h), "S", pos="above right")
    c.label((xs + e, 0), "A", pos="right", gap=4)
    rng = np.random.default_rng(5)
    for k in range(27):
        row = k % 3
        x = 0.3 + 0.33 * (k // 3) + 0.16 * (row == 1) + rng.uniform(-0.04, 0.04)
        y = (row - 1) * 0.26 + rng.uniform(-0.03, 0.03)
        col = "accent" if xb < x < xs else "ink"
        c.circle((x, y), 0.05, color=col, width=style.CTRL, fill="white")
        c.arrow((x + 0.06, y), (x + 0.24, y), color=col, width=style.CTRL)
    c.arrow((xb, -h - 0.3), (xs, -h - 0.3), color="ink", width=style.CTRL, both=True,
            label=r"v_\mathrm{d}\,\mathrm{d}t", pos="below", at=0.5)
    c.helper((xb, -h), (xb, -h - 0.35))
    c.helper((xs, -h), (xs, -h - 0.35))
    c.label(((xb + xs) / 2, h + 0.1), r"n A v_\mathrm{d}\,\mathrm{d}t \text{ carriers}", pos="above", color="accent")

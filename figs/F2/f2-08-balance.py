"""F2, Chapter 8, fig:cmb-balance. The weighted mean as a balance (ex:cmb-three, _f2_08).

A light rod with ticks from 9.76 to 9.83 m/s^2 (the numbers on a scale below). Three square blocks sit on it at the
three values of g, X3, each with an area in proportion to its share SHARE3 of the total weight. The pivot, a filled
triangle, stands under the rod at the weighted mean WM3; a hollow triangle stands at the plain mean PM3. The asserts
check the printed numbers and that the blocks do not overlap.
"""

import math

from _f2_08 import PM3, SHARE3, WM3, X3

from phb.figlib import figure, style, tint

LABS = [f"{x:.4f}" for x in X3] + [f"{100 * s:.1f}" for s in SHARE3] + [f"{WM3:.4f}", f"{PM3:.4f}"]
assert LABS == ["9.8085", "9.8160", "9.7790", "22.2", "71.0", "6.8", "9.8118", "9.8012"]
X0, X1 = 9.76, 9.83
K = 60.0                                         # drawing units per m/s^2
S = 0.62                                         # the side of a block that has all the weight
SIDE = [S * math.sqrt(s) for s in SHARE3]
assert (X3[1] - X3[0]) * K > (SIDE[0] + SIDE[1]) / 2 and (X3[0] - X3[2]) * K > (SIDE[0] + SIDE[2]) / 2
NAMES = (r"\text{phone pendulum}", r"\text{classmate}", r"\text{phone at rest}")

ALT = ("A balance. A thin horizontal rod with ticks every 0.01 m/s^2; a scale below gives the numbers 9.76 to 9.83. "
       "Three square blocks sit on the rod: a small one at 9.7790 labelled phone at rest, 6.8 percent; a middle one at "
       "9.8085 labelled phone pendulum, 22.2 percent; and the largest at 9.8160 labelled classmate, 71.0 percent. A "
       "filled triangle under the rod at 9.8118 is labelled weighted mean, and a hollow triangle at 9.8012 is "
       "labelled plain mean.")


def X(g):
    return (g - X0) * K


@figure("f2-08-balance", size=(4.7, 2.4), alt=ALT)
def balance(c):
    t = 0.06                                     # the thickness of the rod
    c.polygon([(X(X0) - 0.1, 0), (X(X1) + 0.1, 0), (X(X1) + 0.1, t), (X(X0) - 0.1, t)], color="ink",
              width=style.CTRL, fill=tint("muted", 0.6))
    for k in range(8):
        x = X(X0 + 0.01 * k)
        c.segment((x, 0), (x, t), color="ink", width=style.AXIS)
    # the blocks, their shares and their names
    tops = []
    for g, s, side in zip(X3, SHARE3, SIDE, strict=True):
        x = X(g)
        c.polygon([(x - side / 2, t), (x + side / 2, t), (x + side / 2, t + side), (x - side / 2, t + side)],
                  color="accent", width=style.CTRL, fill=tint("accent", 0.7))
        tops.append(t + side)
    for i, (g, s) in enumerate(zip(X3, SHARE3, strict=True)):
        hy = max(tops) + 0.35 + (0.3 if i == 0 else 0.0)
        hx = X(g) + (-0.55 if i == 0 else 0.0)
        c.segment((X(g), tops[i]), (hx, hy - 0.04), color="muted", width=style.CONSTR)
        c.label((hx, hy), NAMES[i] + rf",\ {100 * s:.1f}\%", pos="above", gap=1)
    # the pivot at the weighted mean and the hollow triangle at the plain mean
    h, w = 0.32, 0.2
    c.polygon([(X(WM3), 0), (X(WM3) - w / 2, -h), (X(WM3) + w / 2, -h)], color="ink", width=style.CTRL, fill="ink")
    c.label((X(WM3) + w / 2, -h / 2), rf"\text{{weighted mean}}\ {WM3:.4f}", pos="right", gap=3)
    c.polygon([(X(PM3), 0), (X(PM3) - w / 2, -h), (X(PM3) + w / 2, -h)], color="ink", width=style.CTRL)
    c.label((X(PM3) - w / 2, -h / 2), rf"\text{{plain mean}}\ {PM3:.4f}", pos="left", gap=3)
    # the scale
    y = -h - 0.25
    c.path([(X(X0) - 0.1, y), (X(X1) + 0.25, y)], color="ink", width=style.AXIS, arrow="->")
    for k in range(8):
        g = X0 + 0.01 * k
        c.tick((X(g), y), (0, 1))
        c.label((X(g), y), f"{g:.2f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(X1) + 0.25, y), r"g\;(\mathrm{m/s^2})", pos="right", gap=3)

"""F2, Chapter 11, fig:mcp-sorted. The sorted outputs of the intensity ratio near the two ends (sec:mcp-coverage).

The 10^5 sorted ratios y_(r) of intensity() against their place r/M, in two panels: (a) r/M from 0 to 0.04, (b) r/M
from 0.94 to 1, cut at the top of the plot. Dashed lines mark the places r/M = 0.025 and 0.975 of the symmetric
interval and solid lines those of the shortest interval, each from the x axis up to the curve and across to the y
axis, where the value stands. The asserts check the places and values of the caption.
"""

import numpy as np

from _f2_11 import intensity

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = intensity()
M, Q, R = S["M"], S["q"], S["r"]
YS = S["sorted"]
J = next(j for j in range(M - Q) if YS[j] == S["short"][0] and YS[j + Q] == S["short"][1])
PLACES = {"sym": (R / M, (R + Q) / M), "short": ((J + 1) / M, (J + 1 + Q) / M)}
assert (M, Q, R) == (10 ** 5, 95000, 2500) and YS[R - 1] == S["sym"][0] and YS[R + Q - 1] == S["sym"][1]
assert PLACES["sym"] == (0.025, 0.975) and (f"{PLACES['short'][0]:.5f}", f"{PLACES['short'][1]:.5f}") == (
    "0.00099", "0.95099")
assert f"{YS[0]:.3f}" == "0.039" and YS[int(0.04 * M)] < 0.35 and 2.8 < YS[int(0.94 * M)] < 3.0 and YS[-1] > 8
VALUES = {"sym": S["sym"], "short": S["short"]}
assert [f"{v:.3f}" for v in VALUES["sym"] + VALUES["short"]] == ["0.256", "3.847", "0.116", "3.113"]
DASH = {"sym": "dashed", "short": "solid"}

ALT = ("Two panels, each a rising curve of the sorted value y_(r) against its place r/M. (a) r/M from 0 to 0.04 and "
       "y_(r) from 0 to 0.35: the curve starts at 0.039 and rises, steeply at first. A solid line rises from the x "
       "axis at r/M = 0.001 to the curve and runs across to the y axis at 0.116; a dashed line does the same from r/M "
       "= 0.025 to 0.256. (b) r/M from 0.94 to 1 and y_(r) from 0 to 8: the curve rises from about 2.9 and turns up "
       "steeply near 1, leaving the top of the plot. A solid line from r/M = 0.951 meets it at 3.113 and a dashed line"
       " from r/M = 0.975 at 3.847.")


def panel(c, x0, x1, top, xticks, end):
    f = ph.Frame(c, (x0, x1), (0, top), box=(0, 0, 1.9, 1.8))
    f.axes("r/M", "y_{(r)}", "", "", xticks=xticks, yticks=(0,), grid=False, over=0.1)
    cut = int(np.searchsorted(YS, top))          # the first place above the top of the plot
    i0, i1 = int(x0 * M), min(M, int(x1 * M), cut)
    idx = list(range(i0, i1, max(1, (i1 - i0) // 400))) + [i1 - 1]
    xs, ys = [(i + 1) / M for i in idx], [float(YS[i]) for i in idx]
    if i1 == cut:
        xs.append((i1 + 1) / M)
        ys.append(top)
    f.curve((xs, ys), color="accent", width=style.CURVE)
    for k in ("sym", "short"):
        x, y = PLACES[k][end], VALUES[k][end]
        c.segment(f(x, 0), f(x, y), color="ink", width=style.CTRL, dash=DASH[k])
        c.segment(f(x, y), f(x0, y), color="ink", width=style.CTRL, dash=DASH[k])
        c.tick(f(x0, y), (1, 0))
        c.label(f(x0, y), f"{y:.3f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    return f


@figure("f2-11-sorted", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1), alt=ALT)
def sorted_fig(a, b):
    panel(a, 0, 0.04, 0.35, (0, 0.02, 0.04), 0)
    panel(b, 0.94, 1.0, 8, (0.94, 0.97, 1.0), 1)

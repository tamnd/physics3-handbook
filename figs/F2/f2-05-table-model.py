"""F2, Chapter 5, fig:bdg-table-model (ex:bdg-table-model). The model of the length of a table.

(a) A sketch, not to scale: the same table edge read with a steel tape at 20 °C and with the same tape at 25 °C. The
warm tape has its marks farther apart (the expansion is exaggerated a thousandfold), so the end of the table falls
before its tenth mark: a warm tape reads short. (b) The three contributions u_i(L) of the example in mm, as
horizontal bars: the reading r (0.408), the class correction delta_c (0.404) and the temperature theta (0.020),
with the combined standard uncertainty u_c(L) = 0.575 mm below them. The asserts check the printed numbers.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R, ALPHA, TH, TH_REF = 1506.0, 11.5e-6, 25.0, 20.0
U_R = math.sqrt(2) * 0.5 / math.sqrt(3)
U_DC = 0.7 / math.sqrt(3)
U_TH = 2 / math.sqrt(3)
CORR = R * ALPHA * (TH - TH_REF)
C_R = 1 + ALPHA * (TH - TH_REF)
CONTRIB = [("r", U_R * C_R), (r"\delta_\mathrm{c}", U_DC), (r"\theta", R * ALPHA * U_TH)]
UC = math.sqrt(sum(v * v for _, v in CONTRIB))
assert f"{CORR:.4f}" == "0.0866" and f"{R + CORR:.2f}" == "1506.09"
assert [f"{v:.3f}" for _, v in CONTRIB] == ["0.408", "0.404", "0.020"]
assert f"{UC:.3f}" == "0.575"
assert UC - math.sqrt(UC ** 2 - CONTRIB[2][1] ** 2) < 0.001

ALT = ("Two panels. (a) A grey table edge with two tapes above it, the lower labelled 20 degrees Celsius and the "
       "upper 25 degrees Celsius. A dashed line at the end of the table meets the lower tape at its tenth mark and "
       "the upper tape before its tenth mark, because the marks of the upper tape are farther apart. (b) Four "
       "horizontal bars on an axis from 0 to 0.6 millimetres: r 0.408, delta c 0.404, theta 0.020, and below "
       "them a bar of u c 0.575.")

W = 2.6                 # the table edge in the drawing
K = 1.06                # the exaggerated spacing factor of the warm tape


def tape(c, y, step, words):
    c.polygon([(-0.1, y), (W + 0.4, y), (W + 0.4, y + 0.22), (-0.1, y + 0.22)], color="ink", width=style.CTRL,
              fill=tint("muted", 0.85))
    for k in range(11):
        x = k * step
        if x > W + 0.35:
            break
        c.segment((x, y), (x, y + (0.13 if k % 5 == 0 else 0.07)), color="ink", width=style.CTRL)
        if k % 5 == 0:
            c.label((x, y + 0.22), str(k), pos="above", size="footnotesize", gap=2, tick=True)
    c.text((-0.1, y + 0.11), words, pos="left", gap=4)


@figure("f2-05-table-model", size=(FULL, 2.0), panels=2, share=False, ratios=(1.15, 0.85), alt=ALT)
def table_model(a, b):
    a.polygon([(0, 0), (W, 0), (W, 0.25), (0, 0.25)], color="ink", width=style.CTRL, fill=tint("muted", 0.6))
    a.text((W / 2, 0.0), "table", pos="below", gap=3)
    tape(a, 0.45, W / 10, "20 °C")
    tape(a, 1.15, K * W / 10, "25 °C")
    for y0, y1 in ((0.0, 0.67), (1.1, 1.37)):
        a.segment((W, y0), (W, y1), color="accent", width=style.CTRL, dash="dashed")
    a.caption = "the warm tape reads short"
    f = ph.Frame(b, (0, 0.7), (0, 4), box=(0, 0, 2.6, 1.9))
    f.axes("u_i(L)", "", "mm", "", xticks=[0, 0.2, 0.4, 0.6], yticks=[], grid=False, over=0.15)
    rows = CONTRIB + [(r"u_\mathrm{c}", UC)]
    for j, (name, v) in enumerate(rows):
        y = 3.5 - j
        col = "accent" if j == 3 else "muted"
        b.polygon([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], color=col, width=style.CTRL,
                  fill=tint(col, 0.55))
        b.label(f(0, y), name, pos="left", gap=4)
        b.label(f(v, y), f"{v:.3f}", pos="right", gap=3, size="footnotesize", tick=True)
    b.caption = "the contributions"

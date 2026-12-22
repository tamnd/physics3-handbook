"""B1, Chapter 1, fig:kck-loss. The fraction of the range on flat ground that quadratic drag takes away, against the
ratio (v0/v_t)^2, for launches at 30, 45 and 60 degrees. The loss depends only on the ratio and the angle (the path in
units of v0^2/g), so the program computes it by RK4 for one speed. The dots are the four balls of the table at 45
degrees. The asserts check the numbers of the text: the losses of the football and the shot, and the ratio at which
the loss reaches 10 percent for each angle."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, range_loss, terminal_speed  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

LOGS = [-3 + 4 * k / 40 for k in range(41)]
ANGLES = [(30, "series1"), (45, "series2"), (60, "series3")]
CURVES = {a: [(u, 100 * range_loss(10 ** u, a, dt=2e-3)) for u in LOGS] for a, _ in ANGLES}
RATIO = {k: (v / terminal_speed(m, d, cd)) ** 2 for k, (m, d, cd, v) in BALLS.items()}
LOSS = {k: 100 * range_loss(r, 45, dt=2e-3) for k, r in RATIO.items()}
assert abs(LOSS["football"] - 37.4) < 0.3 and abs(LOSS["shot"] - 0.63) < 0.03


def threshold(a):
    lo, hi = 0.01, 1.0
    for _ in range(40):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if range_loss(mid, a, dt=2e-3) < 0.1 else (lo, mid)
    return lo


for a, want in ((30, 0.186), (45, 0.145), (60, 0.136)):
    assert abs(threshold(a) - want) < 0.003, (a, threshold(a))

NAMES = {"shot": "shot", "football": "football", "ping-pong": "ping-pong", "beach": "beach"}
POS = {"shot": "above", "football": "above left", "ping-pong": "below right", "beach": "below right"}

ALT = ("A graph of the loss of range in percent, from 0 to 80, against the ratio of the squares of the launch speed "
       "and the terminal speed on a logarithmic axis from 0.001 to 10. Three rising curves for 30, 45 and 60 degrees "
       "start near zero and pass 10 percent, the dashed line, near a ratio of 0.15. The 60 degree curve is the "
       "highest. Four dots on the 45 degree curve mark the shot near zero loss, the football near 37 percent, the "
       "ping-pong ball near 49 percent and the beach ball near 61 percent.")


@figure("b1-01-loss", size=(4.6, 2.6), aspect="auto", alt=ALT)
def loss(c):
    ph.plot_frame(c, -3, 1, 0, 80, x=r"(v_0/v_t)^2", y=r"\text{loss}", yunit=r"\%", xticks=[-3, -2, -1, 0, 1],
                  xticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1", "10"], yticks=[0, 20, 40, 60, 80])
    c.segment((-3, 10), (1, 10), color="muted", dash="dashed")
    c.label((-3, 10), r"10\%", pos="above right")
    for a, col in ANGLES:
        c.curve(CURVES[a], color=col)
        u, pos = {30: (0.15, "below right"), 45: (1.0, "right"), 60: (-0.45, "above left")}[a]
        q = min(CURVES[a], key=lambda p: abs(p[0] - u))
        c.label(q, rf"{a}^\circ", pos=pos, color=col)
    for k in ("shot", "football", "ping-pong", "beach"):
        u = math.log10(RATIO[k])
        c.point((u, LOSS[k]), color="ink")
        c.text((u, LOSS[k]), NAMES[k], pos=POS[k])

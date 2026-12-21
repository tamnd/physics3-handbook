"""M1, Chapter 8, fig:race-lab-times. The sample record of lab:rolling-race: the mean time of five runs of each body,
with one standard uncertainty, against beta = I_cm/MR^2, and the prediction t = sqrt(2 L (1 + beta)/(g sin theta)) for
L = 1.000 m and sin theta = 0.174. The dashed line is a can of frozen soup (beta = 0.5), 1.33 s."""

import math

from _m1_08 import BETA, G, LAB_H, LAB_L, LAB_RUNS, RACERS, Frame, mean_se

from phb.figlib import WIDE, figure, style

SIN = LAB_H / LAB_L


def pred(beta):
    return math.sqrt(2 * LAB_L * (1 + beta) / (G * SIN))


STATS = {k: mean_se(LAB_RUNS[k]) for k in RACERS}
assert [round(pred(BETA[k]), 3) for k in RACERS] == [1.134, 1.281, 1.481, 1.531]
assert [round(STATS[k][0], 3) for k in RACERS] == [1.164, 1.296, 1.506, 1.552]
assert all(0.01 < STATS[k][0] / pred(BETA[k]) - 1 < 0.03 for k in RACERS)
assert abs(pred(0.5) - 1.326) < 1e-3

ALT = ("A simulated record, not a measurement. "
       "A graph of the time down the board in seconds, from 1.0 to 1.65, against the ratio I cm over M R squared, "
       "from 0 to 1.1. A rising curve is the prediction. Four open squares on it are the predictions for the full "
       "can, 1.13 s, the solid ball, 1.28 s, the empty can, 1.48 s, and the ring, 1.53 s. Four dots with short error "
       "bars are the mean times of the simulated record, each a little above its square: 1.16, 1.30, 1.51 and 1.55 s. A dashed "
       "horizontal line at 1.33 s is the time of a can of frozen soup.")

POS = {"full can": "below right", "solid ball": "below right", "empty can": "above left", "ring": "below right"}


@figure("m1-08-race-lab-times", size=(WIDE, 2.3), alt=ALT)
def times(c):
    f = Frame(c, (0, 1.1), (1.0, 1.65), (0, 0, 5.6, 3.0))
    f.axes(xlabel=r"I_\mathrm{cm}/MR^2", ylabel=r"t\ (\mathrm{s})", xticks=(0.2, 0.4, 0.6, 0.8, 1.0),
           yticks=(1.1, 1.2, 1.3, 1.4, 1.5, 1.6), xat=1.0)
    c.curve(f.fn(pred, 0, 1.1), color="accent", width=style.VECTOR)
    c.helper(f(0, pred(0.5)), f(1.1, pred(0.5)))
    c.text(f(0.02, pred(0.5)), "frozen can", pos="above right", size="footnotesize")
    s = 0.05
    for k in RACERS:
        x, y = f(BETA[k], pred(BETA[k]))
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill="white", color="accent",
                  width=style.VECTOR)
        m, se = STATS[k]
        f.errbar(BETA[k], m, sy=se)
        c.point(f(BETA[k], m))
        c.text(f(BETA[k], m if POS[k].startswith("above") else pred(BETA[k])), k, pos=POS[k],
               size="footnotesize")

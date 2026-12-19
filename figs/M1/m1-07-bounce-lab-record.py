"""M1, Chapter 7, fig:bounce-lab-record. The simulated sample record of lab:bounce-restitution. The model is the one that
produced the numbers of the text: a ball dropped from h0 = 1.00 m with g = g_n, whose e falls slowly with the speed of
impact v as 1 - e = (1 - e1) (v / 1 m/s)^(1/5) (fig:restitution-vs-speed), with e1 = 0.82 (tennis), 0.90 (golf) and
0.93 (rubber); the clicks stop when a flight is shorter than 0.10 s. Each click time gets a random error of 1 ms
(random.Random with the seeds 1, 2, 3), and the times are rounded to 1 ms after the first click. Then e_n = tau_(n+1) /
tau_n at v_n = g tau_n / 2, with the uncertainty of eq:e-uncertainty."""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 9.80665
SIG = 0.001                                      # s, the error of one click time


def model(e1, seed, h0=1.00, sig=SIG):
    rng = random.Random(seed)
    v = math.sqrt(2 * G * h0)
    t = math.sqrt(2 * h0 / G)
    clicks = [t]
    while True:
        e = 1 - (1 - e1) * (v / 1.0) ** 0.2
        v = e * v
        tau = 2 * v / G
        if tau < 0.10:
            break
        t += tau
        clicks.append(t)
    obs = [c + rng.gauss(0, sig) for c in clicks]
    obs = [round(o - obs[0], 3) for o in obs]
    iv = [obs[i + 1] - obs[i] for i in range(len(obs) - 1)]
    rows = []
    for n in range(len(iv) - 1):
        a, b = iv[n], iv[n + 1]
        e = b / a
        de = sig * math.sqrt((1 / a) ** 2 + (1 / a + b / a ** 2) ** 2 + (b / a ** 2) ** 2)
        rows.append((n + 1, a, b, e, de, G * a / 2))
    return obs, iv, rows


BALLS = [("tennis", 0.82, 1, "series1"), ("golf", 0.90, 2, "series2"), ("rubber", 0.93, 3, "series3")]
REC = {name: model(e1, seed) for name, e1, seed, _ in BALLS}

# the numbers of the text (06-collision-labs.md)
_obs, _iv, _rows = REC["tennis"]
assert [f"{t:.3f}" for t in _obs[:6]] == ["0.000", "0.684", "1.210", "1.622", "1.949", "2.212"]
assert f"{_iv[0]:.3f}" == "0.684" and f"{_iv[1]:.3f}" == "0.526"
assert f"{_rows[0][3]:.3f}" == "0.769" and f"{_rows[0][5]:.2f}" == "3.35" and f"{_rows[0][4]:.3f}" == "0.003"
for _name, _e in (("golf", "0.873"), ("rubber", "0.904")):
    _r = REC[_name][2][0]
    assert f"{_r[3]:.3f}" == _e and f"{_r[4]:.3f}" == "0.003"
# the error of e_n of eq:e-uncertainty is the same as the sum of the three partial derivatives
assert all(abs(r[4] - SIG / r[1] * math.sqrt(1 + (1 + r[3]) ** 2 + r[3] ** 2)) < 1e-12
           for rec in REC.values() for r in rec[2])

ALT = ("Two panels of a simulated record. (a) The click times of the tennis ball on a time axis in seconds: eleven "
       "clicks from 0 to about 3 seconds that come closer together, with the first interval tau 1 of 0.684 seconds "
       "and the second tau 2 of 0.526 seconds marked. (b) The coefficient of restitution e n against the speed of "
       "impact v n in metres per second, with error bars, for the tennis ball, the golf ball and the rubber ball. "
       "At the fastest bounce, e is 0.769 at 3.35 metres per second for the tennis ball, 0.873 for the golf ball "
       "and 0.904 for the rubber ball. For each ball e grows as the speed falls, and the error bars grow.")


@figure("m1-07-bounce-lab-record", size=(FULL, 2.6), panels=2, ratios=(1, 1.35), share=False, alt=ALT)
def record(a, b):
    # (a) the clicks of the tennis ball
    obs = REC["tennis"][0]
    f = ph.Frame(a, (-0.1, 3.2), (-1.1, 1.6), box=(0, 0, 4.6, 3.4))
    f.axes("t", "", "s", "", xticks=(0, 1, 2, 3), yticks=(), xat=-1.1, grid=False, over=0.3)
    a.segment(f(-0.1, 0), f(3.2, 0), color="light", width=style.GRID)
    for k, t in enumerate(obs):
        amp = 0.95 * (REC["tennis"][1][k] / obs[1] if k < len(obs) - 1 else REC["tennis"][1][-1] / obs[1])
        a.segment(f(t, -amp), f(t, amp), color="series1", width=style.VECTOR)
    for n, y in ((0, 1.3), (1, 1.3)):
        p, q = f(obs[n], y), f(obs[n + 1], y)
        ph.dimension(a, p, q, rf"\tau_{n + 1}")
    for t in obs[:3]:
        a.segment(f(t, 1.0), f(t, 1.4), color="muted", width=style.CONSTR)
    a.caption = ""
    # (b) e_n against v_n for the three balls
    g = ph.Frame(b, (0.4, 5.4), (0.74, 0.98), box=(0, 0, 5.6, 3.4))
    g.axes("v_n", "e_n", "m/s", "", xticks=(1, 2, 3, 4, 5), yticks=(0.75, 0.8, 0.85, 0.9, 0.95), over=0.3)
    for name, _, _, col in BALLS:
        rows = REC[name][2]
        g.errorbars([r[5] for r in rows], [r[3] for r in rows], yerr=[r[4] for r in rows], color=col,
                    hollow=(name == "golf"), cap=2.4)
    for name, _, _, col in BALLS:
        r = REC[name][2][0]                      # the fastest bounce: the name goes right of it
        b.text(g(r[5] + 0.12, r[3]), name, pos="right", color=col)
    b.caption = ""

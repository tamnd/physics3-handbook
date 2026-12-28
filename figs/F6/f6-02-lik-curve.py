"""F6, Chapter 2, fig:lik-curve. The likelihood of a lifetime and its interval, the still of interactive/lik-curve.

ln L(tau) - ln L(tau_hat) = -n (ln(tau/tau_hat) + tau_hat/tau - 1) for decay times of mean tau_hat, with the interval
where it lies above -1/2 shaded and the true lifetime, 2.197 us, dashed. (a) The 20 times of the table of
sec:lik-maximum: tau_hat = 2.25 us and the interval 1.81 to 2.84 us, as Interval in examples/F6/likelihood. (b) Its
first five times: tau_hat = 3.43 us and the interval 2.26 to 5.56 us, which misses the true lifetime.
"""
import math

from _f6_02 import TIMES, interval

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TRUE = 2.197


def fall(ts):
    n, mean = len(ts), sum(ts) / len(ts)
    return mean, (lambda tau: -n * (math.log(tau / mean) + mean / tau - 1))


CASES = []
for ts in (TIMES, TIMES[:5]):
    mean, f = fall(ts)
    a, b = interval(f, mean, 0.01, 0.01, 50)
    CASES.append((len(ts), mean, f, a, b))
assert [round(CASES[0][i], 2) for i in (1, 3, 4)] == [2.25, 1.81, 2.84]
assert [round(CASES[1][i], 2) for i in (1, 3, 4)] == [3.43, 2.26, 5.56]

ALT = ("Two graphs of the log-likelihood of a lifetime minus its top, against tau from 0 to 8 microseconds, each "
       "with a shaded band where the curve lies above minus one half and a dashed vertical line at the true 2.197. "
       "(a) 20 times: a narrow curve with its top at 2.25, the band from 1.81 to 2.84 holding the dashed line. "
       "(b) 5 times: a wide lopsided curve with its top at 3.43, the band from 2.26 to 5.56 lying to the right of "
       "the dashed line.")


@figure("f6-02-lik-curve", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def curves(a, b):
    for c, (n, mean, f, lo, hi) in zip((a, b), CASES):
        g = ph.Frame(c, (0, 8), (-3, 0.4), box=(0, 0, 2.3, 1.7))
        c.region([g(lo, -3), g(hi, -3), g(hi, 0.4), g(lo, 0.4)], color="accent")
        g.axes("\\tau", "", r"\text{µs}", "", xticks=[0, 2, 4, 6, 8], yticks=[-3, -2, -1, 0], grid=False, over=0.1)
        c.segment(g(0, -0.5), g(8, -0.5), color="light", width=style.GRID)
        c.segment(g(TRUE, -3), g(TRUE, 0.4), color="ink", width=style.CTRL, dash="dashed")
        xs = [0.05 + 7.95 * i / 400 for i in range(401)]
        pts = [(x, f(x)) for x in xs if f(x) >= -3]
        g.curve(([x for x, _ in pts], [y for _, y in pts]), color="accent")
        g.point(mean, 0, r=2.1, color="accent")
        c.caption = f"{n} times"

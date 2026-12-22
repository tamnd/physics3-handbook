"""F2, Chapter 3, fig:rep-lab-timings. The simulated timings of lab:rep-pendulum-timing as periods.

(a) The twenty timings of one swing (_f2_03.ONE) in the order taken. (b) The twenty timings of ten swings
(_f2_03.TEN) divided by 10, in the order taken, on the same scale. (c) Both sets as dot plots, each with its mean and
the band +-s(qbar): 1.7965(163) s and 1.79735(141) s; a dashed line marks the period from the phone, 1.7952 s.
"""

from _f2_03 import ONE, T_PHONE, TEN, stack, stats

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P10 = [t / 10 for t in TEN]
M1, _, U1 = stats(ONE)
M10, _, U10 = stats(P10)
assert (round(M1, 4), round(U1, 4)) == (1.7965, 0.0163) and (round(M10, 5), round(U10, 5)) == (1.79735, 0.00141)
Y0, Y1 = 1.55, 1.95
assert Y0 < min(ONE + P10) and max(ONE + P10) < Y1

ALT = ("Simulated data, in three panels. (a) Twenty dots of the timings of one swing, in seconds, against their "
       "number from 1 to 20, scattered between 1.59 s and 1.91 s. (b) Twenty dots of the timings of ten swings "
       "divided by 10, on the same vertical scale, all close to 1.80 s, between 1.783 s and 1.808 s. A dashed "
       "horizontal line at 1.7952 s crosses both panels. (c) The two sets as dot plots side by side, on a vertical "
       "scale of the period: each has a short line at its mean with a band of one standard deviation of the mean, "
       "wide for one swing and narrow for ten swings, and both bands include the dashed line of the phone.")


@figure("f2-03-lab-timings", size=(FULL, 2.2), panels=3, share=False, ratios=(1.0, 1.0, 0.8), alt=ALT)
def lab_timings(a, b, c):
    for p, ys, name in ((a, ONE, "one swing"), (b, P10, "ten swings / 10")):
        f = ph.Frame(p, (0, 21), (Y0, Y1), box=(0, 0, 1.6, 1.8))
        f.axes("k", "T", "", "s", xticks=(1, 10, 20), yticks=(1.6, 1.7, 1.8, 1.9), grid=False, over=0.1)
        p.segment(f(0, T_PHONE), f(21, T_PHONE), color="muted", width=style.CONSTR, dash="dashed")
        for k, y in enumerate(ys):
            f.point(k + 1, y, r=1.8)
        p.caption = name
    # (c) the two sets as vertical dot plots, with the mean and the band of +-s(qbar)
    g = ph.Frame(c, (0, 2), (Y0, Y1), box=(0, 0, 1.2, 1.8))
    g.axes("", "T", "", "s", xticks=(0.5, 1.5), xticklabels=["1", "10"], yticks=(1.6, 1.7, 1.8, 1.9), grid=False,
           over=0.1)
    c.segment(g(0, T_PHONE), g(2, T_PHONE), color="muted", width=style.CONSTR, dash="dashed")
    for x, ys, m, u in ((0.5, ONE, M1, U1), (1.5, P10, M10, U10)):
        c.region([g(x - 0.35, m - u), g(x + 0.35, m - u), g(x + 0.35, m + u), g(x - 0.35, m + u)], color="accent",
                 k=0.75)
        c.segment(g(x - 0.35, m), g(x + 0.35, m), color="accent", width=style.VECTOR)
        # stack the dots sideways where two values lie closer than 0.004 s
        lv = stack(list(ys), 0.004)
        for y, k in zip(ys, lv, strict=True):
            g.point(x - 0.25 + 0.08 * k, y, r=1.4)
    c.caption = "both sets"

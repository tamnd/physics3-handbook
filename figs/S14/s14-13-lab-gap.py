"""S14, Chapter 13, fig:nla-lab-gap (sec:nla-atwood-lab). (a) The mean measured acceleration a of each of the five
pairs of lab:nla-atwood-bottles (SIMULATED, MEAN_P of _s14_13d) against the prediction a_0 = (m2 - m1) g / M for a
light smooth pulley, with error bars of delta a = 0.020 m/s^2 (too short to see at this scale). The dashed line is
a = a_0; the solid line a = a_0 - 0.1037 m/s^2 lies below it by the mean gap (F_f / M with F_f = 0.2074 N).
(b) The gap a_0 - a of each pair against a_0, enlarged, with the same error bars: the solid line at the mean gap
0.1037 m/s^2, the dashed line at zero (a light smooth pulley). Every bar meets the solid line and misses the dashed.
"""

from _s14_13d import A0, DA, GAP, GAP_MEAN, MEAN_P

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{GAP_MEAN:.4f} {DA:.3f}" == "0.1037 0.020"
assert all(abs(g - GAP_MEAN) <= DA for g in GAP) and all(g - DA > 0 for g in GAP)

ALT = ("Two graphs. (a) The measured acceleration a against the predicted acceleration a sub 0, both in metres "
       "per second squared, from 0 to 2.6. A dashed straight line runs from the origin at 45 degrees. Five dots "
       "lie a little below it, on a solid line parallel to it. (b) The gap a sub 0 minus a, from minus 0.02 to "
       "0.14, against a sub 0, from 0 to 2.6, enlarged. Five dots with error bars lie between 0.09 and 0.11, around "
       "a solid level line near 0.10. A dashed level line at zero lies well below all the error bars.")

X1 = 2.7


@figure("s14-13-lab-gap", size=(4.7, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def lab_gap(a, b):
    a.caption = "measured against predicted"
    b.caption = "the gap, enlarged"
    ticks = [0, 0.5, 1.0, 1.5, 2.0, 2.5]
    tl = [f"{t:.1f}" if t else "0" for t in ticks]
    f = ph.Frame(a, (0, X1), (0, X1))
    f.axes(r"a_0", "", r"m/s^2", "", xticks=ticks, yticks=ticks, xticklabels=tl, yticklabels=tl, over=(0.1, 0.06))
    a.label(f(0, X1) + (0, 0.06), r"a\ (\mathrm{m/s^2})", pos="right", gap=4)
    f.curve(lambda x: x, 0, X1, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda x: x - GAP_MEAN, GAP_MEAN, X1, color="accent", width=style.CTRL)
    f.errorbars(A0, MEAN_P, yerr=DA, r=1.8, color="accent")
    g = ph.Frame(b, (0, X1), (-0.02, 0.14))
    yt = [0, 0.05, 0.10]
    g.axes(r"a_0", "", r"m/s^2", "", xticks=ticks, yticks=yt, xticklabels=tl,
           yticklabels=["0", "0.05", "0.10"], over=(0.1, 0.06), xat=-0.02)
    b.label(g(0, 0.14) + (0, 0.06), r"a_0 - a\ (\mathrm{m/s^2})", pos="right", gap=4)
    g.curve(lambda x: 0.0, 0, X1, color="ink", width=style.CTRL, dash="dashed")
    g.curve(lambda x: GAP_MEAN, 0, X1, color="accent", width=style.CTRL)
    g.errorbars(A0, GAP, yerr=DA, r=1.8, color="accent")

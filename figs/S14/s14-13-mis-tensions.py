"""S14, Chapter 13, fig:nla-mis-tensions (sec:nla-misconceptions). The forces on the two bottles of the five pairs
of lab:nla-atwood-bottles (SIMULATED), against the difference of the masses m2 - m1 (0.1 to 0.5 kg, total 2.000 kg):
the weights W1 = m1 g and W2 = m2 g (series1) and the tensions F_T1 = m1 (g + a) and F_T2 = m2 (g - a) (series4),
from the mean measured a of each pair (T1, T2, W1, W2 of _s14_13d). (a) Both tensions lie between the two weights,
near 9.1 to 9.9 N. (b) The tensions enlarged: F_T2 is larger than F_T1 by the friction at the pulleys, 0.19 to
0.22 N, about 2 percent.
"""

from _s14_13d import DM, T1, T2, W1, W2

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [f"{x:.2f}" for x in (T1[3], T2[3], W1[3], W2[3])] == ["9.33", "9.55", "7.85", "11.77"]
assert all(w1 < t1 < t2 < w2 for w1, t1, t2, w2 in zip(W1, T1, T2, W2))
assert all(0.18 < t2 - t1 < 0.23 for t1, t2 in zip(T1, T2))

ALT = ("Two graphs of forces in newtons against the difference of the two masses, from 0.1 to 0.5 kg. (a) Forces "
       "from 6.5 to 13 N. A line marked F g2, the weight of bottle 2, rises from about 10.3 to 12.3 N, and a "
       "line marked F g1, the weight of bottle 1, falls from about 9.3 to 7.4 N. Between them, two lines marked "
       "F T1, F T2, the tensions, lie close together near 9.1 to 9.9 N and fall a little. (b) The two tensions, enlarged, from 9.0 to 10.0 N. The "
       "line marked F T2 lies about 0.2 N above the line marked F T1 at every pair.")

XR = (0.05, 0.56)
XT = [0.1, 0.2, 0.3, 0.4, 0.5]
XL = ["0.1", "0.2", "0.3", "0.4", "0.5"]


def series(f, ys, colour):
    f.curve((DM, ys), color=colour, width=style.CTRL)
    for x, y in zip(DM, ys):
        f.c.point(f(x, y), color=colour, r=1.8)


@figure("s14-13-mis-tensions", size=(4.7, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def mis_tensions(a, b):
    a.caption = "weights and tensions"
    b.caption = "the tensions, enlarged"
    f = ph.Frame(a, XR, (6.5, 13.0))
    f.axes(r"m_2 - m_1", "", "kg", "", xticks=XT, yticks=[7, 8, 9, 10, 11, 12, 13], xticklabels=XL,
           over=(0.1, 0.06))
    a.label(f(XR[0], 13.0) + (0, 0.06), r"F\ (\mathrm{N})", pos="right", gap=4)
    series(f, W2, "series1")
    series(f, W1, "series1")
    series(f, T1, "series4")
    series(f, T2, "series4")
    a.label(f(0.25, 0.5 * (W2[1] + W2[2])), r"F_{g2}", pos="above left", gap=4, color="series1")
    a.label(f(0.25, 0.5 * (W1[1] + W1[2])), r"F_{g1}", pos="below left", gap=4, color="series1")
    a.label(f(0.45, 0.5 * (T2[3] + T2[4])), r"F_{T1}, F_{T2}", pos="above", gap=5, color="series4")
    g = ph.Frame(b, XR, (9.0, 10.0))
    yt = [9.0, 9.2, 9.4, 9.6, 9.8, 10.0]
    g.axes(r"m_2 - m_1", "", "kg", "", xticks=XT, yticks=yt, xticklabels=XL,
           yticklabels=[f"{y:.1f}" for y in yt], over=(0.1, 0.06))
    b.label(g(XR[0], 10.0) + (0, 0.06), r"F_T\ (\mathrm{N})", pos="right", gap=4)
    series(g, T1, "series4")
    series(g, T2, "series4")
    b.label(g(0.15, 0.5 * (T2[0] + T2[1])), r"F_{T2}", pos="above", gap=4, color="series4")
    b.label(g(0.15, 0.5 * (T1[0] + T1[1])), r"F_{T1}", pos="below", gap=4, color="series4")

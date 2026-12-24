"""F2, Chapter 13, fig:rpt-bars. Three kinds of error bar on the same three means, simulated readings.

The mean time of fall read by the phone at the three phone heights of Part B of lab:sys-corrections (LB_M), each
drawn three times side by side: with +- s of the ten drops (grey, left), with +- u of the mean, s/sqrt(10) (coloured,
middle), and with +- U = t_95(9) u (black, right).
"""

from _f2_13 import BA_K, BA_S, PL_H, PL_M, PL_UM

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = [1e3 * s for s in BA_S]
U = [1e3 * u for u in PL_UM]
M = [1e3 * m for m in PL_M]
assert [f"{m:.1f}" for m in M] == ["447.1", "451.2", "454.3"]
assert [f"{s:.1f}" for s in S] == ["2.2", "1.9", "1.9"] and [f"{u:.1f}" for u in U] == ["0.7", "0.6", "0.6"]
assert f"{BA_K:.3f}" == "2.262" and [f"{BA_K * u:.1f}" for u in U] == ["1.6", "1.3", "1.4"]
assert all(443 < m - s and m + s < 458 for m, s in zip(M, S))
DX = 0.11

ALT = ("Time in milliseconds, marked 445, 450 and 455, against the height of the phone in metres, from 0 to 1. At each "
       "of the heights 0, 0.5 and 1 three dots sit side by side at the same height, near 447, 451 and 454. The left "
       "dot has a long grey bar of about plus or minus 2, labelled plus or minus s at the first height. The middle dot "
       "has a short coloured bar of about plus or minus 0.6, labelled plus or minus u. The right dot has a black bar "
       "of about plus or minus 1.4, labelled plus or minus U.")


def bar(c, f, x, lo, hi, color):
    p, q = f(x, lo), f(x, hi)
    c.segment(p, q, color=color, width=style.VECTOR)
    for y in (p[1], q[1]):
        c.segment((p[0] - 0.035, y), (p[0] + 0.035, y), color=color, width=style.VECTOR)


@figure("f2-13-bars", size=(FULL, 2.4), aspect="auto", alt=ALT)
def bars(c):
    f = ph.Frame(c, (-0.25, 1.2), (443, 458), box=(0, 0, 4.0, 1.9))
    f.axes(r"h_\mathrm{p}", r"\bar{t}", r"\mathrm{m}", r"\mathrm{ms}", xticks=(0, 0.5, 1.0),
           yticks=(445, 450, 455), grid=False, over=0.1)
    for h, m, s, u in zip(PL_H, M, S, U):
        for dx, w, color in ((-DX, s, "muted"), (0.0, u, "accent"), (DX, BA_K * u, "ink")):
            bar(c, f, h + dx, m - w, m + w, color)
            f.point(h + dx, m, color=color, r=1.6)
    h, m, s, u = PL_H[0], M[0], S[0], U[0]
    c.label(f(h - DX, m + s), r"\pm s", pos="above", gap=2.5)
    c.label(f(h, m - u), r"\pm u", pos="below", color="accent", gap=2.5)
    c.label(f(h + DX, m + BA_K * u), r"\pm U", pos="above right", gap=2.5)

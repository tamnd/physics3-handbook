"""F2, Chapter 12, fig:sys-exr-rydberg. The Rydberg constant in the CODATA adjustments from 1998 to 2022.

Each value of R_inf [data/F2/codata-history] is drawn as its difference from the value of 2022, in units of
1e-6 per metre, with a bar of one standard uncertainty.
"""

from _f2_12 import RY_PTS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert all(-50 < d - u and d + u < 500 for _, d, u in RY_PTS)
assert all(d - u > 250 for y, d, u in RY_PTS if y <= 2014) and all(d + u < 30 for y, d, u in RY_PTS if y >= 2018)

ALT = ("Seven values of the Rydberg constant as the difference from the value of 2022, in units of 10 to the minus 6 "
       "per metre, against the year from 1998 to 2022, each with a vertical bar. The five values from 1998 to 2014 "
       "lie between 351 and 392, with bars from 55 to 83 long on each side. The values of 2018 and 2022 lie at 3 "
       "and 0, with bars of 21 and 12. A dashed line marks zero.")


def bar(c, f, x, lo, hi, w=0.05):
    p, q = f(x, lo), f(x, hi)
    c.segment(p, q, color="accent", width=style.VECTOR)
    for y in (p[1], q[1]):
        c.segment((p[0] - w, y), (p[0] + w, y), color="accent", width=style.VECTOR)


@figure("f2-12-exr-rydberg", size=(FULL, 2.7), aspect="auto", alt=ALT)
def exr_rydberg(c):
    f = ph.Frame(c, (1995, 2025), (-50, 500), box=(0, 0, 3.6, 2.2))
    f.axes(r"\text{year}", r"R_\infty - R_\infty(2022)", "", r"10^{-6}\,\mathrm{m^{-1}}",
           xticks=(1998, 2002, 2006, 2010, 2014, 2018, 2022), yticks=(0, 100, 200, 300, 400, 500), grid=False,
           over=0.1)
    c.segment(f(1995, 0), f(2025, 0), color="muted", width=style.CTRL, dash="dashed")
    for y, d, u in RY_PTS:
        bar(c, f, y, d - u, d + u)
        f.point(y, d, color="accent", r=1.6)

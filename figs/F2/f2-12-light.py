"""F2, Chapter 12, fig:sys-light. Measurements of the speed of light from 1874 to 1958.

The main series of data/F2/light-speed-history with a stated uncertainty: Birge's table of 1941 [@birge1941] as
reprinted by Bokulich and Bocchi [@bokulich2022], and the values of 1924 and 1947 to 1958 in Aslakson's review
[@aslakson1964]. Each value is drawn as its difference from the exact value of 1983, in km/s. Birge's probable errors
become standard uncertainties by 1/0.6745; the later uncertainties are drawn as printed. Panel (a) shows all of them,
panel (b) the years from 1920 on with a finer scale, where a hollow circle marks Birge's recommended value of 1941.
"""

from _f2_12 import C_KMS, LS_BIRGE, LS_CLUSTER, LS_LATE, LS_PTS, LS_REC, PE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BIRGE = (1941.0, float(LS_REC["birge1941"]["value_km_s"]) - C_KMS, float(LS_REC["birge1941"]["uncertainty_km_s"]) / PE)
assert len(LS_PTS) == 32 and len(LS_BIRGE) == 13 and len(LS_LATE) == 18
assert [round(d) for _, d, _, _ in LS_CLUSTER] == [-18, -21, -21, -16]
assert all(d + u < 0 for _, d, u, _ in LS_CLUSTER)                  # every bar of the four ends below zero
assert all(-150 < d - u and d + u < 500 for _, d, u, _ in LS_PTS)
assert all(-60 < d - u and d + u < 50 for y, d, u, _ in LS_PTS if y >= 1920)
assert all(abs(d) < 11 for _, d, _, _ in LS_LATE) and sum(abs(d) < 4 for _, d, _, _ in LS_LATE) == 16
assert all(d > 50 for y, d, _, _ in LS_PTS if y < 1903)
assert [round(LS_PTS[0][1] - LS_PTS[0][2]), round(LS_PTS[0][1] + LS_PTS[0][2])] == [-99, 494]
assert round(BIRGE[1], 1) == -16.5 and round(BIRGE[2], 2) == 5.93 and round(BIRGE[1] / BIRGE[2], 1) == -2.8
assert round(sum(d for _, d, _, _ in LS_LATE) / len(LS_LATE) - BIRGE[1]) == 16

ALT = ("Two panels of the difference between a measured speed of light and the exact value, in kilometres per second, "
       "against the year, each value with a vertical bar. (a) 32 values from 1874 to 1958 on a scale from minus 150 "
       "to plus 500. The five values before 1903 lie between plus 60 and plus 200 with long bars; the bar of 1874 "
       "reaches from minus 99 to plus 494. The later values lie near zero on this scale. (b) The values from 1920 to "
       "1958 on a scale from minus 60 to plus 50. Four values from 1932 to 1940 lie between minus 22 and minus 16, "
       "and their bars end below zero. A hollow circle at 1941 and minus 16.5 is labelled Birge. The values from 1947 "
       "on lie within 11 of zero, all but two within 4, most with short bars.")


def bar(c, f, x, lo, hi, w=0.035, color="accent"):
    p, q = f(x, lo), f(x, hi)
    c.segment(p, q, color=color, width=style.VECTOR)
    for y in (p[1], q[1]):
        c.segment((p[0] - w, y), (p[0] + w, y), color=color, width=style.VECTOR)


@figure("f2-12-light", size=(FULL, 3.0), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def light(a, b):
    f = ph.Frame(a, (1870, 1962), (-150, 500), box=(0, 0, 2.1, 2.3))
    f.axes(r"\text{year}", r"c_\text{meas} - c", "", r"\mathrm{km/s}", xticks=(1880, 1900, 1920, 1940, 1960),
           yticks=(-100, 0, 100, 200, 300, 400, 500), grid=False, over=0.1)
    a.segment(f(1870, 0), f(1962, 0), color="muted", width=style.CTRL, dash="dashed")
    for y, d, u, _ in LS_PTS:
        bar(a, f, y, d - u, d + u)
        f.point(y, d, color="accent", r=1.4)
    g = ph.Frame(b, (1918, 1962), (-60, 50), box=(0, 0, 2.4, 2.3))
    g.axes(r"\text{year}", r"c_\text{meas} - c", "", r"\mathrm{km/s}", xticks=(1920, 1930, 1940, 1950, 1960),
           yticks=(-60, -40, -20, 0, 20, 40), grid=False, over=0.1)
    b.segment(g(1918, 0), g(1962, 0), color="muted", width=style.CTRL, dash="dashed")
    for y, d, u, _ in LS_PTS:
        if y >= 1920:
            bar(b, g, y, d - u, d + u)
            g.point(y, d, color="accent", r=1.4)
    x, d, u = BIRGE
    bar(b, g, x, d - u, d + u, color="ink")
    b.point(g(x, d), color="ink", hollow=True, r=2.4)
    b.label(g(x + 1.2, d - u - 2.5), r"\text{Birge}", pos="below", size="small", gap=0.5)

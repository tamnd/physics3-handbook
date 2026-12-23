"""F2, Chapter 12, fig:sys-michelson-days. Michelson's 100 values of 1879 in the order of the table, day by day.

The 100 values MI_V [@michelson1880, pp. 135-138] in air, as printed, against the number of the set from 1 to 100.
A short bar over the sets of each of the 18 days marks the mean of that day. The asserts check the numbers of the
caption: the extreme daily means and the ratio F of the scatter between the days to the scatter within them.
"""

from _f2_12 import MI_DATE, MI_DAY_MEAN, MI_DAYS, MI_DF1, MI_DF2, MI_F, MI_MEAN, MI_SW, MI_V

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert f"{MI_DAY_MEAN.min():.0f}" == "299740" and f"{MI_DAY_MEAN.max():.0f}" == "299958"
assert (MI_DF1, MI_DF2) == (17, 82) and f"{MI_F:.1f}" == "4.5" and f"{MI_SW:.1f}" == "62.5"
assert MI_V.min() == 299620 and MI_V.max() == 300070
SPANS = []
for d in MI_DAYS:
    ks = [k + 1 for k, e in enumerate(MI_DATE) if e == d]
    assert ks == list(range(ks[0], ks[-1] + 1))      # the sets of a day are consecutive
    SPANS.append((ks[0], ks[-1]))

ALT = ("Dots of 100 values of the speed of light in air in km/s, from 299600 to 300100, against the number of the "
       "set from 1 to 100. Short horizontal bars mark the mean of each of 18 days. Several bars of the first days lie "
       "near 299950, a bar near set 15 lies near 299740, and the later bars lie between 299790 and 299900. A dashed "
       "horizontal line marks the mean of all 100 values, 299852.4.")


@figure("f2-12-michelson-days", size=(FULL, 2.4), aspect="auto", alt=ALT)
def days(c):
    f = ph.Frame(c, (0, 101), (299600, 300100), box=(0, 0, 4.6, 1.9))
    f.axes(r"\text{set}", "V", "", r"\mathrm{km/s}", xticks=(1, 20, 40, 60, 80, 100),
           yticks=(299600, 299700, 299800, 299900, 300000, 300100), grid=False, over=0.1)
    c.segment(f(0, MI_MEAN), f(101, MI_MEAN), color="muted", width=style.CTRL, dash="dashed")
    for k, v in enumerate(MI_V, 1):
        f.point(k, float(v), color="accent", r=1.2)
    for (a, b), m in zip(SPANS, MI_DAY_MEAN):
        c.segment(f(a - 0.4, float(m)), f(b + 0.4, float(m)), color="ink", width=style.VECTOR)

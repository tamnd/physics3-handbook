"""F2, Chapter 12, fig:sys-opening. The elementary charge e as it was measured and recommended from 1913 to 2014.

Panel (a): the single values of Millikan [@millikan1913; @millikan1917], Bäcklin as Birge prints him [@birge1929],
Bearden [@bearden1931] and the reviews of Birge [@birge1929; @birge1941], in 1e-19 C, with the uncertainty that each
printed (Millikan's limits; Birge's probable errors turned into standard uncertainties by 1/0.6745). Panel (b): the
reviews of 1952, 1955 and 1963 and the adjustments of 1969 to 2014 [data/F2/codata-history], in parts per million of
the exact value of 2019, with their standard uncertainties. A dashed line marks the exact value in both.
"""

from _f2_12 import E_EARLY, E_EXACT, E_LATE_PPM

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EX = E_EXACT * 1e19
LO = [x - u for _, x, u, _ in E_EARLY]
HI = [x + u for _, x, u, _ in E_EARLY]
assert 1.585 < min(LO) and max(HI) < 1.608
assert all(x + u < EX for y, x, u, _ in E_EARLY if y in (1913, 1917, 1929))   # these bars end below the exact value
assert all(-125 < d - u and d + u < 20 for _, d, u in E_LATE_PPM)
assert [y for y, d, u in E_LATE_PPM if abs(d) > u] == [1952, 1955, 1963, 1969, 1973, 1986, 1998, 2006, 2010, 2014]

ALT = ("Two panels. (a) Six values of the elementary charge e in units of 10 to the minus 19 coulomb, from 1.585 to "
       "1.608, against the year from 1910 to 1945, each with a vertical bar. Millikan's values of 1913 and 1917 lie at "
       "1.592, Bäcklin's of 1928 at 1.599, Birge's of 1929 at 1.591, Bearden's of 1931 at 1.603 and Birge's of 1941 at "
       "1.602. A dashed line marks the exact value 1.602177; the bars of 1913, 1917 and 1929 end below it. (b) Eleven "
       "values from 1952 to 2014 as the difference from the exact value in parts per million, from minus 120 to plus "
       "20. The values of 1952, 1955 and 1963 lie between minus 72 and minus 48, those of 1969 and 1973 near plus 8, "
       "and those from 1986 on lie on the dashed zero line, with bars too short to see.")


def bar(c, f, x, lo, hi, w=0.04):
    p, q = f(x, lo), f(x, hi)
    c.segment(p, q, color="accent", width=style.VECTOR)
    for y in (p[1], q[1]):
        c.segment((p[0] - w, y), (p[0] + w, y), color="accent", width=style.VECTOR)


@figure("f2-12-opening", size=(FULL, 3.0), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (1908, 1946), (1.585, 1.608), box=(0, 0, 2.0, 2.3))
    f.axes(r"\text{year}", "e", "", r"10^{-19}\,\mathrm{C}", xticks=(1910, 1920, 1930, 1940),
           yticks=(1.585, 1.590, 1.595, 1.600, 1.605), yticklabels=("1.585", "1.590", "1.595", "1.600", "1.605"),
           grid=False, over=0.1)
    a.segment(f(1908, EX), f(1946, EX), color="muted", width=style.CTRL, dash="dashed")
    for y, x, u, _ in E_EARLY:
        bar(a, f, y, x - u, x + u)
        f.point(y, x, color="accent", r=1.6)
    a.label(f(1915, 1.5895), r"\text{Millikan}", pos="below", size="small")
    a.label(f(1927.3, 1.5995), r"\text{Bäcklin}", pos="left", size="small")
    a.label(f(1929.6, 1.5886), r"\text{Birge}", pos="below", size="small")
    a.label(f(1931, 1.6041), r"\text{Bearden}", pos="above", size="small")
    a.label(f(1941, 1.6025), r"\text{Birge}", pos="above", size="small")
    g = ph.Frame(b, (1948, 2017), (-125, 20), box=(0, 0, 2.6, 2.3))
    g.axes(r"\text{year}", r"\Delta e/e", "", r"\mathrm{ppm}", xticks=(1950, 1970, 1990, 2010),
           yticks=(-120, -100, -80, -60, -40, -20, 0, 20), grid=False, over=0.1)
    b.segment(g(1948, 0), g(2017, 0), color="muted", width=style.CTRL, dash="dashed")
    for y, d, u in E_LATE_PPM:
        bar(b, g, y, d - u, d + u)
        g.point(y, d, color="accent", r=1.6)

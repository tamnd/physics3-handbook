"""F2, Chapter 12, fig:sys-neutron. The neutron lifetime as listed by the Particle Data Group in 2024.

Every result of data/F2/neutron-lifetime from 1989 on with u below 6 s, made in a bottle or in a beam, and not
withdrawn [@navas2024]. Each u is the mean of the upper and lower quadrature sums. Filled dots are bottles, hollow
dots beams; the eight bottles that PDG averages and the two beams YUE 13 and BYRNE 96 are drawn in colour, the
superseded and unused results in grey. Two bands mark the weighted means of the eight bottles and of the two beams,
each with its standard uncertainty. Results of one year are spread sideways so that they do not overlap.
"""

from _f2_12 import NL_BE_M, NL_BE_U, NL_BO_M, NL_BO_U, NL_PLOT

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

USED = {"GONZALEZ 21", "EZHOV 18", "PATTIE 18", "SEREBROV 18", "ARZUMANOV 15", "STEYERL 12", "PICHLMAIER 10",
        "SEREBROV 05", "YUE 13", "BYRNE 96"}
PTS = [p for p in NL_PLOT if p[5] != "withdrawn"]
assert len(PTS) == 18 and USED <= {p[0] for p in PTS}
assert all(870 < v - u and v + u < 900 for _, _, v, u, _, _ in PTS)
assert sorted(round(v, 1) for i, y, v, _, _, _ in PTS if i not in USED and y <= 2005) == [882.6, 885.4, 886.3, 886.8, 887.6,
                                                                                  888.4, 893.6]
assert f"{NL_BO_M:.1f}" == "878.4" and f"{NL_BE_M:.1f}" == "888.0"
# the sideways spread within a year
_seen = {}
XS = []
for p in PTS:
    k = _seen.get(p[1], 0)
    _seen[p[1]] = k + 1
    XS.append(k)
_n = {y: c for y, c in _seen.items()}
XS = [p[1] + 0.45 * (k - (_n[p[1]] - 1) / 2) for p, k in zip(PTS, XS)]
assert max(_n.values()) == 3

ALT = ("Dots with vertical bars for 18 measurements of the neutron lifetime in seconds, from 870 to 900, against the "
       "year from 1988 to 2022. Filled dots are bottle results and hollow dots beam results. A narrow shaded band near "
       "878.4 is labelled bottle; most coloured filled dots from 2005 on lie close to it, one of 2018 near 881.5. A "
       "wider shaded band near 888 is labelled beam, and two coloured hollow dots, of 1996 and 2013, lie inside it. "
       "Seven grey dots of 1989 to 2005 lie between 882 and 894, and one of 2012 near 881.6.")


def bar(c, f, x, lo, hi, color, w=0.12):
    p, q = f(x, lo), f(x, hi)
    c.segment(p, q, color=color, width=style.VECTOR)
    for y in (p[1], q[1]):
        c.segment((p[0] - 0.035, y), (p[0] + 0.035, y), color=color, width=style.VECTOR)


@figure("f2-12-neutron", size=(FULL, 2.7), aspect="auto", alt=ALT)
def neutron(c):
    f = ph.Frame(c, (1988, 2023), (870, 900), box=(0, 0, 4.4, 2.2))
    f.axes(r"\text{year}", r"\tau_\mathrm{n}", "", r"\mathrm{s}", xticks=(1990, 1995, 2000, 2005, 2010, 2015, 2020),
           yticks=(870, 875, 880, 885, 890, 895, 900), grid=False, over=0.1)
    for m, u in ((NL_BO_M, NL_BO_U), (NL_BE_M, NL_BE_U)):
        c.region([f(1988, m - u), f(2023, m - u), f(2023, m + u), f(1988, m + u)], color="accent", k=0.8)
    c.label(f(1995.5, NL_BO_M - NL_BO_U), r"\text{bottle}", pos="below right", gap=1.5)
    c.label(f(2015.5, NL_BE_M + NL_BE_U), r"\text{beam}", pos="above right", gap=1.5)
    for (i, y, v, u, meth, _), x in zip(PTS, XS):
        col = "accent" if i in USED else "muted"
        bar(c, f, x, v - u, v + u, col)
        f.point(x, v, color=col, r=1.8, hollow=(meth == "beam"))

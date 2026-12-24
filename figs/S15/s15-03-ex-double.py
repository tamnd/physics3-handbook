"""S15, Chapter 3, fig:kpe-ex-double (ex:kpe-double). The energy bar chart of the car of ex:kpe-car as it speeds up from
50 to 100 km/h: the kinetic energy before, 115.74 kJ, the net work, 347.22 kJ, and the kinetic energy after,
462.96 kJ (CAR_K, DBL_W, DBL_K of _s15_03a.py), drawn with bar_chart and one unit of the drawing for each 100 kJ.
Each bar has its value above it, rounded to whole kilojoules as in the text.
"""

from _s15_03a import CAR_K, DBL_K, DBL_W, bar_chart

from phb.figlib import figure

S = 1e-5                                       # units of the drawing for each joule
assert [f"{x / 1000:.0f}" for x in (CAR_K, DBL_W, DBL_K)] == ["116", "347", "463"]

ALT = ("An energy bar chart in three parts along a base line. Before, at 50 km/h, the bar of the kinetic energy K "
       "rises to 116 kJ. In the middle a grey bar of the net work rises to 347 kJ. After, at 100 km/h, the bar of "
       "the kinetic energy rises to 463 kJ, four times the first bar.")


@figure("s15-03-ex-double", size=(3.0, 2.6), alt=ALT)
def ex_double(c):
    vals = {("before", "K"): r"116\,\mathrm{kJ}", ("work", "W"): r"347\,\mathrm{kJ}",
            ("after", "K"): r"463\,\mathrm{kJ}"}
    bar_chart(c, (0.0, 0.0), {"K": CAR_K}, {"K": DBL_K}, work=DBL_W, scale=S, w=0.7, gap=0.25, sep=0.9,
              keys=("K",), heads=("at 50 km/h", "at 100 km/h"), work_name=r"W_\text{net}", values=vals, head_drop=0.35)

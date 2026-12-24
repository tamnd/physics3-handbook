"""S15, Chapter 3, fig:kpe-ex-brake (ex:kpe-brake-force). The car of ex:kpe-car brakes from 48 km/h to rest in the
14 m of the Highway Code (BRK_* of _s15_03a.py). (a) The car on a level road with the open arrow of its velocity in
front of it, the braking force F of the road on it (the friction colour of ph.FORCES), drawn at the middle of the car
as the car is taken as one body, a dashed line where it stops, marked v = 0, and the 14 m below the road. (b) The
energy bar chart drawn with bar_chart: K = 106.7 kJ before, the net work -106.7 kJ, and K = 0 after, one unit of the
drawing for each 160 kJ.
"""

from _s15_03a import BRK_D, BRK_K, BRK_KMH, bar_chart, car, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 1 / 160e3                                  # units of the drawing for each joule
D = 2.4                                        # the 14 m as drawn
assert f"{BRK_K / 1000:.1f}" == "106.7" and BRK_D == 14.0

ALT = ("Two parts. (a) A small car drives to the right on a level road. An open arrow in front of it is marked 48 km/h. "
       "A solid arrow F at the middle of the car points backward, to the left. Ahead, a dashed upright line marked "
       "v = 0 shows where the car stops, and a dimension line below the road marks 14 m from the front of the car "
       "to that line. (b) An energy bar chart. Before, at 48 km/h, the bar of the kinetic energy K rises to "
       "106.7 kJ. A grey bar of the net work goes down from the base line by the same amount, to minus 106.7 kJ. "
       "After, at rest, there is no bar of K.")


@figure("s15-03-ex-brake", size=(5.1, 2.0), panels=2, ratios=(1.55, 1), alt=ALT)
def ex_brake(a, b):
    a.caption = "braking"
    ph.ground(a, -1.2, D + 0.3, 0.0)
    car(a, 0.0, 0.0)
    y = 0.25
    open_arrow(a, (0.12, y), (0.95, y), w=0.04, head=0.16)
    a.label((0.53, y + 0.05), rf"{BRK_KMH:.0f}\,\mathrm{{km/h}}", pos="above", gap=3)
    tip = ph.force(a, (-0.5, 0.25), (-0.75, 0.0), kind="friction")
    a.label(tip, "F", pos="left", gap=2, color="series2")
    a.path([(D, 0.0), (D, 0.62)], color="muted", width=style.CTRL, dash="dashed")
    a.label((D, 0.62), "v = 0", pos="above", gap=2)
    ph.dimension(a, (D, -0.36), (0.0, -0.36), rf"{BRK_D:.0f}\,\mathrm{{m}}")
    b.caption = "energy bars"
    vals = {("before", "K"): r"106.7\,\mathrm{kJ}"}
    tops = bar_chart(
        b, (0.0, 0.0), {"K": BRK_K}, {"K": 0.0}, work=-BRK_K, scale=S, w=0.4, gap=0.15, sep=0.8, keys=("K",),
        heads=("at 48 km/h", "at rest"), work_name=r"W_\text{net}", values=vals, head_drop=0.62)
    # bar_chart sets the name under the end of a falling bar, so its value goes under the name
    b.label(tops[("work", "W")], r"-106.7\,\mathrm{kJ}", pos="below", gap=14)

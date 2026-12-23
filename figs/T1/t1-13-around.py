"""T1, Chapter 13, fig:rgs-around. Two ways from gas to liquid in the plane of temperature and pressure.

The line is the vapour pressure of carbon dioxide from coexistence.csv of data/T1/nist-webbook-real-gases, up to the
critical point at 304.13 K and 73.8 bar. Path A goes up at 15 °C and crosses the line. Path B warms the gas at 40 bar
to 50 °C, squeezes it to 110 bar and cools it to 15 °C, so that it goes around the end of the line.
"""

from _t1_13 import CRIT, NIST, rows

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

S = [(r["T_K"] - 273.15, 10 * r["p_MPa"]) for r in rows(NIST, "coexistence") if r["formula"] == "CO2"]
S += [(CRIT["CO2"]["Tc_K"] - 273.15, 10 * CRIT["CO2"]["pc_MPa"])]
assert round(S[-1][0], 1) == 31.0 and round(S[-1][1], 1) == 73.8

LINE = [q for q in S if q[1] >= 20]

ALT = ("The pressure of carbon dioxide in bar, from 20 to 120, against the temperature from minus 20 to 60 degrees "
       "Celsius. A line rises from 20 bar at minus 20 degrees to 74 bar at 31 degrees and ends there at the critical "
       "point. Liquid lies above the line and gas below it. Path A goes straight up at 15 degrees across the line. "
       "Path B starts at the same point, goes right to 50 degrees, up to 110 bar and back to 15 degrees without a "
       "crossing.")


@figure("t1-13-around", size=(WIDE, 2.7), alt=ALT)
def around(c):
    f = ph.Frame(c, (-20, 60), (20, 120), box=(0, 0, 3.2, 2.1))
    f.axes(r"\theta", "p", r"^\circ C", r"\mathrm{bar}", xticks=[-20, 0, 20, 40, 60], yticks=[20, 40, 60, 80, 100, 120],
           over=0.12)
    f.curve(([q[0] for q in LINE], [q[1] for q in LINE]), color="ink", width=style.CURVE)
    f.point(*S[-1], color="ink", r=2.3)
    c.text(f(*S[-1]), "critical point", pos="above", gap=5)
    c.path([f(15, 40), f(15, 108)], color="series1", width=style.VECTOR, arrow="->")
    c.path([f(15, 40), f(50, 40), f(50, 110), f(17, 110)], color="series5", width=style.VECTOR, arrow="->")
    f.point(15, 40, color="ink", r=1.8)
    c.label(f(15, 80), "A", pos="left", gap=3, color="series1")
    c.label(f(50, 90), "B", pos="right", gap=3, color="series5")
    c.text(f(-8, 75), "liquid", pos="center")
    c.text(f(33, 29), "gas", pos="center")

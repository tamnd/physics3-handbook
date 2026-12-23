"""T1, Chapter 12, fig:phs-densities. The densities of the liquid and of the vapour on the line of saturation.

The rows of data/T1/nist-webbook-fluids/extract/water-saturation.csv and co2-saturation.csv, one each kelvin, from
_t1_12. (a) Water from 274.15 K to 646.15 K, with the critical point, 647.096 K and 322 kg/m3 [@wagner2002]. (b) Carbon
dioxide from 217 K to 304 K, with the critical point, 304.1282 K and 467.6 kg/m3 [@span1996]. The axes are in degrees
Celsius. Asserted: the ratio of the two densities of water at 373.15 K, 1602, at 573.15 K, 15.4, and at 643.15 K,
2.24.
"""

from _t1_12 import RHOC, RHOC2, TC, TC2, W, at, co2

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

C = co2()
for t, q in ((373.15, 1602), (573.15, 15.4), (643.15, 2.24)):
    r = at(W, t)
    assert round(r["rho_l"] / r["rho_v"], 0 if q > 100 else (1 if q > 10 else 2)) == q

ALT = ("Two graphs of the density in kilograms per cubic metre against the temperature in degrees Celsius. (a) "
       "Water. The liquid starts near 1000 at 1 degree and falls slowly, then faster, to 322 at 374 degrees. The "
       "vapour stays near zero up to about 250 degrees and then rises steeply to the same point, the critical "
       "point, marked with a dot. (b) Carbon dioxide from minus 56 to 31 degrees. The liquid falls from about "
       "1180 and the vapour rises from about 14, and they meet at 467.6 at 31 degrees, marked with a dot.")


def panel(c, table, tc, rhoc, xr, xt, yr, yt):
    f = ph.Frame(c, xr, yr, box=(0, 0, 2.0, 1.6))
    f.axes(r"\theta", r"\rho", r"^\circ\mathrm{C}", r"\mathrm{kg/m^3}", xticks=xt, yticks=yt, grid=True,
           over=0.12)
    ts = [r["T_K"] - 273.15 for r in table] + [tc - 273.15]
    f.curve((ts, [r["rho_l"] for r in table] + [rhoc]), color="series1")
    f.curve((ts, [r["rho_v"] for r in table] + [rhoc]), color="series5")
    f.point(tc - 273.15, rhoc, "C", pos="right", r=1.9)
    return f


@figure("t1-12-densities", size=(FULL, 2.3), panels=2, alt=ALT)
def densities(a, b):
    f = panel(a, W, TC, RHOC, (0, 400), [0, 100, 200, 300, 400], (0, 1100), [0, 250, 500, 750, 1000])
    a.text(f(120, 960), "liquid", pos="above", color="series1")
    a.text(f(180, 30), "vapour", pos="above", color="series5")
    a.caption = "water"
    g = panel(b, C, TC2, RHOC2, (-60, 40), [-60, -40, -20, 0, 20, 40], (0, 1300), [0, 400, 800, 1200])
    b.text(g(-30, 1080), "liquid", pos="above right", color="series1")
    b.text(g(-30, 60), "vapour", pos="above right", color="series5")
    b.caption = "carbon dioxide"

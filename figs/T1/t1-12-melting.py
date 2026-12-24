"""T1, Chapter 12, fig:phs-melting. The melting line of ice Ih from IAPWS R14-08 [@iapws2011], melt_ice of _t1_12.

(a) The whole line of ice Ih with the liquid, from the triple point down to 251.165 K and 208.566 MPa, where ice Ih,
ice III and the liquid meet, with the start of the line of ice III and the liquid (melt_ice3) above it. The dashed
line is eq:phs-melt-slope, dp/dT = L/(T dv) at the triple point with L = 333.43 kJ/kg [@feistel2006] and the
densities 916.709 kg/m^3 of ice [@feistel2006] and 999.793 kg/m^3 of water [@wagner2002]. (b) The first 15 MPa, with
three dots on the line: the skate of sec:phs-ice, 70 kg on 3 mm by 3 cm, the bed of a glacier 1 km thick
(917 kg/m^3), and -1 °C. Asserted: the slope -13.465 MPa/K, the IAPWS slope at the triple point -13.466 MPa/K,
13.23 MPa at -1 °C, the meeting point, and the two pressures 7.63 MPa and 9.00 MPa.
"""

from _t1_12 import TT, melt_ice, melt_ice3

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SLOPE = 333430 / (TT * (1 / 999.793 - 1 / 916.709))   # Pa/K
assert round(SLOPE / 1e6, 3) == -13.465
assert round((melt_ice(TT) - melt_ice(TT - 1e-4)) / 1e-4 / 1e6, 3) == -13.466
assert round(melt_ice(272.15) / 1e6, 2) == 13.23 and round(melt_ice3(251.165) / 1e6, 3) == 208.566
assert abs(melt_ice(251.165) - melt_ice3(251.165)) < 1e3
P_SKATE = 70 * 9.81 / (0.003 * 0.03)
P_BED = 917 * 9.81 * 1000
assert round(P_SKATE / 1e6, 2) == 7.63 and round(P_BED / 1e6, 2) == 9.00


def tmelt(p):
    """The melting point of ice Ih in K under the pressure p (Pa), by halving."""
    lo, hi = 251.165, TT
    for _ in range(80):
        m = (lo + hi) / 2
        if melt_ice(m) > p:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def line(t0, t1, n=200):
    ts = [t0 + (t1 - t0) * k / n for k in range(n + 1)]
    return [t - 273.15 for t in ts], [melt_ice(t) / 1e6 for t in ts]


T3 = 251.165
TOP = 240.0
T_III = next(T3 + k * 1e-4 for k in range(100000) if melt_ice3(T3 + k * 1e-4) > TOP * 1e6)
STRAIGHT = lambda th: (melt_ice(TT) + SLOPE * (th + 273.15 - TT)) / 1e6

ALT = ("Two graphs of the melting pressure of ice in megapascals against the temperature in degrees Celsius. (a) "
       "From minus 25 to 0 degrees and from 0 to 240 megapascals. The line of ice Ih rises from 0 at 0 degrees to "
       "the left, bending upward, to a dot at minus 22.0 degrees and 208.6 megapascals, where ice III begins; a "
       "short steep line of ice III goes up and to the right from the dot. Ice Ih lies below the line and liquid "
       "water above it. A dashed straight line with the slope at the triple point leaves the curve and runs above "
       "it, reaching 220 megapascals near minus 16 degrees. (b) From minus 1.2 to 0 degrees and from 0 to 15 "
       "megapascals. The curve and the dashed line nearly coincide. Dots on the curve mark the skate, 7.6 "
       "megapascals at minus 0.57 degrees, the bed of a glacier 1 kilometre thick, 9.0 megapascals at minus 0.68 "
       "degrees, and 13.2 megapascals at minus 1 degree. In (a) the words ice III stand right of the top of the "
       "steep line, with a thin leader across it to a small dot in the region of ice III on its left.")


@figure("t1-12-melting", size=(FULL, 2.3), panels=2, alt=ALT)
def melting(a, b):
    f = ph.Frame(a, (-27, 0), (0, TOP), box=(0, 0, 2.0, 1.6))
    f.axes(r"\theta", "p", r"^\circ\mathrm{C}", r"\mathrm{MPa}", xticks=[-25, -20, -15, -10, -5, 0],
           yticks=[0, 40, 80, 120, 160, 200, 240], grid=True, over=0.12)
    f.curve(lambda th: STRAIGHT(th), 0.01, 0.01 - 220 / 13.465, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(line(T3, TT), color="series1")
    ts = [T3 + (T_III - T3) * k / 40 for k in range(41)]
    f.curve(([t - 273.15 for t in ts], [melt_ice3(t) / 1e6 for t in ts]), color="series2")
    f.point(T3 - 273.15, melt_ice3(T3) / 1e6, color="series1", r=1.9)
    a.text(f(-15, 40), "ice Ih", pos="center")
    a.text(f(-5, 170), "liquid", pos="center")
    # ice III lies left of its steep line, too narrow for the words: they stand right of the line, with a thin
    # leader across it to a small dot in the region of ice III
    a.segment(f(-19.4, 233.5), f(-23.5, 228), color="muted", width=style.CONSTR)
    f.point(-23.5, 228, color="muted", r=1.0)
    a.text(f(-19.4, 233.5), "ice III", pos="right", gap=2, size="footnotesize", halo=True)
    a.caption = "the whole line"
    g = ph.Frame(b, (-1.2, 0), (0, 15), box=(0, 0, 2.0, 1.6))
    g.axes(r"\theta", "p", r"^\circ\mathrm{C}", r"\mathrm{MPa}", xticks=[-1.2, -0.8, -0.4, 0],
           yticks=[0, 5, 10, 15], grid=True, over=0.12)
    g.curve(lambda th: STRAIGHT(th), 0.0, -1.1, color="ink", width=style.VECTOR, dash="dashed")
    g.curve(line(272.0, TT), color="series1")
    for p, words, pos in ((P_SKATE, "skate", "left"), (P_BED, "glacier bed", "right")):
        t = tmelt(p) - 273.15
        g.point(t, p / 1e6, color="series5", r=1.9)
        b.text(g(t, p / 1e6), words, pos=pos, gap=4)
    g.point(-1.0, melt_ice(272.15) / 1e6, color="series5", r=1.9)
    b.label(g(-1.0, melt_ice(272.15) / 1e6), r"13.2\,\mathrm{MPa}", pos="right", gap=4)
    b.text(g(-0.95, 2.5), "ice Ih", pos="center")
    b.text(g(-0.2, 12.5), "liquid", pos="center")
    b.caption = "the first 15 MPa"

"""T1, Chapter 12, fig:phs-water-diagram. The phase diagram of water, with the pressure on a scale of powers of ten.

The line of the vapour is the saturation pressure of data/T1/nist-webbook-fluids/extract/water-saturation.csv, one
row each kelvin from 274.15 K to 646.15 K, joined to the triple point T, 273.16 K and 611.657 Pa, and to the critical
point C, 647.096 K and 22.064 MPa [@wagner2002]. The lines of ice come from IAPWS R14-08 [@iapws2011], in _t1_12:
subl_ice from 195 K to T, melt_ice for ice Ih from T to 251.165 K, melt_ice3 for ice III and ice V, and melt_ice for
ice VI and ice VII up to 700 K. The lines between the ices are left out. The dashed line is 101.325 kPa. Asserted: the
pressure of ice VII at 373.15 K, 2.45 GPa, the melting pressure at -1 °C, 13.23 MPa, the meeting of the lines of
ice Ih and ice III at 251.165 K and 208.566 MPa, and the melting pressure of ice V at 265 K, 479.6 MPa.
"""

import math

from _t1_12 import PC, PT, TC, TT, W, melt_ice, melt_ice3, subl_ice

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert round(melt_ice(373.15) / 1e9, 2) == 2.45
assert round(melt_ice(272.15) / 1e6, 2) == 13.23
assert abs(melt_ice(251.165) / 1e6 - 208.566) < 1e-3 and abs(melt_ice3(251.165) / 1e6 - 208.566) < 1e-6
assert round(melt_ice3(265.0) / 1e6, 1) == 479.6


def lg(p):
    return math.log10(p)


VAP = [(TT, lg(PT))] + [(r["T_K"], lg(r["p_MPa"] * 1e6)) for r in W] + [(TC, lg(PC))]
SUB = [(195.0 + 0.5 * k, lg(subl_ice(195.0 + 0.5 * k))) for k in range(157)] + [(TT, lg(PT))]
IH = [(TT - 21.995 * 10 ** (-8 + 8 * k / 120), lg(melt_ice(TT - 21.995 * 10 ** (-8 + 8 * k / 120))))
      for k in range(121)]
III = [(251.165 + (273.31 - 251.165) * k / 80, lg(melt_ice3(251.165 + (273.31 - 251.165) * k / 80)))
       for k in range(81)]
HIGH = [(273.31 + (700 - 273.31) * k / 200, lg(melt_ice(273.31 + (700 - 273.31) * k / 200))) for k in range(201)]

ALT = ("The phase diagram of water: the pressure on a scale of powers of ten, from 0.1 pascal to 30 gigapascals, "
       "against the temperature, from 180 to 700 kelvin. A line rises from the lower left, the curve of ice with "
       "its vapour, to the triple point T at 273.16 kelvin and 611.657 pascals. From T the curve of the vapour "
       "rises more gently to the right and ends at the critical point C, 647.096 kelvin and 22.064 megapascals. "
       "From T the curve of ice with liquid goes almost straight up, leaning a little to the left, to 251 kelvin "
       "and 209 megapascals. Above it the curves of the higher ices with liquid turn right and climb to about "
       "20 gigapascals at 700 kelvin. Ice lies to the left, liquid in the middle above the curve of the vapour, "
       "and vapour below it. A dashed horizontal line at 101.325 kilopascals crosses the curve of ice with "
       "liquid near 273 kelvin and the curve of the vapour near 373 kelvin.")


@figure("t1-12-water-diagram", size=(FULL, 3.0), alt=ALT)
def water_diagram(c):
    f = ph.Frame(c, (180, 700), (-1, 10.5), box=(0, 0, 4.3, 2.6))
    f.axes("T", "p", r"\mathrm{K}", r"\mathrm{Pa}", xticks=[200, 300, 400, 500, 600, 700],
           yticks=[0, 2, 4, 6, 8, 10], yticklabels=["1", "10^2", "10^4", "10^6", "10^8", "10^{10}"], grid=True,
           over=0.15)
    p_air = lg(101325.0)
    c.path([f(180, p_air), f(700, p_air)], color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(700, p_air), r"101.325\,\mathrm{kPa}", pos="above left", gap=2, color="muted", size="footnotesize")
    for line, col in ((SUB, "series2"), (IH, "series2"), (III, "series2"), (HIGH, "series2"), (VAP, "series1")):
        f.curve(([x for x, _ in line], [y for _, y in line]), color=col)
    f.point(TT, lg(PT), "T", pos="below right", r=2.0)
    f.point(TC, lg(PC), "C", pos="right", r=2.0)
    c.text(f(215, 5.7), "ice", pos="center")
    c.text(f(275, 9.6), "higher ices", pos="center")
    c.text(f(470, 7.6), "liquid", pos="center")
    c.text(f(480, 2.4), "vapour", pos="center")

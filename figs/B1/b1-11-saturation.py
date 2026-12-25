"""B1, Chapter 11, fig:wth-saturation, Section 2 (humidity). (a) The saturation vapour pressure of water p_s(T) from
0 to 40 °C, from the IAPWS-95 table of data/B1/water-properties (_b1_11.es_data, in hPa), with the air of
ex:wth-dew-point: at 30 °C and 70 % the vapour pressure is 0.70 x 42.47 = 29.73 hPa, and the curve reaches that
pressure at the dew point 23.9 °C. (b) The error of the Magnus formula eq:wth-magnus against the table, in percent,
from 0 to 50 °C: it stays within 0.26 % (the largest, -0.26 %, near 25.6 °C)."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import dew_point, es_data, magnus

PS30 = es_data(30.0)
PV = 0.70 * PS30
assert round(PS30, 2) == 42.47 and round(PV, 2) == 29.73
TD = dew_point(30.0, 0.70)
assert round(TD, 1) == 23.9 and abs(es_data(TD) - PV) < 0.1
CURVE = [(max(t / 4, 0.01), es_data(max(t / 4, 0.01))) for t in range(161)]
ERR = [(t / 5, 100 * (magnus(t / 5) / es_data(t / 5) - 1)) for t in range(1, 251)]
WORST = min(ERR, key=lambda q: q[1])
assert round(WORST[1], 2) == -0.26 and 25.0 <= WORST[0] <= 26.2
assert all(abs(e) < 0.27 for _, e in ERR)

ALT = ("Two graphs. Top: the saturation vapour pressure in hectopascals, from 0 to 80, against the temperature "
       "from 0 to 40 degrees Celsius. The curve rises ever more steeply, from about 6 at 0 degrees to about 74 at"
       " 40. A dot at 30 degrees and 42.5 sits on the curve and is labelled saturated; a second dot below it at "
       "29.7 is labelled the air. A dashed line runs left from the second dot to the curve and then down to the "
       "axis at 23.9, labelled dew point 23.9 °C. Bottom: the error of the Magnus formula in percent, from minus "
       "0.3 to plus 0.1, against the temperature from 0 to 50. The curve starts near zero, dips to about minus "
       "0.26 near 25 degrees and rises back to about plus 0.07 at 50.")


@figure("b1-11-saturation", size=(5.0, 3.5), panels=2, cols=1, share=False, aspect="auto", ratios=None, alt=ALT)
def saturation_fig(a, b):
    ph.plot_frame(a, 0, 40, 0, 80, x="T", xunit="°C", y=r"p_\mathrm{s}", yunit="hPa",
                  xticks=[0, 10, 20, 30, 40], yticks=[0, 20, 40, 60, 80], grid=False)
    a.curve(CURVE, color="accent", width=1.1)
    a.segment((30, PV), (TD, PV), color="ink", width=0.6, dash="dashed")
    a.segment((TD, PV), (TD, 0), color="ink", width=0.6, dash="dashed")
    a.segment((30, PV), (30, PS30), color="light", width=0.6, dash="dashed")
    a.point((30, PS30), r=1.6)
    a.point((30, PV), r=1.6)
    a.text((30, PV), "the air", pos="right", halo=True)
    a.text((29.2, PS30 + 3), "saturated", pos="above left", halo=True)
    a.text((TD + 0.4, 12.0), "dew point 23.9 °C", pos="right", halo=True)
    a.label((36.2, 68.0), r"p_\mathrm{s}(T)", pos="left")
    a.caption = "the saturation curve"
    ph.plot_frame(b, 0, 50, -0.3, 0.1, x="T", xunit="°C", y=r"\varepsilon", yunit=r"\%",
                  xticks=[0, 10, 20, 30, 40, 50], yticks=[-0.3, -0.2, -0.1, 0, 0.1],
                  yticklabels=["-0.3", "-0.2", "-0.1", "0", "0.1"], grid=False)
    b.segment((0, 0), (50, 0), color="light", width=0.5, dash="dashed")
    b.curve(ERR, color="ink", width=1.0)
    b.caption = "Magnus against the table"

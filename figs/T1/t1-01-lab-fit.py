"""T1, Chapter 1, fig:tem-lab-fit. Simulated readings of lab:tem-jar-zero and the straight-line fit.

The readings (theta in °C, p in kPa) are those of the table of the lab: run 1 at 69.8, 55.2, 40.3, 25.1, 10.4 and 0.3 °C,
run 2 a day later at 0.2, 40.1 and 69.9 °C. They were made from a model: air sealed at 70.0 °C and 100.90 kPa with the
water vapour of air at 20 °C and 50 % humidity (1.17 kPa), which condenses below about 6 °C to the saturation pressure
(Buck's formula); a glass jar whose volume grows by 2.7e-5 per kelvin; and a scatter of a few hundredths of a kPa.
(a) p against theta with the least-squares line of the five readings of run 1 from 10 to 70 °C, followed down to zero
pressure (dashed); the reading in ice water is hollow. (b) Each reading less the line, with error bars of 0.04 kPa;
run 1 filled, run 2 hollow. Asserted: the slope 0.2925 kPa/K, the intercept 80.448 kPa, the zero -275.1 °C and the
residual of the ice point -0.27 kPa.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RUN1 = [(69.8, 100.87), (55.2, 96.55), (40.3, 92.29), (25.1, 87.78), (10.4, 83.48), (0.3, 80.27)]
RUN2 = [(0.2, 80.23), (40.1, 92.16), (69.9, 100.90)]
E = 0.04

FIT = ph.linear_fit([t for t, _ in RUN1[:5]], [p for _, p in RUN1[:5]])
ZERO = -FIT.intercept / FIT.slope
assert round(FIT.slope, 4) == 0.2925 and round(FIT.intercept, 3) == 80.448 and round(ZERO, 1) == -275.1
assert round(RUN1[5][1] - float(FIT(RUN1[5][0])), 2) == -0.27


def res(run):
    return [p - float(FIT(t)) for t, p in run]


assert all(abs(r) < 0.06 for r in res(RUN1[:5]) + res(RUN2[1:]))

ALT = ("Simulated readings, two graphs. (a) The pressure of the sealed air in kilopascals, from 0 to 110, against "
       "the Celsius temperature, from minus 300 to 100. Six readings from 0 to 70 degrees lie on a straight line, and "
       "the line, dashed beyond the readings, meets zero pressure at minus 275.1 degrees. The reading in ice water is "
       "hollow. (b) Each reading less the line in kilopascals, from minus 0.35 to 0.1, against the temperature from "
       "0 to 70 degrees, with error bars of 0.04. The readings from 10 to 70 degrees of both runs lie within 0.05 of "
       "zero; the two readings in ice water lie 0.27 below.")


@figure("t1-01-lab-fit", size=(FULL, 2.5), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (-300, 100), (0, 110), box=(0, 0, 2.5, 1.9))
    f.axes(r"\theta", "p", r"^\circ C", "kPa", xticks=[-300, -200, -100, 0, 100], yticks=[0, 50, 100], over=0.15)
    f.curve(FIT, ZERO, 10.4, color="accent", width=style.VECTOR, dash="dashed")
    f.curve(FIT, 10.4, 69.8, color="accent", width=style.VECTOR)
    for t, p in RUN1[:5]:
        f.point(t, p, color="ink", r=1.8)
    f.point(*RUN1[5], color="ink", r=1.8, hollow=True)
    f.point(ZERO, 0, r=2.2)
    a.path([f(ZERO, 0), f(ZERO, 35)], color="muted", width=style.CONSTR, dash="dotted")
    a.label(f(ZERO, 35), r"-275.1\,^\circ\mathrm{C}", pos="above right", gap=2)
    a.caption = "the fit"

    g = ph.Frame(b, (-5, 80), (-0.35, 0.1), box=(0, 0, 2.2, 1.9))
    g.axes(r"\theta", r"\Delta p", r"^\circ C", "kPa", xticks=[0, 20, 40, 60, 80], yticks=[-0.3, -0.2, -0.1, 0, 0.1],
           over=0.15)
    b.path([g(-5, 0), g(80, 0)], color="accent", width=style.VECTOR)
    g.errorbars([t for t, _ in RUN1], res(RUN1), yerr=E)
    g.errorbars([t for t, _ in RUN2], res(RUN2), yerr=E, hollow=True)
    b.text(g(3, res(RUN1)[5]), "ice water", pos="right", gap=6, size="footnotesize")
    b.caption = "reading less line"

"""T1, Chapter 2, fig:gas-lab-fit. Simulated readings of lab:gas-syringe-count and the straight-line fit.

The readings (the scale V_s in mL, p in kPa) are those of the table of the lab. They were made from a model: air
trapped at 100.80 kPa and 21.0 °C with the scale at 10 mL, a hidden volume of 31.5 mL, a random error of 0.15 mL in
each reading of the scale and 0.02 kPa in each pressure. (a) p against V_s with the curve p = s/(V_s + V_d) of the
fit (solid) and Boyle's law with no hidden volume through the first reading, p = 1008/V_s (dashed). (b) V_s against
1/p in 1/MPa, the line of the least-squares fit, followed down to 1/p = 0 where it meets V_s = -V_d (dashed).
Asserted: the slope 4165(13) kPa mL and the intercept -31.5(2) mL.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

READ = [(10, 100.80), (20, 80.79), (30, 67.58), (40, 58.29), (50, 51.20), (60, 45.53)]
FIT = ph.linear_fit([1 / p for _, p in READ], [v for v, _ in READ])
S, VD = FIT.slope, -FIT.intercept
assert round(S) == 4165 and round(VD, 1) == 31.5
assert all(abs(v - float(FIT(1 / p))) < 0.2 for v, p in READ)

ALT = ("Simulated readings, two graphs. (a) The pressure in kilopascals, from 0 to 120, against the reading of the "
       "scale of the syringe in millilitres, from 0 to 65. Six readings fall from 100.8 at 10 millilitres to 45.5 at "
       "60, on a gently falling curve. A dashed curve through the first reading, Boyle's law with no hidden volume, "
       "falls much faster, to 17 at 60 millilitres. (b) The reading of the scale in millilitres, from minus 60 to 70, "
       "against 1 over the pressure, from 0 to 25 per megapascal. The six readings lie on a straight line from 10 "
       "millilitres at 9.9 to 60 at 22.0; the line, dashed beyond the readings, meets the axis at 1 over p equal to "
       "zero at minus 31.5 millilitres.")


@figure("t1-02-lab-fit", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (0, 65), (0, 120), box=(0, 0, 2.2, 1.9))
    f.axes(r"V_\mathrm{s}", "p", "mL", "kPa", xticks=[0, 20, 40, 60], yticks=[0, 40, 80, 120], over=0.15)
    f.curve(lambda v: S / (v + VD), S / 120 - VD, 65, color="accent", width=style.VECTOR)
    f.curve(lambda v: READ[0][1] * READ[0][0] / v, 8.4, 65, color="ink", width=style.CTRL, dash="dashed")
    for v, p in READ:
        f.point(v, p, color="ink", r=1.8)
    a.caption = "pressure against the scale"

    g = ph.Frame(b, (0, 25), (-60, 70), box=(0, 0, 1.9, 1.9))
    g.axes(r"1/p", r"V_\mathrm{s}", "MPa^{-1}", "mL", xticks=[0, 5, 10, 15, 20, 25], yticks=[-60, -40, -20, 0, 20, 40, 60],
           over=0.15)
    g.curve(lambda x: float(FIT(x / 1000)), 0, 1000 / READ[0][1], color="accent", width=style.VECTOR, dash="dashed")
    g.curve(lambda x: float(FIT(x / 1000)), 1000 / READ[0][1], 23, color="accent", width=style.VECTOR)
    for v, p in READ:
        g.point(1000 / p, v, color="ink", r=1.8)
    g.point(0, -VD, r=2.2)
    b.label(g(0, -VD), r"-31.5\ \mathrm{mL}", pos="below right", gap=3)
    b.caption = "the straight line"

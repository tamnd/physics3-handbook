"""T1, Chapter 4, fig:cal-lab-fit. Simulated readings of part 1 of lab:cal-kettle, and the straight-line fit.

The readings are those of the table of the lab: for each mass m of water, the probe readings before and after the
heating, rounded to the step of the DS18B20 at 12 bits, 0.0625 K, and the energy from the plug-in meter, rounded to
its step of 0.001 kWh = 3.6 kJ. They were made from a model, not measured: a kettle of 2.2 kW with a heat capacity of
620 J/K that loses 2.5 W for each kelvin above a room at 20 °C, and water with c = 4186 J/(kg K). The error bars are
half a step of the meter, 1.8 kJ. The solid line is the least-squares fit of E against m dT; the dashed line is
E = c m dT with c = 4186 J/(kg K), the energy that the water by itself needs. Below: the residuals from the fit.
Asserted: the slope 4.29(3) kJ/(kg K), 2.5 percent above 4.186, the intercept 27.3(13) kJ, the mean rise 44.8 K, and
the residuals all within 1.4 kJ.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

STEP = 0.0625
# m (kg), theta before, theta after (°C), meter (kWh)
READ = [(0.50, 14.8125, 59.3125, 0.034), (0.75, 15.1875, 59.125, 0.047), (1.00, 15.0625, 59.75, 0.061),
        (1.25, 14.5, 60.0, 0.075), (1.50, 14.4375, 59.875, 0.089)]
assert all(abs(t / STEP - round(t / STEP)) < 1e-9 for _, a, b, _ in READ for t in (a, b))
X = [m * (b - a) for m, a, b, _ in READ]
E = [3600 * k for *_, k in READ]
FIT = ph.linear_fit(X, E)
RES = [e - float(FIT(x)) for x, e in zip(X, E)]
DT = sum(b - a for _, a, b, _ in READ) / len(READ)
assert round(FIT.slope, 2) == 4.29 and round(FIT.slope_err, 2) == 0.03
assert round(100 * (FIT.slope / 4.186 - 1), 1) == 2.5
assert round(FIT.intercept, 1) == 27.3 and round(FIT.intercept_err, 1) == 1.3
assert round(DT, 1) == 44.8 and max(abs(r) for r in RES) < 1.4

ALT = ("Simulated readings, a graph in two parts. Above: the energy from the meter in kilojoules, from 0 to 340, "
       "against the mass times the rise of temperature in kilogram kelvins, from 0 to 75. Five readings, from 122 "
       "kilojoules at 22 kilogram kelvins to 320 kilojoules at 68, lie on a straight line, the fit, with a slope of "
       "4.29 kilojoules per kilogram kelvin and an intercept of 27 kilojoules. A dashed line through the origin with "
       "a slope of 4.186, the water only, lies below the fit. Below: the residuals from the fit, all within 1.4 "
       "kilojoules of zero, inside their error bars of 1.8 kilojoules.")


@figure("t1-04-lab-fit", size=(WIDE, 3.0), alt=ALT)
def lab_fit(c):
    f = ph.Frame(c, (0, 75), (0, 340), box=(0, 1.05, 3.3, 2.75))
    f.axes(r"m\,\Delta T", "E", r"kg\,K", "kJ", xticks=[0, 20, 40, 60], yticks=[0, 100, 200, 300], over=0.15)
    f.curve(lambda x: 4.186 * x, 0, 72, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda x: float(FIT(x)), 0, 72, color="accent", width=style.VECTOR)
    f.errorbars(X, E, yerr=1.8, color="ink")
    c.text(f(50, float(FIT(50))), "fit", pos="above left", gap=4)
    c.text(f(62, 4.186 * 62), "water only", pos="below right", gap=4)
    g = ph.Frame(c, (0, 75), (-3, 3), box=(0, 0, 3.3, 0.6))
    g.axes(r"m\,\Delta T", r"\delta E", r"kg\,K", "kJ", xticks=[0, 20, 40, 60], yticks=[-3, 0, 3], over=0.15)
    g.curve(lambda x: 0.0, 0, 72, color="accent", width=style.CTRL)
    g.errorbars(X, RES, yerr=1.8, color="ink")

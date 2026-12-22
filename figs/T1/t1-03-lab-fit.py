"""T1, Chapter 3, fig:hwk-lab-fit. Simulated readings of lab:hwk-shot-tube and the straight-line fit.

The readings are those of the table of the lab: the temperature of the shot in °C every 25 turns. They were made from
a model, 20.50 °C + 0.0145 K per turn, rounded to the step of the DS18B20 at 12 bits, 0.0625 K. The solid line is the
least-squares fit. The dashed line starts at the first reading and rises by g h / c per turn, with h = 0.95 m and
c = 449 J/(kg K) for iron (JANAF), the warming with no losses. Asserted: the slope 0.01425(25) K per turn, the
intercept 20.51(2) °C, the expected 0.0208 K per turn and the share 69 %.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

G, H, C = 9.81, 0.95, 449.0
READ = [(0, 20.5), (25, 20.875), (50, 21.25), (75, 21.5625), (100, 21.9375)]
assert all(abs(t / 0.0625 - round(t / 0.0625)) < 1e-9 for _, t in READ)
FIT = ph.linear_fit([n for n, _ in READ], [t for _, t in READ])
PER = G * H / C
assert round(FIT.slope, 5) == 0.01425 and round(FIT.slope_err, 5) == 0.00025
assert round(FIT.intercept, 2) == 20.51 and round(FIT.intercept_err, 2) == 0.02
assert round(PER, 4) == 0.0208 and round(100 * PER, 2) == 2.08
assert round(100 * FIT.slope / PER) == 69

ALT = ("Simulated readings, a graph. The temperature of the shot in degrees Celsius, from 20.4 to 22.7, against the "
       "number of turns, from 0 to 100. Five readings, every 25 turns, rise from 20.50 at 0 turns to 21.94 at 100 "
       "turns, on a straight line, the fit. A dashed line from the first reading, the warming with no losses, rises "
       "faster, to 22.58 at 100 turns.")


@figure("t1-03-lab-fit", size=(WIDE, 2.4), alt=ALT)
def lab_fit(c):
    f = ph.Frame(c, (0, 105), (20.4, 22.7), box=(0, 0, 3.2, 1.9))
    f.axes("N", r"\theta", "", r"^\circ C", xticks=[0, 25, 50, 75, 100], yticks=[20.5, 21.0, 21.5, 22.0, 22.5],
           over=0.15)
    t0 = READ[0][1]
    f.curve(lambda n: t0 + PER * n, 0, 100, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda n: float(FIT(n)), 0, 100, color="accent", width=style.VECTOR)
    for n, t in READ:
        f.point(n, t, color="ink", r=1.8)
    c.text(f(60, t0 + 60 * PER), "no losses", pos="above left", gap=3)
    c.text(f(80, float(FIT(80))), "fit", pos="below right", gap=3)

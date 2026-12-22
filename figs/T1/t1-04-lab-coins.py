"""T1, Chapter 4, fig:cal-lab-coins. Part 2 of lab:cal-kettle: hot coins dropped into cold water in a vacuum flask.

(a) The flask, not to scale: 0.150 kg of water, a stopper with the DS18B20 probe through it, and 0.100 kg of coins
on the bottom. (b) Simulated readings of the probe every 15 s, rounded to its step of 0.0625 K; the error bars are
half a step. They were made from a model, not measured: water at 20.00 °C, coins of c = 400 J/(kg K) at 100 °C put
in at t = 60 s, a flask of 30 J/K, a mixing time of 12 s, and a loss to a room at 20 °C with a time of 2000 s. With no
loss the mixture would end at 24.585 °C. The solid line is the least-squares fit to the readings from 120 s on; the
dashed line carries it back to the moment of the drop. Asserted: the highest reading 24.4375 °C; the fit falls by
0.125 K/min and gives 24.58(1) °C at 60 s, from which c = 399 J/(kg K); the highest reading by itself would give 386.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

STEP, T0 = 0.0625, 60
READ = [(0, 20.0), (15, 20.0), (30, 20.0), (45, 20.0), (60, 20.0), (75, 23.25), (90, 24.125), (105, 24.375),
        (120, 24.4375), (135, 24.4375), (150, 24.375), (165, 24.375), (180, 24.3125), (195, 24.3125), (210, 24.25),
        (225, 24.25), (240, 24.1875), (255, 24.1875), (270, 24.125), (285, 24.125), (300, 24.0625)]
assert all(abs(t / STEP - round(t / STEP)) < 1e-9 for _, t in READ)
LATE = [(t, v) for t, v in READ if t >= 120]
FIT = ph.linear_fit([t for t, _ in LATE], [v for _, v in LATE])
TF = float(FIT(T0))
WATER = 0.150 * 4186 + 30


def c_coins(tf):
    return WATER * (tf - 20.0) / (0.100 * (100.0 - tf))


assert max(v for _, v in READ) == 24.4375 and round(60 * FIT.slope, 3) == -0.125
assert round(TF, 2) == 24.58 and round(c_coins(TF)) == 399 and round(c_coins(24.4375)) == 386

ALT = ("Two panels. (a) A vacuum flask with a double wall, closed by a stopper. A probe goes through the stopper "
       "into the water. A small pile of coins lies on the bottom. (b) Simulated readings, a graph of the temperature "
       "of the water in degrees Celsius, from 19.5 to 25, against the time in seconds, from 0 to 300. The readings stay "
       "at 20.0 up to 60 seconds, when the coins go in. They jump to 24.4 within a minute, then fall slowly in a "
       "straight line, to 24.06 at 300 seconds. The straight line through the late readings, carried back to 60 "
       "seconds, meets it at 24.58.")


@figure("t1-04-lab-coins", size=(WIDE, 2.5), panels=2, alt=ALT)
def lab_coins(a, b):
    a.rounded_rect(0, 0, 1.4, 2.0, 0.2, color="ink", width=style.CURVE)
    a.rounded_rect(0.14, 0.14, 1.26, 1.86, 0.12, color="ink", width=style.VECTOR)
    a.polygon([(0.16, 0.2), (1.24, 0.2), (1.24, 1.3), (0.16, 1.3)], fill=tint("accent", 0.85), color=None)
    a.polygon([(0.35, 1.86), (1.05, 1.86), (1.0, 2.2), (0.4, 2.2)], fill=tint("muted", 0.6), color="ink",
              width=style.VECTOR)
    a.path([(0.7, 2.45), (0.7, 0.55)], color="ink", width=2.2)
    a.path([(0.7, 2.45), (0.9, 2.6), (1.5, 2.6)], color="ink", width=style.VECTOR)
    for i, x in enumerate((0.3, 0.52, 0.74, 0.96)):
        for j in range(2 if i % 2 else 3):
            a.polygon([(x, 0.2 + 0.07 * j), (x + 0.2, 0.2 + 0.07 * j), (x + 0.2, 0.25 + 0.07 * j),
                       (x, 0.25 + 0.07 * j)], fill=tint("muted", 0.5), color="ink", width=style.CONSTR)
    a.text((1.5, 2.6), "probe", pos="right")
    a.text((1.3, 1.05), "water", pos="right", gap=6)
    a.text((1.3, 0.3), "coins", pos="right", gap=6)
    a.caption = "the flask"
    f = ph.Frame(b, (0, 300), (19.5, 25), box=(0, 0, 2.3, 2.3))
    f.axes("t", r"\theta", "s", r"^\circ C", xticks=[0, 60, 120, 180, 240, 300], yticks=[20, 21, 22, 23, 24, 25],
           xticklabels=["0", "", "120", "", "240", ""], over=0.15)
    f.curve(lambda t: float(FIT(t)), 120, 300, color="accent", width=style.VECTOR)
    f.curve(lambda t: float(FIT(t)), T0, 120, color="accent", width=style.VECTOR, dash="dashed")
    f.curve(([T0, T0], [19.5, TF]), color="ink", width=style.CONSTR, dash="dashed")
    f.errorbars([t for t, _ in READ], [v for _, v in READ], yerr=STEP / 2, color="ink", r=1.4)
    b.label(f(T0, TF), r"\theta_\mathrm{f}", pos="above left", gap=3)
    b.text(f(T0, 21.0), "coins in", pos="right", gap=3)
    b.caption = "the readings"

"""T1, Chapter 3, fig:hwk-trials. Joule's 40 trials with water, from his Table I of 1850 (real data).

Each row of TABLE is one trial: the total fall of the weights in 20 drops (inches), the warming of the water while the
wheel turned and the warming in the radiation trial with the wheel at rest (degrees Fahrenheit). Each trial is reduced
as in ex:hwk-joule-trial: the weights less the friction of the pulleys (403315 grains), the fall less 0.152 in for the
speed at the floor, plus 16.928 ft-lb for the spring of the cords; the warming less the radiation trial, plus Joule's
0.000934 degrees for the temperature of the room; the water with the can and the wheel, 97470.2 grains. The figure
shows W/(m dT) in J/(kg K) for each trial, their mean (solid), one standard deviation on each side (band) and the
modern value 4186 (dashed). Asserted: the means of Table I, the mean 4165, the spread 77 and trial 27 at 4156.
"""

import statistics as st

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

TABLE = [(1256.96, 0.656, 0.108), (1255.16, 0.657, 0.085), (1253.66, 0.645, 0.077), (1252.74, 0.599, 0.031),
         (1251.81, 0.575, 0.002), (1254.71, 0.562, -0.010), (1254.02, 0.568, 0.004), (1251.22, 0.502, -0.043),
         (1253.92, 0.560, -0.004), (1257.96, 0.560, 0.006), (1258.59, 0.553, 0.000), (1258.71, 0.566, -0.004),
         (1257.91, 0.538, -0.027), (1259.69, 0.581, 0.019), (1259.89, 0.583, 0.025), (1259.64, 0.544, -0.011),
         (1259.64, 0.538, -0.031), (1260.17, 0.621, 0.054), (1262.24, 0.656, 0.077), (1261.94, 0.625, 0.070),
         (1264.07, 0.566, -0.013), (1262.97, 0.542, -0.031), (1264.72, 0.610, 0.044), (1263.94, 0.578, 0.040),
         (1263.49, 0.538, -0.004), (1263.49, 0.583, 0.013), (1263.99, 0.569, 0.004), (1263.99, 0.556, -0.016),
         (1263.31, 0.566, 0.005), (1263.99, 0.620, 0.061), (1263.49, 0.548, -0.012), (1263.49, 0.565, 0.005),
         (1263.49, 0.566, 0.003), (1262.99, 0.545, -0.003), (1262.99, 0.548, -0.035), (1262.99, 0.581, 0.016),
         (1262.99, 0.572, 0.013), (1262.99, 0.561, 0.005), (1262.99, 0.548, -0.008), (1262.99, 0.559, 0.004)]
GRAIN, INCH, G = 64.79891e-6, 0.0254, 9.81
LB, FT = 7000 * GRAIN, 12 * INCH
PULL = 403315 * GRAIN                 # the weights less the friction of the pulleys, kg
SPRING = 16.928 * LB * G * FT         # the work of the cords as they sprang back, J
MASS = 97470.2 * GRAIN                # the water with the can and the wheel, kg
MODERN = 4186


def value(fall, gain, rad):
    work = PULL * G * (fall - 0.152) * INCH + SPRING
    return work / (MASS * (gain - rad + 0.000934) / 1.8)


VALUES = [value(*row) for row in TABLE]
MEAN, SD = st.mean(VALUES), st.stdev(VALUES)
assert len(TABLE) == 40
assert round(st.mean(r[0] for r in TABLE), 4) == 1260.2485 and round(st.mean(r[1] for r in TABLE), 5) == 0.57525
assert round(st.mean(r[2] for r in TABLE), 6) == 0.012975
assert round(MEAN) == 4165 and round(SD) == 77 and round(VALUES[26]) == 4156
assert 4000 < min(VALUES) and max(VALUES) < 4400

ALT = ("A graph of the work per kilogram of water per kelvin, from 4000 to 4400 joules per kilogram per kelvin, for "
       "each of Joule's 40 trials. The dots scatter between about 4020 and 4360. A solid line marks their mean, 4165, "
       "inside a shaded band of one standard deviation, 77, on each side. A dashed line marks the modern value, 4186, "
       "a little above the mean.")


@figure("t1-03-trials", size=(WIDE, 2.4), alt=ALT)
def trials(c):
    f = ph.Frame(c, (0, 41), (4000, 4400), box=(0, 0, 3.4, 2.0))
    f.axes("", "W/(m\\,\\Delta T)", "", "J/(kg\\,K)", xticks=[1, 10, 20, 30, 40],
           yticks=[4000, 4100, 4200, 4300, 4400], over=0.15)
    c.polygon([f(0, MEAN - SD), f(41, MEAN - SD), f(41, MEAN + SD), f(0, MEAN + SD)], fill=tint("muted", 0.85),
              color=None)
    c.path([f(0, MEAN), f(41, MEAN)], color="ink", width=style.VECTOR)
    c.path([f(0, MODERN), f(41, MODERN)], color="muted", width=style.VECTOR, dash="dashed")
    for n, v in enumerate(VALUES, 1):
        f.point(n, v, color="accent", r=1.9)
    c.text(f(41, MEAN), "mean", pos="right", gap=4)
    c.text(f(41, MODERN + 25), "modern", pos="right", gap=4)
    c.text(f(20.5, 4000) + (0, -0.24), "trial", pos="below", gap=0)

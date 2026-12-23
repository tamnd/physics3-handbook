"""T1, Chapter 5, fig:htr-exr-can. Two cans of water that cool, one in still air and one before a fan. Simulated.

T = 20 + 40 exp(-t/tau) with tau = C/(h A), C = 0.33 kg x 4186 J/(kg K) and A = 0.030 m^2, for h = 9 and 27 W/(m^2 K):
tau = 85.3 and 28.4 min. The readings every 5 minutes carry noise of 0.2 K from a fixed seed, rounded to 0.1 K. The
excess is halved after 59 and 20 minutes (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

C, A = 0.33 * 4186, 0.030
TAU = {h: C / (h * A) / 60 for h in (9, 27)}
assert round(TAU[9] * math.log(2)) == 59 and round(TAU[27] * math.log(2)) == 20
ALT = ("Simulated readings of the temperature of two cans of water in a room at 20 degrees Celsius against the time, "
       "from 0 to 120 minutes. Both start at 60 degrees. The can in still air reaches 40 degrees after about 60 "
       "minutes and is near 30 degrees at the end. The can in front of a fan reaches 40 degrees after about 20 minutes "
       "and is close to 20 degrees at the end.")


@figure("t1-05-exr-can", size=(WIDE, 2.6), alt=ALT)
def can(c):
    f = ph.Frame(c, (0, 120), (20, 60), box=(0, 0, 3.3, 2.0))
    f.axes("t", "T", "min", r"^\circ\mathrm{C}", xticks=range(0, 121, 20), yticks=range(20, 61, 10), over=0.15)
    rng = np.random.default_rng(1859)
    for h, col, dash, name, at in ((9, "series1", "solid", "still air", 70), (27, "series2", "dashed", "fan", 48)):
        def temp(t, tau=TAU[h]):
            return 20 + 40 * math.exp(-t / tau)

        f.curve(temp, 0, 120, color=col, dash=dash, width=0.8)
        for t in range(0, 121, 5):
            f.point(t, round(temp(t) + rng.normal(0, 0.2), 1), color=col, r=1.6)
        c.text(f(at, temp(at)), name, pos="above right", gap=4, color=col)

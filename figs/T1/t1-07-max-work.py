"""T1, Chapter 7, fig:sdl-max-work. The most work from a cup of hot water, ex:sdl-max-work.

0.25 kg of water (c = 4186 J/(kg K)) cools from 90 °C to the 20 °C of the room, T0 = 293.15 K. When it has given
out the heat Q, its temperature is T = 363.15 K - Q/(mc), and a reversible engine fed with the next bit of heat
turns the share 1 - T0/T of it into work. The curve is that share against Q, from 0.193 at the start to 0 at
Q = mc (70 K) = 73.3 kJ. The area under it is the most work, mc[(T1 - T0) - T0 ln(T1/T0)] = 7.56 kJ. Asserted: the
heat, the closed form, and that the area by the trapezium rule over the plotted points agrees with it.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

M, C, T1, T0 = 0.25, 4186.0, 363.15, 293.15
MC = M * C
QT = MC * (T1 - T0) / 1000                          # kJ
WMAX = MC * ((T1 - T0) - T0 * math.log(T1 / T0)) / 1000
assert round(QT, 1) == 73.3 and round(WMAX, 2) == 7.56


def share(q):
    """The share 1 - T0/T after the heat q (kJ) has gone out."""
    return 1 - T0 / (T1 - 1000 * q / MC)


N = 400
QS = [QT * i / N for i in range(N + 1)]
AREA = sum(0.5 * (share(QS[i]) + share(QS[i + 1])) * (QS[i + 1] - QS[i]) for i in range(N))
assert abs(AREA - WMAX) < 1e-3 and round(share(0), 3) == 0.193

ALT = ("A graph of the efficiency of a reversible engine, from 0 to 0.2, against the heat given out by the water, "
       "from 0 to 80 kilojoules. The curve starts at 0.193 when the water is at 90 degrees Celsius and falls, "
       "bending a little, to 0 at 73.3 kilojoules, when the water has reached the 20 degrees of the room. The area "
       "under the curve is shaded: it is the most work, 7.56 kilojoules.")


@figure("t1-07-max-work", size=(WIDE, 2.4), alt=ALT)
def max_work(c):
    f = ph.Frame(c, (0, 80), (0, 0.2), box=(0, 0, 3.4, 1.9))
    f.axes("Q", r"1 - T_0/T", "kJ", "", xticks=[0, 20, 40, 60, 80], yticks=[0, 0.05, 0.1, 0.15, 0.2], grid=True,
           over=0.15)
    pts = f.fn(share, 0, QT)
    c.path(list(pts) + [f(QT, 0), f(0, 0)], color=None, fill=tint("accent", 0.75), closed=True)
    f.curve(share, 0, QT, color="accent", width=style.CURVE)
    f.point(0, share(0), r=1.9, color="accent")
    f.point(QT, 0, r=1.9, color="accent")
    c.label(f(0, share(0)), r"90\,^\circ\mathrm{C}", pos="right", gap=5)
    c.label(f(QT, 0), r"20\,^\circ\mathrm{C}", pos="above right", gap=3)
    c.label(f(20, 0.06), r"W_\mathrm{max} = 7.56\,\mathrm{kJ}", pos="center", halo=True)

"""F4, Chapter 4, fig:dlt-opening. A pencil taps a glass: the force of the tap and the ring that follows.

(a) A sketch: a wine glass, a pencil whose point touches the rim, and a phone a short way off. (b) A model of the
force: half a sine of length tau = 0.10 ms with the impulse J = 0.010 N s, so the peak pi J/(2 tau) = 157.08 N
(asserted, and the area asserted by the trapezoid rule). (c) A model of the ring: a tone of 880 Hz whose amplitude
falls as exp(-t/0.40 s), drawn over one second as its envelope (the band between -exp(-t/T) and exp(-t/T)). (d) The
first 5 ms of the same ring, exp(-t/T) sin(2 pi 880 t), with its 4.4 cycles.
"""

import math

import numpy as np
from _f4_04 import halfsine, running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

J, TAU = 0.010, 0.10e-3
F0 = math.pi * J / (2 * TAU)
assert round(F0, 2) == 157.08
T = np.linspace(-0.05e-3, 0.25e-3, 3001)
FT = halfsine(T, TAU, J)
assert abs(running(T, FT)[-1] - J) < 1e-7
NU, TD = 880.0, 0.40
TE = np.linspace(0, 1.0, 401)
ENV = np.exp(-TE / TD)
TS = np.linspace(0, 5e-3, 1001)
RING = np.exp(-TS / TD) * np.sin(2 * math.pi * NU * TS)

ALT = ("(a) A sketch of a wine glass on its stem, with the point of a pencil touching its rim and a phone a short "
       "way off. (b) A graph of the force of the tap against time in milliseconds: a single hump shaped as half a "
       "sine, rising from 0 to about 157 newtons and back to 0 within 0.1 milliseconds. (c) A graph of the ring over "
       "one second: a shaded band between two curves that start at plus and minus 1 and close in towards 0, falling "
       "by e in 0.4 seconds. (d) A graph of the first 5 milliseconds of the ring: a sine wave of 880 hertz with about "
       "four and a half cycles, its height slowly falling.")


@figure("f4-04-opening", size=(FULL, 3.3), panels=4, cols=2, share=False, alt=ALT)
def opening(a, b, c, d):
    a.view(-1.3, 2.9, -1.35, 1.35)
    bowl = [(0.8 * math.sin(u), 0.95 - 0.95 * (1 - math.cos(u)) ** 0.8) for u in np.linspace(-1.35, 1.35, 61)]
    a.path(bowl, color="ink", width=style.CURVE)
    a.path([(0.0, bowl[30][1] - 0.02), (0.0, -0.95)], color="ink", width=style.CURVE)
    a.path([(-0.45, -1.0), (0.45, -1.0)], color="ink", width=style.CURVE)
    rim = bowl[-1]
    a.path([(rim[0] + 0.05, rim[1] + 0.05), (rim[0] + 0.95, rim[1] + 0.55)], color="accent", width=2.2)
    a.text((rim[0] + 0.85, rim[1] + 0.25), "pencil")
    a.region([(1.9, -0.75), (2.5, -0.75), (2.5, 0.35), (1.9, 0.35)], color="muted", k=0.8, edge="ink")
    a.text((2.2, -0.98), "phone")
    a.text((0.0, -1.25), "glass")
    a.caption = "the tap"

    f = ph.Frame(b, (-0.05, 0.25), (0, 175), box=(0, 0, 2.3, 1.2))
    f.axes("t", "F", "ms", "N", xticks=[0, 0.1, 0.2], yticks=[0, 50, 100, 150], grid=False)
    f.curve((T * 1e3, FT), color="accent", width=style.CURVE)
    b.caption = "the force of the tap"

    g = ph.Frame(c, (0, 1.0), (-1.1, 1.1), box=(0, 0, 2.3, 1.2))
    g.axes("t", "p/p_0", "s", "", xticks=[0, 0.5, 1.0], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    c.region([g(x, y) for x, y in zip(TE, ENV)] + [g(x, -y) for x, y in zip(TE[::-1], ENV[::-1])], color="accent",
             k=0.8)
    g.curve((TE, ENV), color="accent", width=style.VECTOR)
    g.curve((TE, -ENV), color="accent", width=style.VECTOR)
    c.caption = "the ring, over one second"

    h = ph.Frame(d, (0, 5.0), (-1.1, 1.1), box=(0, 0, 2.3, 1.2))
    h.axes("t", "p/p_0", "ms", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    d.path([h(0, 0.0), h(5.0, 0.0)], color="muted", width=style.GRID)
    h.curve((TS * 1e3, RING), color="accent", width=style.CURVE)
    d.caption = "its first five milliseconds"

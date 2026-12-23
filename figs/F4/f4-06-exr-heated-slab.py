"""F4, Chapter 6, fig:pde-exr-heated-slab. A slab that makes its own heat (exr:pde-heated-slab).

A slab L = 0.60 m thick with k = 1.4 W/(m K) releases p = 500 W/m^3, and both faces are held at 20 C. Poisson's
equation k T'' = -p gives T = 20 C + (p/2k) x (L - x) (accent): a parabola with its peak 20 + p L^2/(8k) = 36.071 C
in the middle (dot), and the flux p L/2 = 150 W/m^2 out of each face (accent arrows, asserted).
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, K, P, TF = 0.60, 1.4, 500.0, 20.0
X = np.linspace(0.0, L, 241)
T = TF + P / (2 * K) * X * (L - X)
PEAK = TF + P * L ** 2 / (8 * K)
assert round(PEAK, 3) == 36.071 and abs(T.max() - PEAK) < 1e-9 and round(P * L / 2, 9) == 150.0
assert abs(K * P / (2 * K) * L - 150.0) < 1e-9       # k |T'(0)| = k (p/2k) L

ALT = ("A graph of temperature against the depth in a slab 60 centimetres thick, shaded grey. A coloured arch "
       "rises from 20 degrees at each face to a peak of about 36 degrees in the middle, marked with a dot. Two "
       "coloured arrows at the faces point out of the slab, each labelled 150 watts per square metre.")


@figure("f4-06-exr-heated-slab", size=(WIDE, 1.75), alt=ALT)
def slab(c):
    f = ph.Frame(c, (-30, 90), (0, 45), box=(0, 0, 3.4, 1.5))
    c.region([f(0, 0), f(60, 0), f(60, 45), f(0, 45)], color="muted", k=0.85)
    f.axes("x", "T", "cm", "°C", xticks=[0, 30, 60], yticks=[0, 10, 20, 30, 40], grid=False, yat=-30)
    for x in (0, 60):
        c.path([f(x, 0), f(x, 45)], color="ink", width=style.AXIS)
    f.curve((100 * X, T), color="accent", width=style.CURVE)
    f.point(30, PEAK, r=1.8)
    c.label(f(30, PEAK), "36.07\\,\\mathrm{°C}", pos="above", size="small", gap=3)
    c.arrow(f(-2, 8), f(-22, 8), color="accent", width=style.VECTOR)
    c.arrow(f(62, 8), f(82, 8), color="accent", width=style.VECTOR)
    c.label(f(-12, 8), "150\\,\\mathrm{W/m^2}", pos="above", size="small", gap=2)
    c.label(f(72, 8), "150\\,\\mathrm{W/m^2}", pos="above", size="small", gap=2)

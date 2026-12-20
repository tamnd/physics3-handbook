"""M2, Chapter 5, fig:chn-omega-n. omega_n/omega_0 = 2 sin(n pi/(2(N + 1))) (eq:chn-omega-n) for N = 5, 10 and 50,
against x = n/(N + 1): all lie on 2 sin(pi x/2). The dashed line is the slope at the origin, pi x."""

import math

import numpy as np

from _m2_05 import S1, S2, S3, omega
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of omega n over omega 0, from 0 to 2, against n over N plus 1, from 0 to 1. A solid curve rises "
       "from the origin and bends over to 2 at 1. The points of the chains of 5 masses (large dots), 10 masses "
       "(open circles) and 50 masses (small dots) all lie on it. A dashed straight line from the origin, its slope "
       "there, leaves the curve above about 0.3 and passes 2 near 0.64. A thin horizontal line marks 2.")


@figure("m2-05-omega-n", size=(FULL * 0.8, 2.6), alt=ALT)
def omega_n(c):
    f = ph.Frame(c, (0, 1), (0, 2.3), box=(0, 0, 3.6, 2.2))
    f.axes(r"n/(N + 1)", r"\omega_n/\omega_0", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1, 1.5, 2],
           grid=False)
    c.path([f(0, 2), f(1, 2)], color="muted", width=style.CONSTR)
    f.curve(lambda x: math.pi * x, 0, 2.3 / math.pi, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda x: 2 * math.sin(math.pi * x / 2), 0, 1, color="ink", width=style.VECTOR)
    for N, col, kw in ((50, S3, dict(r=1.1)), (10, S2, dict(r=2.4, hollow=True)), (5, S1, dict(r=2.6))):
        for n in range(1, N + 1):
            f.point(n / (N + 1), omega(n, N), color=col, **kw)
    c.label(f(0.5, 1.57), r"\pi x", pos="left")
    c.label(f(0.92, 1.86), r"2\sin(\pi x/2)", pos="below")
    lx = 2.55
    for k, (N, col, kw) in enumerate(((5, S1, dict(r=2.6)), (10, S2, dict(r=2.4, hollow=True)),
                                      (50, S3, dict(r=1.1)))):
        y = 0.95 - 0.28 * k
        c.point((lx, y), color=col, **kw)
        c.label((lx + 0.08, y), f"N = {N}", pos="right")

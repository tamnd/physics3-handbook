"""M2, Chapter 5, fig:chn-ring. (a) A ring of eight blocks and eight springs, with the travelling mode p = 1 at one
instant: block j is displaced along the ring by cos(2 pi j/8) (arrows). (b) The eight modes of the ring on
omega/omega_0 = 2|sin(ka/2)|, at ka = 2 pi p/8 for p = -3 to 4: omega/omega_0 = 0, 0.765 (two), 1.414 (two),
1.848 (two), 2."""

import math

import numpy as np

from _m2_05 import dispersion
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two drawings. a: eight blocks on a circle, joined by eight springs along the circle. Arrows along the circle "
       "show the displacement of each block: longest forward at one block, shorter at its neighbours, zero at the "
       "blocks a quarter turn away, and backward on the far side. b: the curve omega over omega 0 equals 2 times "
       "the absolute sine of k a over 2, for k a from minus pi to pi, with eight dots at k a equals 2 pi p over 8, p "
       "from minus 3 to 4. The dot at 0 and the dot at pi, at 2, are single; the other six come in pairs at plus "
       "and minus k a, with the same frequency.")

M = 8


@figure("m2-05-ring", size=(FULL, 2.4), panels=2, alt=ALT)
def ring(a, b):
    R = 1.0
    a.view(-1.55, 1.55, -1.45, 1.45)
    ang = [2 * math.pi * j / M for j in range(M)]
    for j in range(M):
        t0, t1 = ang[j] + 0.17, ang[j] + 2 * math.pi / M - 0.17
        ph.spring(a, (R * math.cos(t0), R * math.sin(t0)), (R * math.cos(t1), R * math.sin(t1)), coils=3,
                  width=0.09, lead=0.03)
    for j in range(M):
        t = ang[j]
        p = (R * math.cos(t), R * math.sin(t))
        ph.block(a, p, 0.22, 0.16, angle=math.degrees(t) + 90)
        s = 0.55 * math.cos(t)
        if abs(s) > 1e-9:
            tan = (-math.sin(t), math.cos(t))
            q = (1.28 * p[0], 1.28 * p[1])
            d = (0.5 * s * tan[0], 0.5 * s * tan[1])
            a.arrow((q[0] - d[0], q[1] - d[1]), (q[0] + d[0], q[1] + d[1]), color="accent", width=style.VECTOR)
    f = ph.Frame(b, (-math.pi, math.pi), (0, 2.4), box=(-1.6, 0, 1.6, 2.2))
    f.axes("ka", r"\omega/\omega_0", xticks=[-math.pi, -math.pi / 2, 0, math.pi / 2, math.pi],
           xticklabels=[r"-\pi", r"-\pi/2", "0", r"\pi/2", r"\pi"], yticks=[0, 1, 2], yat=0, grid=False,
           over=(0.3, 0.2))
    xs = np.linspace(-math.pi, math.pi, 401)
    f.curve((xs, dispersion(xs)), color="ink", width=style.VECTOR)
    for p in range(-3, 5):
        ka = 2 * math.pi * p / M
        f.point(ka, float(dispersion(ka)), color="accent", r=2.6)
    b.label(f(2 * math.pi / M, float(dispersion(2 * math.pi / M))), "p = 1", pos="right")
    b.label(f(-2 * math.pi / M, float(dispersion(2 * math.pi / M))), "p = -1", pos="left")

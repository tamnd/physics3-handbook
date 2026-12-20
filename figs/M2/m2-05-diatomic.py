"""M2, Chapter 5, fig:chn-diatomic. A chain of masses m and 2m in turn, springs kappa, cell 2a: the acoustic and
optical branches omega^2/omega_0^2 = 3/2 -+ sqrt(9/4 - 2 sin^2(ka)), from the program `chain` (dispersion.csv,
columns acoustic and optical, for ka from 0 to pi/2, mirrored to negative ka). The dots are the 40 modes of a ring of
20 cells, ka = pi p/20, p = -9 to 10. The gap from omega_0 to sqrt 2 omega_0 = 1.414 omega_0 is shaded. The dashed
curve is the uniform chain of masses m, 2|sin(ka/2)|."""

import math

import numpy as np

from _m2_05 import table
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A graph of omega over omega 0, from 0 to 1.8, against k a from minus pi over 2 to pi over 2, the edges of "
       "the zone of a cell 2 a long. The lower branch rises from 0 at the centre to 1 at both edges. The upper "
       "branch starts at 1.732 at the centre and falls to 1.414 at both edges. Dots lie on both branches, twenty on "
       "each. A shaded band between 1 and 1.414, the gap, holds no dot. A dashed curve, the uniform chain of "
       "masses m, rises from 0 to 1.414 at the edges, above the lower branch.")


def branch(ka, sign):
    s = np.sin(np.asarray(ka, float))
    return np.sqrt(1.5 + sign * np.sqrt(2.25 - 2 * s * s))


@figure("m2-05-diatomic", size=(FULL * 0.85, 2.8), alt=ALT)
def diatomic(c):
    d = table("dispersion.csv")
    h = math.pi / 2
    f = ph.Frame(c, (-h, h), (0, 1.95), box=(0, 0, 3.6, 2.4))
    f.axes("ka", r"\omega/\omega_0", xticks=[-h, 0, h], xticklabels=[r"-\pi/2", "0", r"\pi/2"],
           yticks=[0, 0.5, 1, 1.414, 1.732], yticklabels=["0", "0.5", "1", "1.414", "1.732"], grid=False, yat=-h)
    c.path([f(-h, 1), f(h, 1), f(h, math.sqrt(2)), f(-h, math.sqrt(2))], color=None, closed=True,
           fill=tint("accent", 0.85))
    m = d["qa"] <= h + 1e-9
    qa = d["qa"][m]
    for col in ("acoustic", "optical"):
        y = d[col][m]
        f.curve((np.r_[-qa[::-1], qa[1:]], np.r_[y[::-1], y[1:]]), color="ink", width=style.VECTOR)
    xs = np.linspace(-h, h, 201)
    f.curve((xs, 2 * np.abs(np.sin(xs / 2))), color="muted", width=style.CTRL, dash="dashed")
    for p in range(-9, 11):
        ka = math.pi * p / 20
        for sg in (-1, 1):
            f.point(ka, float(branch(ka, sg)), color="accent", r=1.6)
    c.text(f(0, 1.2), "gap", pos="center")
    c.text(f(0.45, 0.25), "lower branch", pos="right")
    c.text(f(0.25, 1.82), "upper branch", pos="right")

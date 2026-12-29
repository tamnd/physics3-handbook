"""Q3, Chapter 1, fig:sym-film. A bunch of five electrons in an electric and a magnetic field. After 1.5 ns all velocities are turned round.
Velocities 1 mm/ns, lengths in mm.
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG  # noqa: E402

QM = 1.75882001e-4                             # charge over mass of the electron: (mm/ns^2) per (V/m), and (rad/ns) per (uT)
PUSH, TURN, T = QM * 5700, QM * -4500, 1.5     # 57 V/cm and 4.5 mT
STARTS = [cmath.exp(1j * t * DEG) for t in (60, 85, 110, 135, 160)]


def go(z, v, w, t):
    """Place and velocity after the time t, with the push along x and the turning rate w, exact."""
    if abs(w) < 1e-12:
        return z + v * t + PUSH * t * t / 2, v + PUSH * t
    d, e = PUSH / (1j * w), cmath.exp(1j * w * t)
    return z + (v + d) * (e - 1) / (1j * w) - d * t, (v + d) * e - d


def miss(w1, w2):
    out = []
    for v in STARTS:
        z, u = go(0, v, w1, T)
        out.append(abs(go(z, -u, w2, T)[0]))
    return out


assert max(miss(0, 0)) < 1e-9 and max(miss(TURN, -TURN)) < 1e-9 and min(miss(TURN, TURN)) > 0.8
ALT = ("Three pictures. In each of them five wide grey lines leave one point in a fan, bend to the right and end in dark dots. Picture a: thin red lines run on the grey lines "
       "back to the start. Picture b: the grey lines bend more. The red lines leave the dots on other paths and end in five "
       "different places away from the start. Picture c: the grey lines are the same as in b, and the red lines run on them back to the start.")


@figure("q3-01-film", size=(FULL, 2.7), panels=3, share=True, alt=ALT)
def film(*cs):
    for c, w1, w2, words in zip(cs, (0, TURN, TURN), (0, TURN, -TURN), ("no magnetic field", "the field stays", "the field reversed"), strict=True):
        for v in STARTS:
            out = [go(0, v, w1, T * i / 60) for i in range(61)]
            c.path([(z.real, z.imag) for z, _ in out], color="light", width=4.5 * style.CURVE)
        for v in STARTS:
            z, u = go(0, v, w1, T)
            way = [go(z, -u, w2, T * i / 60)[0] for i in range(61)]
            c.path([(q.real, q.imag) for q in way], color="accent", width=style.VECTOR)
            m = 24 if w1 != w2 or not w1 else 30
            c.arrow((way[m].real, way[m].imag), (way[m + 4].real, way[m + 4].imag), color="accent", width=style.VECTOR)
            c.point((z.real, z.imag), color="ink")
            if w1 == w2 and w1:
                c.point((way[-1].real, way[-1].imag), color="accent")
        c.point((0, 0), color="ink", hollow=True, r=2.6)
        c.caption = words
        c.view(-0.9, 2.7, -0.7, 2.9)
    cs[0].segment((1.4, -0.3), (2.4, -0.3), color="ink", width=style.VECTOR)
    cs[0].label((1.9, -0.3), r"1\ \text{mm}", pos="below", size="footnotesize", gap=3)

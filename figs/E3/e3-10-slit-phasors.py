"""E3, Chapter 10, fig:dif-slit-phasors. The phasors of the strips of a slit, tip to tail. The slit is cut into
N = 20 strips; each sends a phasor of length E_0 / N (E_0 = 1, the field straight ahead), and each phasor is turned
from the one before by 2 beta / N, so that the chain, of length E_0, turns in all through 2 beta (the first phasor
is horizontal, and all panels start at the same point and share one scale). The sum, from the start of the chain
to its end, is drawn in the accent with its length, the field of eq:dif-slit, E = E_0 sin(beta)/beta:
(a) beta = pi/2: half a circle, sum 2/pi = 0.637 E_0;
(b) beta = pi: a full circle, sum 0;
(c) beta = 3 pi/2: one and a half turns, sum 2/(3 pi) = 0.212 E_0 (all three asserted).
The drawn chain of 20 phasors has the sum sin(beta) / (N sin(beta/N)), within 0.003 of these (asserted); the
printed lengths are those of the slit. In (c) the last half turn would lie on the first; it is drawn pulled in
towards the centre of the circle by at most 0.12 of the radius (the pull is zero at its two ends, so the end of the
chain and the sum stay exact), so that both turns show.
"""

import cmath
import math

import numpy as np

from _e3_10 import W
from phb.figlib import figure, style

N = 20
BETAS = [(math.pi / 2, r"\pi/2", r"0.637E_0"), (math.pi, r"\pi", None), (1.5 * math.pi, r"3\pi/2", r"0.212E_0")]
for _b, _t, _s in BETAS:
    _sum = abs(sum(cmath.exp(1j * k * 2 * _b / N) for k in range(N))) / N
    assert abs(_sum - abs(math.sin(_b) / _b)) < 0.003
assert round(2 / math.pi, 3) == 0.637 and round(2 / (3 * math.pi), 3) == 0.212 and abs(math.sin(math.pi)) < 1e-15
PULL = 0.12
WIN = (-0.42, 0.62, -0.17, 0.72)

ALT = ("Three panels of short arrows drawn tip to tail, 20 in each chain, all starting at the same point with the "
       "first arrow pointing to the right. (a) At beta = pi/2 the chain bends into half a circle that ends straight "
       "above the start; the sum, an arrow from the start to the end, has the length 0.637 E 0. (b) At beta = pi "
       "the chain closes into a full circle, and the sum is zero. (c) At beta = 3 pi/2 the chain curls round one "
       "and a half times into a smaller circle and ends above the start; the sum has the length 0.212 E 0.")


def chain(beta):
    """The points of the chain: z_0 = 0, z_{k+1} = z_k + e^{i k 2 beta / N} / N."""
    z = [0j]
    for k in range(N):
        z.append(z[-1] + cmath.exp(1j * k * 2 * beta / N) / N)
    return z


def pull(zs, beta):
    """Pull the points past one full turn towards the centre of the circle through the chain, by PULL R sin(pi s),
    with s from 0 to 1 along the last half turn."""
    d = 2 * beta / N
    kt = 2 * math.pi / d                        # the phasors in one full turn
    if kt >= N:
        return zs
    centre = complex(1 / (2 * N), 1 / (2 * N) / math.tan(d / 2))
    out = list(zs)
    for k in range(math.ceil(kt), N + 1):
        s = (k - kt) / (N - kt)
        out[k] = centre + (zs[k] - centre) * (1 - PULL * math.sin(math.pi * s))
    return out


def pt(z):
    return np.array([z.real, z.imag])


@figure("e3-10-slit-phasors", size=(W(1.0), 1.75), panels=3, share=True, alt=ALT)
def slit_phasors(*cs):
    for c, (beta, btex, stex) in zip(cs, BETAS):
        c.view(*WIN)
        zs = pull(chain(beta), beta)
        for k in range(N):
            c.arrow(pt(zs[k]), pt(zs[k + 1]), color="ink", width=style.CTRL)
        end = pt(zs[-1])
        if stex:
            c.arrow((0.0, 0.0), end, color="accent", width=style.CURVE)
            left = min(min(z.real for z in zs), end[0] / 2) - 0.02    # clear of the chain
            c.label((left, end[1] / 2), stex, pos="left", color="accent", gap=3)
        else:
            c.text((0.0, 0.0), "sum $= 0$", pos="below", gap=4, color="accent")
        c.point((0.0, 0.0), r=1.5)
        c.caption = rf"$\beta = {btex}$"

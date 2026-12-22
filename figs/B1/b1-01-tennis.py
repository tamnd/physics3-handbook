"""B1, Chapter 1, fig:kck-tennis. A flat drive and a topspin drive, seen from the side, computed by RK4 with the
equations of motion of the text: a tennis ball (m = 0.057 kg, d = 0.066 m, C_D = 0.5) hit at 30 m/s from 1.0 m above
the baseline. The flat drive has no spin; the topspin drive has C_L = 0.2 with the Magnus force downward, a model
value. The net is 0.914 m high at the centre, 11.89 m from the baseline, and the court is 23.77 m long (ITF Rule 1).
A drive is in if its centre passes the net 0.947 m high or more (net plus radius) and lands no farther than 23.77 m.
The asserts check the windows of elevation of the text, found by bisection, and the two paths drawn."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import fly, kick_rhs, start  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, CD, V0, Z0, NET_X, NET_H, COURT = 0.057, 0.066, 0.5, 30.0, 1.0, 11.89, 0.914, 23.77
FLAT = kick_rhs(M, D, CD, 0.0)
TOP = kick_rhs(M, D, CD, 0.2, spin_axis=(0.0, 1.0, 0.0))


def path(f, el, h=2e-3):
    return fly(f, start(V0, el, z0=Z0), h=h)


def net_z(p):
    return float(np.interp(NET_X, p[:, 0], p[:, 2]))


def solve(g, lo, hi, n=12):
    """The elevation in [lo, hi] where the increasing function g crosses zero, by bisection."""
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return 0.5 * (lo + hi)


# The height at the net and the length of the drive both grow with the elevation in this range: the window runs
# from the elevation that clears the net to the elevation that lands on the baseline.
W_FLAT = (solve(lambda el: net_z(path(FLAT, el)) - NET_H - D / 2, 0, 16),
          solve(lambda el: path(FLAT, el)[-1, 0] - COURT, 0, 16))
W_TOP = (solve(lambda el: net_z(path(TOP, el)) - NET_H - D / 2, 0, 16),
         solve(lambda el: path(TOP, el)[-1, 0] - COURT, 0, 16))
assert abs(W_FLAT[0] - 4.1) < 0.06 and abs(W_FLAT[1] - 7.8) < 0.06, W_FLAT
assert abs(W_TOP[0] - 6.55) < 0.06 and abs(W_TOP[1] - 12.9) < 0.06, W_TOP

P_FLAT, P_TOP = path(FLAT, 5.0, 1e-3), path(TOP, 9.0, 1e-3)
assert abs(net_z(P_FLAT) - 1.14) < 0.01 and abs(P_FLAT[-1, 0] - 19.65) < 0.05
assert abs(net_z(P_TOP) - 1.46) < 0.01 and abs(P_TOP[-1, 0] - 19.46) < 0.05

ALT = ("A side view of a tennis court: the height in metres, from 0 to 2, against the distance from the baseline "
       "in metres, from 0 to 24. The net stands 0.914 metres high at 11.89 metres and the far baseline is at 23.77 "
       "metres. Two curves start 1 metre up at the left. The flat drive, dashed, leaves at 5 degrees, passes about "
       "1.1 metres over the ground at the net and lands near 19.6 metres. The topspin drive, solid, leaves at 9 "
       "degrees, rises higher, passes the net at about 1.5 metres, then dips more steeply and lands at about the "
       "same place.")


@figure("b1-01-tennis", size=(4.4, 2.3), aspect="auto", alt=ALT)
def tennis(c):
    ph.plot_frame(c, 0, 24, 0, 2, x="x", xunit="m", y="z", yunit="m", xticks=[0, 5, 10, 15, 20],
                  yticks=[0, 0.5, 1, 1.5, 2])
    c.segment((NET_X, 0), (NET_X, NET_H), color="ink", width=1.4)
    c.text((NET_X, NET_H), "net", pos="below right")
    c.segment((COURT, 0), (COURT, 0.3), color="ink", width=1.4)
    c.text((COURT, 0.3), "baseline", pos="above left")
    c.curve([(p[0], p[2]) for p in P_FLAT], color="series2", dash="dashed")
    c.curve([(p[0], p[2]) for p in P_TOP], color="series1")
    c.text((5.5, float(np.interp(5.5, P_TOP[:, 0], P_TOP[:, 2]))), "topspin", pos="above left")
    c.text((6.5, float(np.interp(6.5, P_FLAT[:, 0], P_FLAT[:, 2]))), "flat", pos="below right")

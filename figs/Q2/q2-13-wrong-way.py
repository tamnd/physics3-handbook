"""Q2, Chapter 13, fig:tdp-wrong-way. A push along a line at resonance, with both turning parts and with the right one only.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near, rabi  # noqa: E402


def both(om, periods, steps=60):
    """P_2 at the ends of the steps for a push along a line, by the rule of Runge and Kutta; the time in periods of the push."""
    def slope(t, b):
        k = -1j * math.pi * om * (1 + math.cos(4 * math.pi * t)), -math.pi * om * math.sin(4 * math.pi * t)
        p, q = k[0] + k[1], k[0] - k[1]
        return p * b[1], q * b[0]
    b, h, out = (1 + 0j, 0j), 1 / steps, [(0, 0.0)]
    for i in range(round(periods * steps)):
        t = i * h
        k1 = slope(t, b)
        k2 = slope(t + h / 2, [x + h / 2 * k for x, k in zip(b, k1)])
        k3 = slope(t + h / 2, [x + h / 2 * k for x, k in zip(b, k2)])
        k4 = slope(t + h, [x + h * k for x, k in zip(b, k3)])
        b = [x + h / 6 * (p + 2 * q + 2 * r + s) for x, p, q, r, s in zip(b, k1, k2, k3, k4)]
        out.append((t + h, abs(b[1]) ** 2))
    assert near(abs(b[0]) ** 2 + abs(b[1]) ** 2, 1, 5)
    return out


WEAK, HARD = both(0.04, 30, 32), both(0.3, 5)
assert max(abs(p - rabi(0.04, 0, 2 * math.pi * t)) for t, p in WEAK) < 0.011
assert 0.05 < max(abs(p - rabi(0.3, 0, 2 * math.pi * t)) for t, p in HARD) < 0.1
ALT = ("Two graphs of the probability of state 2 against the time in periods of the push. Picture a, the weak push, from 0 to 30 periods: a red curve goes "
       "from 0 to 1 at 12.5 and back to 0 at 25. The black curve lies on it with tiny ripples. Picture b, the strong push, from 0 to 5 periods: "
       "the red curve has its tops at 1.7 and 5. The black curve goes the same way with large steps, two in each period.")


@figure("q2-13-wrong-way", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def wrong(a, b):
    for c, om, data, end, ticks in ((a, 0.04, WEAK, 30, (0, 10, 20, 30)), (b, 0.3, HARD, 5, range(6))):
        f = ph.Frame(c, (0, end), (0, 1.1), box=(0, 0, 4.4, 3.2))
        f.axes("t/T", "P_2", "", "", xticks=ticks, yticks=(0, 0.5, 1), over=(0.2, 0.15))
        f.curve(lambda t, om=om: rabi(om, 0, 2 * math.pi * t), color="accent", n=120)
        c.path([f(t, p) for t, p in data[::2]], color="ink", width=style.VECTOR)
    a.caption, b.caption = r"$\Omega = 0.04\,\omega_0$", r"$\Omega = 0.3\,\omega_0$"

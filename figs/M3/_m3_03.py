"""M3, Chapter 3: the shared numbers and drawings of the figures of Hamilton's principle.

The throw of @ex:act-throw: a ball of m = 0.15 kg goes from one hand to another 4.0 m away, at the same height, in
T = 1.0 s, so v_x = 4.0 m/s. Its height is z(t) = (g/2) t (T - t), and the trial paths are z_a = a z. The oscillator of
@ex:act-oscillator has m = 1.0 kg and omega_0 = pi rad/s (a period of 2.0 s). The asserts check the numbers of the
text.
"""

from __future__ import annotations

import math

import numpy as np

G = 9.81                      # m/s^2, the g of the book
M = 0.15                      # kg, the ball
T = 1.0                       # s, the time of the throw
D = 4.0                       # m, the distance between the hands
VX = D / T                    # m/s
W0 = math.pi                  # rad/s, the oscillator
HBAR = 1.054571817e-34        # J s


def z_true(t):
    """The height of the true throw at the time t (s), in metres."""
    return 0.5 * G * t * (T - t)


def action(a):
    """The action of the path z_a of @eq:act-throw, in J s."""
    return 0.5 * M * VX ** 2 * T + M * G ** 2 * T ** 3 / 24 * (a * a - 2 * a)


def bend_rise(eps):
    """The rise of the action for the sine bend eps sin(pi t/T) of the true throw, @eq:act-sine-bend."""
    return math.pi ** 2 * M * eps ** 2 / (4 * T)


def osc_bend(n, tt, m=1.0, w0=W0):
    """Delta S_n / eps^2 of @eq:act-osc-bend for the oscillator, over a path that lasts tt seconds."""
    return m * tt / 4 * (n * n * math.pi ** 2 / tt ** 2 - w0 ** 2)


assert abs(z_true(T / 2) - 1.226) < 1e-3 and abs(0.5 * G * T - 4.905) < 1e-3
assert abs(action(1) - 0.599) < 1e-3 and abs(action(0) - 1.20) < 1e-9 and abs(action(0.5) - 0.749) < 1e-3
assert abs(bend_rise(0.1) - 0.0037) < 1e-4 and abs(bend_rise(0.5) - 0.0925) < 1e-3
assert abs(osc_bend(1, 0.8) - 1.110) < 1e-3 and abs(osc_bend(2, 0.8) - 10.36) < 0.01
assert abs(osc_bend(1, 1.2) + 0.9047) < 1e-3 and abs(osc_bend(2, 1.2) - 5.264) < 1e-3


def hands_person(c, hand, facing=1, h=1.7):
    """A stick person whose front hand is at `hand`; facing = 1 looks to the right, -1 to the left. The person of
    phb faces right; for the left-facing one the arm points back over the body."""
    from phb.figlib import physics as ph
    arm = 30.0 if facing > 0 else 150.0
    a = math.radians(arm)
    feet = (hand[0] - 0.32 * h * math.cos(a), hand[1] - 0.73 * h - 0.32 * h * math.sin(a))
    got = ph.person(c, feet, h=h, arm=arm)
    assert np.hypot(*(np.asarray(got) - np.asarray(hand))) < 1e-9
    return feet

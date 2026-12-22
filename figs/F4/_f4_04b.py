"""F4, Chapter 4, part 2: the shared tools of the figures of the impulse response.

- MODE: the model mode of ex:dlt-kick-ring, m = 0.10 kg, f0 = 880 Hz, Q = 50, with omega_0, gamma = omega_0/2Q and
  omega_d = sqrt(omega_0^2 - gamma^2);
- ring(t, m, w0, q): the impulse response h(t) = Theta(t) exp(-gamma t) sin(omega_d t)/(m omega_d) of
  eq:dlt-impulse-response;
- ring_v(t, m, w0, q): its slope, the velocity after a unit kick;
- step_resp(t, m, w0, q): the running integral s(t) of h, the answer to a unit step of force.
"""

from __future__ import annotations

import math

import numpy as np


def rates(w0, q):
    g = w0 / (2 * q)
    return g, math.sqrt(w0 * w0 - g * g)


def ring(t, m, w0, q):
    t = np.asarray(t, float)
    g, wd = rates(w0, q)
    tp = np.clip(t, 0, None)
    return np.where(t > 0, np.exp(-g * tp) * np.sin(wd * tp) / (m * wd), 0.0)


def ring_v(t, m, w0, q):
    t = np.asarray(t, float)
    g, wd = rates(w0, q)
    tp = np.clip(t, 0, None)
    return np.where(t > 0, np.exp(-g * tp) * (np.cos(wd * tp) - g / wd * np.sin(wd * tp)) / m, 0.0)


def step_resp(t, m, w0, q):
    t = np.asarray(t, float)
    g, wd = rates(w0, q)
    tp = np.clip(t, 0, None)
    s = (1 - np.exp(-g * tp) * (np.cos(wd * tp) + g / wd * np.sin(wd * tp))) / (m * w0 * w0)
    return np.where(t > 0, s, 0.0)


M, F0, Q = 0.10, 880.0, 50.0
W0 = 2 * math.pi * F0
GAMMA, WD = rates(W0, Q)

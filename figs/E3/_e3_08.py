"""E3, Chapter 8: the shared models of the figures of coherence (the white LED and the random-jump phase).

- the white LED: a spectrum in wavelength made of two Gaussians, each normalised to area 1 on the grid LED_LAM
  (300 to 900 nm in steps of 0.5 nm) and then weighted, a blue peak of the chip at 450 nm, 20 nm FWHM, with 0.35 of
  the power, and a broad peak of the phosphor at 560 nm, 120 nm FWHM, with 0.65 of the power (led_s, area 1);
  led_irr(d) is the irradiance at the centre of a Michelson against the move d (um) of one mirror (path difference
  2 d), I(d) = sum over lambda of s(lambda) (1 + cos(4 pi d / lambda)) / 2 times the step, so I(0) = 1 and far from
  equal paths I = 1/2 (asserted at d = 0 and |d| = 20 um, to 1e-3);
- led_fringe_rgb(x): the colour of the LED light at the path difference x (nm), the LED spectrum on LAMS of _e3_07
  times (1 + cos(2 pi x / lambda)) / 2, white balanced to the LED itself (each linear sRGB channel divided by its
  value for the LED light), so equal paths are white and a long path difference is a grey of 1/2;
- jumps(rng, t_end, tau0): the random-jump model of lamp light: the phase keeps its value between jumps and takes a
  new value, uniform in [0, 2 pi), at each jump; the times between jumps are exponential with mean tau0 (so the jumps
  are a Poisson process). It gives the jump times (the first is 0, the start) and the phases after them;
  phase_at(t, times, phases): the phase at the times t.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_07 import CMF, LAMS, XYZ_TO_RGB, _encode, hexcol  # noqa: F401

# ---------------------------------------------------------------------------------------------- the white LED
LED_LAM = np.arange(300.0, 900.0 + 0.25, 0.5)
DLAM = 0.5
BLUE = (450.0, 20.0, 0.35)          # centre (nm), FWHM (nm), share of the power
PHOS = (560.0, 120.0, 0.65)
FWHM_SIGMA = 2 * math.sqrt(2 * math.log(2))


def _gauss(lam, mu, fwhm):
    return np.exp(-0.5 * ((np.asarray(lam, float) - mu) / (fwhm / FWHM_SIGMA)) ** 2)


_NB = _gauss(LED_LAM, *BLUE[:2]).sum() * DLAM
_NP = _gauss(LED_LAM, *PHOS[:2]).sum() * DLAM


def led_s(lam):
    """The spectrum of the white LED per nm, with area 1 on LED_LAM."""
    return BLUE[2] * _gauss(lam, *BLUE[:2]) / _NB + PHOS[2] * _gauss(lam, *PHOS[:2]) / _NP


LED_S = led_s(LED_LAM)
assert abs(LED_S.sum() * DLAM - 1) < 1e-12


def led_irr(d):
    """I(d)/I(0) at the centre of a Michelson lit by the LED, d the move of one mirror in um (array or number)."""
    d = np.atleast_1d(np.asarray(d, float))
    ph = 4 * math.pi * (d[:, None] * 1000.0) / LED_LAM[None, :]
    out = (LED_S[None, :] * 0.5 * (1 + np.cos(ph))).sum(axis=1) * DLAM
    return out


assert abs(float(led_irr(0.0)[0]) - 1) < 1e-12
assert all(abs(float(v) - 0.5) < 1e-3 for v in led_irr([-20.0, 20.0]))

_LED_LIN = XYZ_TO_RGB @ (CMF * led_s(LAMS)[:, None]).sum(axis=0)
assert np.all(_LED_LIN > 0)


def led_fringe_rgb(x):
    """The colour of the LED light at the path difference x (nm), white balanced to the LED (see the docstring)."""
    s = led_s(LAMS) * 0.5 * (1 + np.cos(2 * math.pi * x / LAMS))
    lin = (XYZ_TO_RGB @ (CMF * s[:, None]).sum(axis=0)) / _LED_LIN
    return tuple(_encode(v) for v in lin)


assert hexcol(led_fringe_rgb(0.0)) == "#FFFFFF"


# ---------------------------------------------------------------------------------------------- random jumps
def jumps(rng, t_end, tau0=1.0):
    """The jump times (starting with 0, the start) up to t_end and the phase after each, of the random-jump model."""
    ts = [0.0]
    while True:
        t = ts[-1] + rng.exponential(tau0)
        if t >= t_end:
            break
        ts.append(t)
    return np.array(ts), 2 * math.pi * rng.random(len(ts))


def phase_at(t, times, phases):
    """The phase of the model at the times t."""
    return phases[np.clip(np.searchsorted(times, t, side="right") - 1, 0, len(phases) - 1)]

"""Shared helpers for M2, Chapter 10 (Dispersion), Sections 10.1 and 10.2 and the chapter opening (worker A).

The chain of beads of Chapter 5: omega(k) = 2 sqrt(kappa/m) |sin(k a/2)|. Deep water: omega = sqrt(g k).
A Gaussian packet is a sum of many waves with the amplitudes exp(-(k - k0)^2 w^2/4); its envelope falls to 1/e of
its peak at the distance w from the peak (w is the 1/e half-width of the envelope, as in the text)."""

import numpy as np

G = 9.81                     # m/s^2, \const{g} of the text


def chain_omega(k, w0=1.0, a=1.0):
    """The chain of beads: omega = 2 w0 |sin(k a/2)| with w0 = sqrt(kappa/m)."""
    return 2.0 * w0 * np.abs(np.sin(np.asarray(k, float) * a / 2.0))


def chain_vp(k, w0=1.0, a=1.0):
    k = np.asarray(k, float)
    return np.where(np.abs(k) < 1e-12, w0 * a, chain_omega(k, w0, a) / np.where(k == 0, 1, k))


def chain_vg(k, w0=1.0, a=1.0):
    return w0 * a * np.cos(np.asarray(k, float) * a / 2.0)


def deep_omega(k):
    return np.sqrt(G * np.asarray(k, float))


def packet(x, t, k0, w, omega, n=801, span=5.0):
    """The displacement of a Gaussian packet at the points x and the time t: a sum of n waves cos(k x - omega(k) t)
    with the weights exp(-(k - k0)^2 w^2/4), k from k0 - span*2/w to k0 + span*2/w. Normalised so that the peak of
    the packet at t = 0 is 1. Gives back (y, envelope)."""
    x = np.asarray(x, float)
    ks = np.linspace(k0 - span * 2.0 / w, k0 + span * 2.0 / w, n)
    amp = np.exp(-(ks - k0) ** 2 * w ** 2 / 4.0)
    norm = amp.sum()
    z = np.exp(1j * (np.outer(x, ks) - omega(ks) * t)) @ amp / norm
    return z.real, np.abs(z)


def width_at(t, w0, wpp):
    """The 1/e half-width of the envelope of a Gaussian packet at the time t: w0 sqrt(1 + (t/tau)^2),
    tau = w0^2/(2 |omega''|)."""
    tau = w0 ** 2 / (2.0 * abs(wpp))
    return w0 * np.sqrt(1.0 + (np.asarray(t, float) / tau) ** 2)


def kelvin_crest(n, lam=1.0, m=241):
    """The crest number n of a Kelvin wake behind a body at the origin that moves toward +x, in units where the
    wavelength of the waves along the track is lam = 2 pi U^2/g. Gives the points (x, y) for both arms, from the
    parametrisation x = -C cos(psi)(1 + sin^2 psi), y = C cos^2(psi) sin(psi), C = n lam."""
    psi = np.linspace(-np.pi / 2, np.pi / 2, m)
    C = n * lam
    x = -C * np.cos(psi) * (1 + np.sin(psi) ** 2)
    y = C * np.cos(psi) ** 2 * np.sin(psi)
    return np.stack([x, y], axis=1)

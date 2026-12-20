"""Shared helpers for M2, Chapter 8 (Standing waves and Fourier series).

Units: lengths of the string in units of L (0 <= x <= 1) unless a figure says otherwise. House style: displacement
in ink, the envelope dashed grey, a node an open circle, an antinode a filled circle, a later time in grey, kinetic
energy in accent and potential energy in grey."""

import numpy as np

from phb.figlib import style


def pluck(x, d, h=1.0):
    """The shape of a string of length 1 pulled to the height h at x = d: two straight lines."""
    x = np.asarray(x, float)
    return np.where(x <= d, h * x / d, h * (1 - x) / (1 - d))


def pluck_b(n, d, h=1.0):
    """The Fourier coefficients of the pluck, eq:stw-pluck-coefficients with L = 1."""
    n = np.asarray(n, float)
    return 2 * h * np.sin(n * np.pi * d) / (n ** 2 * np.pi ** 2 * d * (1 - d))


def square_b(n, h=1.0):
    """The coefficients of the constant h on [0, 1], eq:stw-square-coefficients."""
    n = np.asarray(n, int)
    return np.where(n % 2 == 1, 4 * h / (n * np.pi), 0.0)


def series(x, b, t=0.0):
    """Sum of b[n-1] sin(n pi x) cos(n pi t) for n = 1..len(b); t in units of L/v, so the period T_1 is t = 2."""
    x = np.asarray(x, float)
    n = np.arange(1, len(b) + 1)
    return (np.sin(np.pi * np.outer(x, n)) * (np.asarray(b) * np.cos(np.pi * n * t))).sum(axis=1)


def odd_extension(f, x):
    """The odd, 2-periodic extension of a shape f on [0, 1]."""
    x = np.mod(np.asarray(x, float) + 1, 2) - 1
    return np.where(x >= 0, f(np.abs(x)), -f(np.abs(x)))


def dalembert(f, x, t):
    """d'Alembert's solution from rest: y = (F(x - t) + F(x + t))/2, with F the odd 2-periodic extension; t in L/v."""
    return 0.5 * (odd_extension(f, np.asarray(x) - t) + odd_extension(f, np.asarray(x) + t))


def node(c, p):
    """A node: an open circle."""
    c.point(p, hollow=True, r=2.2, color="ink")


def antinode(c, p):
    """An antinode: a filled circle."""
    c.point(p, r=2.2, color="ink")


def ends(c, f, y0=-1.0, y1=1.0):
    """Short posts at the two fixed ends x = 0 and x = 1 of a frame f."""
    for x in (0.0, 1.0):
        c.path([f(x, y0), f(x, y1)], color="mutedtext", width=style.AXIS)


def rest(c, f, x0=0.0, x1=1.0):
    """The line of rest, dotted grey."""
    c.path([f(x0, 0), f(x1, 0)], color="mutedtext", width=style.CONSTR, dash="dotted")

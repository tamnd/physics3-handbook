"""E3, Chapter 5, fig:pol-three-polarizers. Unpolarized light of irradiance I_u goes from left to right through ideal
polarizer sheets, drawn in space (View of _e3_05, the beam along X, the sheets in planes X = const with Z up) as discs
with short lines along their axes (disc3). The axes are measured from the first one, which is vertical.
(a) The first and the third sheets, at 0 and 90 degrees, crossed, with no sheet in the middle place: 1/2 of I_u behind
the first, then 0, and no light after the third.
(b) A sheet at 45 degrees in the middle place: 1/2, then 1/2 cos^2 45 = 1/4, then 1/4 cos^2 45 = 1/8 (asserted).
Unpolarized light before the first sheet is a star of double arrows; behind each sheet a double arrow along its axis
has the half length 0.6 sqrt(fraction) of the radius (the amplitude goes as the square root of the irradiance), and the
number above it is the fraction of I_u. The figure is drawn back to front, so that each disc hides what is behind it.
"""

import math
from fractions import Fraction

import numpy as np

from _e3_05 import W, View, disc3, stroke
from phb.figlib import figure, style

R, D = 1.0, 2.8
VIEW = View((0.6, -0.75, 0.22), (0, 0, 1))
EY, EZ = np.array([0.0, 1.0, 0.0]), np.array([0.0, 0.0, 1.0])


def malus(i, a, b):
    return i * Fraction(round(math.cos(math.radians(b - a)) ** 2 * 1000), 1000)


SETS = {"a": [0.0, None, 90.0], "b": [0.0, 45.0, 90.0]}
FRAC = {}
for _k, _axes in SETS.items():
    _i, _prev, _out = Fraction(1), None, []
    for _ax in _axes:
        if _ax is None:
            _out.append(None)
            continue
        _i = Fraction(1, 2) if _prev is None else malus(_i, _prev, _ax)
        _out.append(_i)
        _prev = _ax
    FRAC[_k] = _out
assert FRAC["a"] == [Fraction(1, 2), None, Fraction(0)]
assert FRAC["b"] == [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]

ALT = ("Two rows. In each, unpolarized light, drawn as a star of double arrows, goes from left to right toward "
       "round polarizer sheets seen at a slant; short lines on each sheet show its axis, and the number 1 marks the "
       "irradiance of the light that comes in. (a) Two sheets, the first with its axis vertical and the third with "
       "its axis horizontal, with an empty place between them. Behind the first a vertical double arrow carries 1/2; "
       "behind the third the number is 0 and no light goes on. (b) The same, with a sheet at 45 degrees in the "
       "middle place. Behind the three sheets the double arrows carry 1/2, 1/4 and 1/8, each along the axis of its "
       "sheet and shorter each time.")


def _along(ax):
    """The direction in space of an axis at ax degrees from the vertical, turning toward +Y."""
    a = math.radians(ax)
    return math.cos(a) * EZ + math.sin(a) * EY


def _frac(f):
    return "0" if f == 0 else ("1" if f == 1 else f"{f.numerator}/{f.denominator}")


def _row(c, axes, fracs):
    P = VIEW.P
    xs = [D * (k + 1) for k in range(3)]
    sheets = [k for k in range(3) if axes[k] is not None]
    # the beam to the first sheet, and the unpolarized light
    c.segment(P((-0.2, 0, 0)), P((xs[0], 0, 0)), color="muted", width=style.CONSTR)
    pu = np.array([0.42 * D, 0, 0])
    for ang in (0, 45, 90, 135):
        stroke(c, P(pu), P(0.6 * R * _along(ang)))
    c.label(P(pu) + (0, 0.62 * R), "1", pos="above", gap=2.0)
    for n, k in enumerate(sheets):
        x = xs[k]
        disc3(c, VIEW, (x, 0, 0), EZ, EY, R, axes[k])
        f = fracs[k]
        if f == 0:                      # no light behind this sheet: no beam, no arrow
            c.label(P((x + 0.5 * D, 0, 0)), "0", pos="above", gap=3.0)
            continue
        if n + 1 < len(sheets):
            c.segment(P((x, 0, 0)), P((xs[sheets[n + 1]], 0, 0)), color="muted", width=style.CONSTR)
        else:
            c.arrow(P((x, 0, 0)), P((x + 1.05 * D, 0, 0)), color="muted", width=style.CONSTR)
        # the field just behind this sheet, along its axis
        pe = np.array([x + 0.5 * D, 0, 0])
        d = 0.6 * R * math.sqrt(float(f)) * _along(axes[k])
        stroke(c, P(pe), P(d), width=style.CURVE)
        top = max(abs(P(d)[1]), 0.05)
        c.label(P(pe) + (0, top), _frac(f), pos="above", gap=2.5)
    return xs


@figure("e3-05-three-polarizers", size=(W(1.0), 3.3), panels=2, cols=1, alt=ALT)
def three_polarizers(a, b):
    _row(a, SETS["a"], FRAC["a"])
    a.caption = "two crossed sheets"
    xs = _row(b, SETS["b"], FRAC["b"])
    b.label(VIEW.P((xs[1], 0, -R)), r"45^\circ", pos="below", gap=3.0)
    b.caption = r"a sheet at $45^\circ$ between them"

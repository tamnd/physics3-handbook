"""A1, Chapter 2, fig:ems-aristarchus. The argument of Aristarchus: at half Moon the angle at the Moon between the
Earth and the Sun is a right angle, so the elongation E at the Earth fixes d_M/d_sun = cos E (eq:ems-aristarchus).
(a) E = 87 degrees, the value of Aristarchus (heath1913): the Sun is 19 times as far as the Moon. (b) E = 89.853
degrees, the true value: about 390 times.

In both panels the Earth-Moon line is one unit and the angles at the Earth and at the Moon are drawn true. In (a)
the Sun is at its true distance of 19.1 units; in (b) the two lines to the Sun run nearly parallel to a break, and
the Sun, 390 units away, is drawn after it. The sizes of the bodies are not to scale.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import figure, style, tint

E_A, E_T = 87.0, 89.853
RATIO_A = 1 / math.cos(math.radians(E_A))
RATIO_T = 1 / math.cos(math.radians(E_T))
assert round(RATIO_A, 1) == 19.1 and 18 < RATIO_A < 20
assert abs(RATIO_T - 390) < 1

RE, RM, RS = 0.24, 0.18, 0.42    # the radii of the drawn Earth, Moon and Sun, units of d_M
X_BREAK = 13.0                     # (b): the break in the lines to the Sun
X_SUN_B = 19.1                     # (b): where the Sun is drawn

ALT = ("Two drawings, one above the other, of the Earth at the lower left, the half Moon straight above it, and the "
       "Sun far to the right, level with the Moon. The angle at the Moon between the Earth and the Sun is a right "
       "angle, and the angle E at the Earth between the Moon and the Sun is the elongation, so the ratio of the "
       "distances d_M over d_sun is cos E. The lit half of the Moon faces the Sun. In (a), E is 87 degrees, the value "
       "of Aristarchus, the angle at the Sun is 3 degrees, and the Sun is 19.1 times as far as the Moon. In (b), E "
       "is 89.853 degrees, the true value; the lines to the Sun run nearly parallel, and the Sun is about 390 times "
       "as far, beyond a break in the lines. Not to scale.")


def earth(c, p, r):
    """The Earth at p, lit from the right (the Sun): a grey disc with its right half white and an ink edge."""
    p = np.asarray(p, float)
    c.circle(p, r, color=None, fill=tint("muted", 0.55))
    t = np.linspace(-math.pi / 2, math.pi / 2, 40)
    c.path(np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1), color=None, closed=True, fill="white")
    c.circle(p, r, color="ink", width=style.VECTOR)


def brk(c, p, h=0.16):
    """The mark of a break across a horizontal line at p: two short slanted strokes."""
    for dx in (-0.12, 0.12):
        c.segment((p[0] + dx - 0.06, p[1] - h), (p[0] + dx + 0.06, p[1] + h), color="ink", width=style.CTRL)


def panel(c, E, true_sun):
    O = np.array([0.0, 0.0])
    M = np.array([0.0, 1.0])
    if true_sun:
        S = np.array([math.tan(math.radians(E)), 1.0])
        c.segment(O, S, color="ink", width=style.VECTOR)
        c.segment(M, S, color="ink", width=style.VECTOR)
        # the angle at the Sun, 90 - E
        c.angle(S, M, O, r=55)
        c.label((S[0] - 2.0, 1.0), f"{90 - E:g}^\\circ", pos="above", gap=2)
    else:
        S = np.array([X_SUN_B, 1.0])
        yb = X_BREAK / math.tan(math.radians(E))          # the true line from the Earth, nearly level
        c.segment(O, (X_BREAK - 0.25, yb), color="ink", width=style.VECTOR)
        c.segment(M, (X_BREAK - 0.25, 1.0), color="ink", width=style.VECTOR)
        c.segment((X_BREAK + 0.25, yb), S, color="ink", width=style.VECTOR)
        c.segment((X_BREAK + 0.25, 1.0), S, color="ink", width=style.VECTOR)
        brk(c, (X_BREAK, yb))
        brk(c, (X_BREAK, 1.0))
    c.segment(O, M, color="ink", width=style.VECTOR)
    c.right_angle(M, O, S, s=6)
    c.angle(O, S, M, r=17)
    c.label((0.42, 0.42), "E", pos="center")
    c.label((0, 0.5), "d_M", pos="left", gap=4)
    c.label((6.0, 6.0 / math.tan(math.radians(E))), r"d_\odot", pos="below", gap=3)
    earth(c, O, RE)
    k.moon_face(c, M, RM, 90.0, waxing=True)
    k.sun(c, S, r=RS, ray=0.16)
    c.text(O, "Earth", pos="below", gap=6)
    c.text(M, "Moon", pos="above", gap=6)
    c.text(S, "Sun", pos="above", gap=12)


@figure("a1-02-aristarchus", size=(5.15, 3.0), panels=2, cols=1, alt=ALT)
def aristarchus(a, b):
    panel(a, E_A, True)
    a.caption = r"$E = 87^\circ$, $d_\odot/d_M = 19.1$"
    panel(b, E_T, False)
    b.caption = r"$E = 89.853^\circ$, $d_\odot/d_M = 390$"
    k.not_to_scale(b, (17.2, -0.05))

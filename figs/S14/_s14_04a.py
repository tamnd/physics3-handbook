"""S14, Chapter 4, sections 1 to 3 and their problems: the numbers and the drawing helpers shared by the figures of
fork A (s14-04-...). All the motions are worked out from g = 9.81 m/s^2 with no air; none of them is a measurement.

PHONE: a phone slips from a hand 1.0 m above the floor (the opening and ex:ffa-phone-time, ex:ffa-phone-speed). With
the axis y up and the origin at the hand, y = -g t^2 / 2 and v_y = -g t. It reaches the floor after
t = sqrt(2 h / g) = 0.4515 s, at 4.429 m/s.
STROBE: a ball dropped from rest, pictured every 0.1 s (sec:ffa-g): it has fallen 4.905, 19.62, 44.15, 78.48 and
122.6 cm after 0.1 to 0.5 s, so the gaps are 4.905, 14.72, 24.53, 34.34 and 44.15 cm, as 1, 3, 5, 7, 9. Each gap is
g (0.1 s)^2 = 9.81 cm longer than the one before.
THROW: a ball thrown straight up at 12 m/s (ex:ffa-throw-12): the top after 12/g = 1.223 s, at 144/(2g) = 7.339 m,
back at the hand after 2.446 s. At each quarter of the time to the top (0.3058 s) v_y drops by 3 m/s.
WELL: a stone dropped into a well, the splash heard 2.0 s later (ex:ffa-well). With the sound neglected,
h = g T^2 / 2 = 19.62 m. With the sound at 343 m/s, the fall takes 1.946 s, the sound 0.0541 s, and h = 18.57 m.
"""

import math

import numpy as np

from _s14_02a import open_arrow
from _s14_03a import acc_arrow

from phb.figlib import style

G = 9.81

PHONE_H = 1.0
PHONE_T = math.sqrt(2 * PHONE_H / G)
PHONE_V = G * PHONE_T
assert f"{PHONE_T:.4f}" == "0.4515" and f"{PHONE_V:.3f}" == "4.429"

STROBE_DT = 0.1
STROBE_TS = [round(k * STROBE_DT, 1) for k in range(6)]
STROBE_CM = [100 * 0.5 * G * t * t for t in STROBE_TS]
STROBE_GAPS = [b - a for a, b in zip(STROBE_CM, STROBE_CM[1:])]
assert [f"{d:.1f}" for d in STROBE_GAPS] == ["4.9", "14.7", "24.5", "34.3", "44.1"]
assert all(abs(g / STROBE_GAPS[0] - n) < 1e-9 for g, n in zip(STROBE_GAPS, [1, 3, 5, 7, 9]))
assert all(abs((b - a) - 100 * G * STROBE_DT ** 2) < 1e-9 for a, b in zip(STROBE_GAPS, STROBE_GAPS[1:]))

THROW_V0 = 12.0
THROW_TTOP = THROW_V0 / G
THROW_H = THROW_V0 ** 2 / (2 * G)
THROW_TAIR = 2 * THROW_TTOP
assert (f"{THROW_TTOP:.3f}", f"{THROW_H:.3f}", f"{THROW_TAIR:.3f}") == ("1.223", "7.339", "2.446")
THROW_STEP = THROW_TTOP / 4
THROW_VS = [THROW_V0 - G * k * THROW_STEP for k in range(5)]
assert all(abs(v - w) < 1e-9 for v, w in zip(THROW_VS, [12, 9, 6, 3, 0]))


def throw_y(t):
    """The height (m) of the thrown ball above the hand at the time t (s)."""
    return THROW_V0 * t - 0.5 * G * t * t


def throw_v(t):
    """The velocity v_y (m/s) of the thrown ball at the time t (s), with y up."""
    return THROW_V0 - G * t


WELL_T, SOUND = 2.0, 343.0
WELL_NAIVE = 0.5 * G * WELL_T ** 2
_k = G / (2 * SOUND)
WELL_TF = (-1 + math.sqrt(1 + 4 * _k * WELL_T)) / (2 * _k)
WELL_H = 0.5 * G * WELL_TF ** 2
WELL_TS = WELL_T - WELL_TF
assert (f"{WELL_NAIVE:.2f}", f"{WELL_TF:.3f}", f"{WELL_TS:.4f}", f"{WELL_H:.2f}") == ("19.62", "1.946", "0.0541",
                                                                                      "18.57")
assert abs(WELL_H / SOUND - WELL_TS) < 1e-12


def phone_flat(c, centre, w=0.26, h=0.05, color="accent"):
    """A phone that falls flat, seen edge on: a thin rounded bar of width w and height h at centre."""
    x, y = centre
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.015, color="ink", width=style.CTRL, fill=color)


def ball(c, centre, r=0.06, fill="accent!60"):
    """A small ball for a strobe picture."""
    c.circle(centre, r, color="ink", width=style.CTRL, fill=fill)


def stone(c, centre, s=1.0, fill="muted!40"):
    """A rough stone of size s around centre: a closed polygon with uneven corners."""
    x, y = centre
    shape = [(1.0, 0.1), (0.75, 0.62), (0.2, 0.85), (-0.45, 0.7), (-0.95, 0.25), (-0.85, -0.4), (-0.3, -0.8),
             (0.4, -0.72), (0.9, -0.35)]
    c.path([(x + 0.5 * s * a, y + 0.42 * s * b) for a, b in shape], color="ink", width=style.VECTOR, closed=True,
           fill=fill)


def ruler(c, x, y_top, y_bottom, every, label_every, k, unit_label=None, side="right", w=0.16, up=False):
    """A vertical ruler from y_top down to y_bottom (units of the drawing), with a mark every `every` units of the
    scale and a number every `label_every`; k is the length in the drawing of one unit of the scale. The numbers count
    down from 0 at y_top, or up from 0 at y_bottom when up is true."""
    x0, x1 = (x, x + w) if side == "right" else (x - w, x)
    c.path([(x0, y_top), (x1, y_top), (x1, y_bottom), (x0, y_bottom)], color="ink", width=style.CTRL, closed=True,
           fill="white")
    n = int(round((y_top - y_bottom) / (k * every)))
    for i in range(n + 1):
        d = i * every
        y = y_bottom + d * k if up else y_top - d * k
        long = abs(d / label_every - round(d / label_every)) < 1e-9
        edge = x0 if side == "right" else x1
        sgn = 1 if side == "right" else -1
        c.path([(edge, y), (edge + sgn * (0.6 if long else 0.35) * w, y)], color="ink", width=style.AXIS)
        if long:
            c.label((x1 if side == "right" else x0, y), f"{d:g}", pos="right" if side == "right" else "left",
                    size="footnotesize", tick=True, gap=2)
    if unit_label:
        c.text(((x0 + x1) / 2, y_bottom), unit_label, pos="below")


def y_axis(c, origin, length, label="y", zero=True):
    """The positive axis y as a thin arrow up from origin, with its letter at the tip and 0 at the origin."""
    x, y = origin
    c.path([(x, y), (x, y + length)], color="ink", width=style.AXIS, arrow="->")
    c.label((x, y + length), label, pos="above", gap=2)
    c.path([(x - 0.05, y), (x + 0.05, y)], color="ink", width=style.AXIS)
    if zero:
        c.label((x - 0.05, y), "0", pos="left", size="footnotesize", tick=True, gap=2)


def key(c, at, gap=0.42):
    """The key of the arrows: an open arrow for a velocity and a thin solid arrow for an acceleration."""
    x, y = at
    open_arrow(c, (x, y), (x + 0.42, y), w=0.035, head=0.15)
    c.text((x + 0.5, y), "velocity", pos="right")
    acc_arrow(c, (x, y - gap), (x + 0.42, y - gap))
    c.text((x + 0.5, y - gap), "acceleration", pos="right")


def as_array(p):
    return np.asarray(p, float)

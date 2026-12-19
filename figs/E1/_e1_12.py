"""E1, Chapter 12: shared drawing helpers and numbers for the figures of Maxwell's equations.

The capacitors are drawn in an oblique view: a round plate at right angles to the wire (the x axis of the drawing)
shows as a narrow ellipse with the horizontal semi-axis K times its radius. House style (docs/plan/volumes/E1.md,
section 3.7): positive charge in the accent, negative in ink, field lines of E in ink, field lines of B in the accent.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint

K = 0.28              # the squash of a circle at right angles to the x axis in the oblique view
EPS0 = 8.8541878188e-12
MU0 = 1.25663706127e-6


def ring(c, x, r, k=K, dash="solid", color="ink", width=style.VECTOR, back_dash=None, **kw):
    """The circle of radius r round the x axis at x, in the oblique view. back_dash draws the back half (the half
    with the larger x on the screen, behind the axis) with that dash."""
    t = np.linspace(-math.pi / 2, math.pi / 2, 61)
    front = np.stack([x - k * r * np.cos(t), r * np.sin(t)], axis=1)
    back = np.stack([x + k * r * np.cos(t), r * np.sin(t)], axis=1)
    c.path(front, color=color, width=width, dash=dash, **kw)
    c.path(back, color=color, width=width, dash=back_dash or dash, **kw)


def disc(c, x, r, k=K, fill="accent", tone=0.8, edge="ink", width=style.VECTOR):
    """A filled disc of radius r round the x axis at x, in the oblique view."""
    t = np.linspace(0, 2 * math.pi, 121)
    pts = np.stack([x + k * r * np.cos(t), r * np.sin(t)], axis=1)
    c.path(pts, color=edge, width=width, closed=True, fill=tint(fill, tone))


def plate(c, x, r, sign, k=K, thick=0.06):
    """A round metal plate of radius r at x, seen in the oblique view, with its charge sign."""
    col = "accent" if sign > 0 else "ink"
    t = np.linspace(0, 2 * math.pi, 121)
    for dx in (thick, 0.0):
        pts = np.stack([x + dx + k * r * np.cos(t), r * np.sin(t)], axis=1)
        c.path(pts, color="ink", width=style.VECTOR, closed=True, fill=tint(col, 0.82))


def b_inside(r):
    """B in the middle plane of a charging capacitor, in units of mu0 I/(2 pi R), at r in units of R."""
    return r if r <= 1 else 1 / r


def flux_level_radii(step, rmax):
    """The radii (in units of R) of the circles of B drawn so that the space between two circles carries the same
    flux of B per length: the integral of B dr from 0 is r^2/2 inside and 1/2 + ln r outside."""
    out, k = [], 1
    while True:
        level = k * step
        r = math.sqrt(2 * level) if level <= 0.5 else math.exp(level - 0.5)
        if r > rmax:
            return out
        out.append(r)
        k += 1


def odot(c, p, r=0.07, color="ink"):
    """A vector out of the page: a small circle with a dot."""
    c.circle(p, r, color=color, width=style.CTRL)
    c.point(p, color=color, r=1.0)


def otimes(c, p, r=0.07, color="ink"):
    """A vector into the page: a small circle with a cross."""
    c.circle(p, r, color=color, width=style.CTRL)
    d = r / math.sqrt(2)
    c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color=color, width=style.CTRL)
    c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color=color, width=style.CTRL)


def loop_arrow(c, center, r, angle, cw=False, color="accent", width=style.VECTOR, span=14):
    """An arrow head on the circle (center, r) at the angle (degrees), pointing clockwise or anticlockwise."""
    a0, a1 = (angle + span / 2, angle - span / 2) if cw else (angle - span / 2, angle + span / 2)
    t = np.radians(np.linspace(a0, a1, 8))
    pts = np.stack([center[0] + r * np.cos(t), center[1] + r * np.sin(t)], axis=1)
    c.path(pts, color=color, width=width, arrow="->")


def arrow_field(c, f, xs, ys, scale, color="ink", skip=None):
    """Arrows of the plane field f(x, y) = (u, v), drawn from the grid points, each `scale` times its size."""
    for x in xs:
        for y in ys:
            if skip and skip(x, y):
                continue
            u, v = f(x, y)
            if math.hypot(u, v) < 1e-9:
                c.point((x, y), color=color, r=1.0)
                continue
            c.arrow((x - scale * u / 2, y - scale * v / 2), (x + scale * u / 2, y + scale * v / 2), color=color,
                    width=style.CTRL)

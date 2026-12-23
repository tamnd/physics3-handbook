"""B1, Chapter 5, part B: the side view of a bicycle and its rider, in metres, that the figures of the benchmark
bicycle and of the brake share. The back contact is at (0, 0) and the front contact at (w, 0), with the front to the
right."""

from __future__ import annotations

import math

import numpy as np


def side(c, w: float = 1.02, rr: float = 0.30, rf: float = 0.35, head: float = 72.0, trail: float = 0.08,
         color: str = "ink", rider: bool = True, rider_color: str = "muted") -> dict:
    """A bicycle from the side, the front to the right, with the back contact at (0, 0) and the front contact at
    (w, 0), in metres. The steering axis makes the head angle with the ground and meets it the trail ahead of the
    front contact. The rider is a stick figure in rider_color. Gives back the points."""
    th = math.radians(head)
    u = np.array([-math.cos(th), math.sin(th)])          # along the steering axis, up and back
    gp = np.array([w + trail, 0.0])

    def ax(y):
        return gp + (y / math.sin(th)) * u

    a, f = np.array([0.0, rr]), np.array([w, rf])
    for q, r in ((a, rr), (f, rf)):
        c.circle(q, r, color=color, width=1.4)
        c.circle(q, r - 0.03, color="muted", width=0.6)
        c.point(q, r=1.4, color=color)
    bb, seat = np.array([0.41 * w, 0.28]), np.array([0.28 * w, 0.86])
    hb, ht = ax(0.66), ax(0.86)
    for p, q in ((a, bb), (a, seat), (bb, seat), (seat, ht), (bb, hb)):
        c.path([p, q], color=color, width=1.2)
    c.path([hb, ht], color=color, width=2.6)
    c.path([hb, ax(rf + 0.12), f], color=color, width=1.4, smooth=True)
    stem = ax(1.0)
    bar = stem + (0.07, -0.01)
    c.path([ht, stem, bar], color=color, width=1.2)
    c.path([seat + (-0.08, 0.03), seat + (0.07, 0.03)], color=color, width=2.4)
    pts = {"a": a, "f": f, "bb": bb, "seat": seat, "bar": bar, "gp": gp, "u": u, "front": np.array([w, 0.0])}
    if rider:
        hip = seat + (0.0, 0.06)
        sh = hip + (0.29 * w, 0.44)
        c.circle(sh + (0.10, 0.11), 0.085, color=rider_color, width=0.9, fill="white")
        c.path([hip, sh], color=rider_color, width=1.6)
        d = (bar - sh) / np.hypot(*(bar - sh))
        c.path([sh, sh + 0.5 * (bar - sh) + 0.04 * np.array([-d[1], d[0]]), bar], color=rider_color, width=1.1)
        c.path([hip, bb + (0.16, 0.36), bb + (0.06, -0.06)], color=rider_color, width=1.3)
        pts["hip"], pts["shoulder"] = hip, sh
    return pts

"""M1, Chapter 7, fig:dart-geometry. The DART impact, not to scale (data/M1/dart-dimorphos/extract, from Cheng et al.
2023 and Thomas et al. 2023): Dimorphos on a circle of radius 1.206 km about Didymos, with the period 11.92 h. DART,
at 6.1448 km/s, hit against the orbital motion at 14.05 degrees to the direction of the orbit, so that the component
along the orbit is 6.1448 cos(14.05 deg) = 5.961 km/s. The ejecta flew out back along the path of DART, and the push
slowed Dimorphos."""

import csv
import json
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style, tint

_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "dart-dimorphos", "extract")
with open(os.path.join(_DATA, "dart.csv")) as _f:
    ROWS = {r["name"]: r for r in csv.DictReader(_f)}
with open(os.path.join(_DATA, "derived.json")) as _f:
    DERIVED = json.load(_f)

A_KM = float(ROWS["separation_pre"]["value"])
P_H = float(ROWS["period_pre"]["value"])
ANGLE = DERIVED["angle_to_track_deg"]
SPEED = DERIVED["dart_speed_km_s"]
assert A_KM == 1.206 and f"{P_H:.2f}" == "11.92" and round(ANGLE) == 14
assert f"{SPEED * math.cos(math.radians(ANGLE)):.3f}" == "5.961" == f"{DERIVED['dart_speed_along_track_km_s']:.3f}"

ALT = ("A sketch, not to scale, of the DART impact seen from above. Dimorphos moves on a circular orbit of radius "
       "1.206 kilometres around the larger asteroid Didymos, once in 11.92 hours. At the top of the orbit it moves to "
       "the right with the velocity v. DART comes in from the right, against this motion, at 14 degrees to the "
       "direction of the orbit. A cone of ejecta flies from the crater back toward DART. An arrow delta v to the left "
       "shows that the push slows Dimorphos.")

R = 2.0                                          # the orbit in the drawing
RD, RM = 0.6, 0.14                               # Didymos and Dimorphos in the drawing
DIST = 5.2                                       # from Dimorphos to DART along the track


@figure("m1-07-dart-geometry", size=(FULL, 2.9), alt=ALT)
def geometry(c):
    c.arc((0, 0), R, -18, 198, color="muted", width=style.CTRL, dash="dashed")
    c.circle((0, 0), RD, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    c.text((0, 0), "Didymos", pos="center", size="footnotesize")
    # the period, beside the orbit, with an arrow of the sense of the motion (clockwise)
    c.arc((0, 0), R + 0.22, 125, 160, color="ink", width=style.CTRL, arrow="<-")
    q = (R + 0.3) * np.array([math.cos(math.radians(150)), math.sin(math.radians(150))])
    c.label(q, rf"P = {P_H:.2f}\ \mathrm{{h}}", pos="left", gap=3)
    m = np.array([0.0, R])
    c.segment((0, RD), m - (0, RM), color="ink", width=style.CTRL)
    c.label((0, (RD + R) / 2), rf"{A_KM:.3f}\ \mathrm{{km}}", pos="right", gap=3)
    # the track of DART, at ANGLE to the direction of the orbit (+x at the top of a clockwise orbit)
    t = math.radians(ANGLE)
    d = np.array([math.cos(t), math.sin(t)])
    n = np.array([-d[1], d[0]])
    # the ejecta: a cone about the track, back toward DART
    half = math.radians(9.0)
    cone = [m]
    for k in range(13):
        a = t - half + 2 * half * k / 12
        cone.append(m + 1.9 * np.array([math.cos(a), math.sin(a)]))
    c.region(cone, color="muted", k=0.7)
    for k, (s, q) in enumerate(((0.55, 0.3), (0.8, -0.4), (1.05, 0.1), (1.3, -0.2), (1.5, 0.45), (1.25, 0.6),
                                (0.95, -0.05), (1.65, -0.5), (0.7, 0.15))):
        c.circle(m + s * d + q * s * math.tan(half) * n, 0.025, color=None, fill="muted")
    c.text(m + 1.15 * d + 0.42 * n, "ejecta", pos="above left", size="footnotesize")
    dart = m + DIST * d
    c.segment(m + 1.95 * d, dart - 0.25 * d, color="accent", width=style.CTRL, dash="dotted")
    # DART: a box with two solar panels across the track
    c.polygon([dart + sx * 0.1 * d + sy * 0.1 * n for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
              fill=tint("accent", 0.5), color="accent", width=style.CTRL)
    for sgn in (1, -1):
        ctr = dart + sgn * 0.32 * n
        c.segment(dart + sgn * 0.1 * n, ctr - sgn * 0.14 * n, color="accent", width=style.CTRL)
        c.polygon([ctr + sx * 0.05 * d + sy * 0.14 * n for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                  fill=tint("accent", 0.7), color="accent", width=style.CTRL)
    c.text(dart + 0.5 * n, "DART", pos="above")
    c.arrow(dart - 0.3 * d, dart - 1.2 * d, color="accent", width=style.CURVE, label=r"\mathbf{U}", pos="below")
    # the angle between the track and the direction of the orbit, at DART
    c.segment(dart - 0.3 * d, dart - 0.3 * d + (-1.5, 0.0), color="muted", width=style.CTRL, dash="dashed")
    c.angle(dart - 0.3 * d, dart - 0.3 * d + (-1.0, 0.0), dart - 1.2 * d, label=rf"{ANGLE:.0f}^\circ", r=40)
    # Dimorphos, its velocity and the push
    c.circle(m, RM, color="ink", width=style.VECTOR, fill=tint("muted", 0.4))
    c.text(m + (-0.15, RM), "Dimorphos", pos="above left")
    # the labels on a white ground: the dashed orbit runs through the place under the arrows
    c.arrow(m + (RM + 0.03, 0), m + (RM + 0.7, 0), color="ink", width=style.VECTOR)
    c.label(m + (RM + 0.7, 0), r"\mathbf{v}", pos="below right", gap=2, halo=True)
    c.arrow(m - (RM + 0.03, 0), m - (RM + 0.75, 0), color="accent", width=style.CURVE)
    c.label(m - (RM + 0.75, 0), r"\Delta\mathbf{v}", pos="left", gap=2, color="accent", halo=True)

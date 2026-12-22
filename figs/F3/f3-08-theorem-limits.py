"""F3, Chapter 8, fig:ith-theorem-limits. Two cases at the edge of the divergence theorem: a shell, and a point source.

(a) A cut through the shell between the spheres of radius 1 and 0.5, shaded grey. The outward normals of the region
are drawn on its two boundary circles: on the outer circle they point away from the centre (ink, eight of them), on
the inner circle toward the centre (accent, six of them), the outward normal of the region being minus r-hat there
(asserted). A note says that the boundary is the outer sphere plus the inner sphere. (b) The field r-hat/r^2 of a
point source at the origin, as grey arrows on a grid of step 0.3 out to r = 1.6, of length 0.08/r^2 capped at
0.22; the circles r = 0.5 and r = 1 are in the accent, each with the note "flux 4 pi". The flux of r-hat/r^2 out of
each circle's sphere, (1/R^2)(4 pi R^2), is 4 pi for both radii, and the divergence of r/r^3 by central differences
is zero to 1e-6 at points away from the origin (asserted). The origin is a small open circle, and a thin grey line
leads from it down to the note "not defined here" under the circles.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

R_OUT, R_IN = 1.0, 0.5


def field(p):
    p = np.asarray(p, float)
    return p / np.linalg.norm(p) ** 3


def div(p, d=1e-5):
    p = np.asarray(p, float)
    return sum((field(p + d * e)[k] - field(p - d * e)[k]) / (2 * d) for k, e in enumerate(np.eye(3)))


for p in ((0.3, 0.2, -0.1), (1.2, -0.5, 0.4), (-0.7, 0.0, 0.6)):
    assert abs(div(p)) < 1e-6
for R in (R_IN, R_OUT):
    assert abs(field((R, 0, 0))[0] * 4 * math.pi * R ** 2 - 4 * math.pi) < 1e-12
# on the inner circle the outward normal of the shell is -r-hat: a step along it leaves the shell
for ang in np.linspace(0, 2 * math.pi, 7)[:-1]:
    rh = np.array([math.cos(ang), math.sin(ang)])
    assert np.linalg.norm(R_IN * rh + 0.01 * (-rh)) < R_IN

ALT = ("(a) A grey ring, the cut through a thick shell between two spheres. On the outer circle, arrows point away "
       "from the centre; on the inner circle, accent arrows point in toward the centre, into the hole. A note says: "
       "boundary = outer sphere + inner sphere. (b) Grey arrows on a grid point away from the origin, long near it "
       "and short far from it. Two accent circles about the origin, of radius 0.5 and 1, each carry the note flux "
       "4 pi. The origin is a small open circle; a thin line leads from it down to the note: not defined here.")


@figure("f3-08-theorem-limits", size=(FULL, 2.65), panels=2, alt=ALT)
def limits(a, b):
    t = np.linspace(0, 2 * math.pi, 145)
    ring = np.concatenate([np.stack([R_OUT * np.cos(t), R_OUT * np.sin(t)], axis=1),
                           np.stack([R_IN * np.cos(t[::-1]), R_IN * np.sin(t[::-1])], axis=1)])
    a.polygon(ring, fill=tint("muted", 0.75), color=None, layer=0)
    a.circle((0, 0), R_OUT, color="ink", width=style.VECTOR)
    a.circle((0, 0), R_IN, color="ink", width=style.VECTOR)
    for k in range(8):
        ang = math.radians(22.5 + 45 * k)
        d = np.array([math.cos(ang), math.sin(ang)])
        a.arrow(R_OUT * d, (R_OUT + 0.3) * d, color="ink", width=style.VECTOR)
    for k in range(6):
        ang = math.radians(30 + 60 * k)
        d = np.array([math.cos(ang), math.sin(ang)])
        a.arrow(R_IN * d, (R_IN - 0.25) * d, color="accent", width=style.VECTOR)
    a.label((R_OUT + 0.3) * np.array([math.cos(math.radians(22.5)), math.sin(math.radians(22.5))]),
            "\\hat{\\mathbf{n}}", pos="right", gap=2)
    a.label((R_IN - 0.25) * np.array([math.cos(math.radians(330)), math.sin(math.radians(330))]),
            "\\hat{\\mathbf{n}}", pos="above", color="accent", gap=1.5)
    a.text((0, -R_OUT - 0.36), "boundary = outer sphere + inner sphere", pos="below")
    a.caption = "a shell"

    step, cap = 0.3, 0.22
    xs = np.arange(-1.35, 1.36, step)
    note_boxes = [(-0.85, 0.85, -1.45, -1.08), (0.6, 1.6, 0.7, 0.96), (-0.55, 0.55, 0.55, 0.8)]

    def free(p):
        return not any(x0 <= p[0] <= x1 and y0 <= p[1] <= y1 for x0, x1, y0, y1 in note_boxes)

    for x in xs:
        for y in xs:
            r = math.hypot(x, y)
            if r < 0.12 or r > 1.6:
                continue
            v = field((x, y, 0))[:2]
            ln = min(0.08 / r ** 2, cap)
            p = np.array([x, y])
            q = p + ln * v / np.linalg.norm(v)
            if free(p) and free(q):
                b.arrow(p, q, color="muted", width=style.CTRL)
    for R in (R_IN, R_OUT):
        b.circle((0, 0), R, color="accent", width=style.CURVE)
    b.text((0.62, 0.82), "flux $4\\pi$", pos="right", color="accent", gap=1)
    b.text((0.0, 0.67), "flux $4\\pi$", pos="center", color="accent")
    b.point((0, 0), hollow=True, r=2.0)
    b.path([(0, -0.06), (0, -1.16)], color="muted", width=style.CONSTR)
    b.text((0.0, -1.16), "not defined here", pos="below", gap=1)
    b.caption = "the field $\\hat{\\mathbf{r}}/r^2$"

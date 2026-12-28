"""B1, Chapter 11, fig:wth-front-section, Section 5 (fronts and storms). A cold front in cross-section, drawn with the
height stretched about 50 times: a wedge of cold air on the left moves to the right and pushes under the warm, damp
air, which rises over it, cools, and forms a cloud with rain above the front. Not to scale."""

import math

from phb.figlib import figure

ALT = ("A drawing, not to scale, of a cold front seen from the side. On the left a shaded wedge of air, labelled "
       "cold, dry air, sits on the ground; its front edge on the right is steep near the ground and slopes back "
       "to the left. An arrow inside it points right. On the right, warm, damp air: a curved arrow runs from the "
       "right along the ground and climbs along the sloping face of the wedge. A tall puffy cloud stands above "
       "the front edge with short lines of rain under it. The front edge on the ground is labelled front.")

NOSE, TOP = 5.75, 1.9


def wedge_y(x):
    """The top of the cold wedge: flat at the left, steep at the nose on the ground."""
    u = min(max(x / NOSE, 0.0), 1.0)
    return TOP * (1.0 - u ** 1.6) ** 0.7


# Points along the wedge from the left to the nose, packed near the nose where the face turns steep.
WEDGE = [(NOSE * math.sin(0.5 * math.pi * k / 120), wedge_y(NOSE * math.sin(0.5 * math.pi * k / 120)))
         for k in range(121)]
WEDGE[-1] = (NOSE, 0.0)


def chaikin(pts, n):
    """Corner cutting: each pass replaces every corner by two points, so the line tends to a smooth curve."""
    for _ in range(n):
        out = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        pts = out + [pts[-1]]
    return pts


def warm_path(gap=0.3, x_end=3.4):
    """The warm air: in along the ground, then up the face of the wedge a fixed gap above it, smoothed."""
    face = []
    for (x0, y0), (x1, y1) in zip(WEDGE, WEDGE[1:]):
        if x0 < x_end:
            continue
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy)
        face.append((0.5 * (x0 + x1) - gap * dy / n, 0.5 * (y0 + y1) + gap * dx / n))
    face = [q for q in face[::-1] if q[1] > 1.5 * gap]
    keep = [face[0]]
    for q in face[1:]:
        if math.dist(q, keep[-1]) > 0.35:
            keep.append(q)
    ctrl = [(9.3, gap), (7.6, gap), (NOSE + gap, gap)] + keep
    return chaikin(ctrl, 5)


def cloud(c, x0, x1, base, bumps):
    top = []
    for k in range(81):
        x = x0 + (x1 - x0) * k / 80
        y = base
        for cx, cy, r in bumps:
            if abs(x - cx) < r:
                y = max(y, cy + math.sqrt(r * r - (x - cx) ** 2))
        top.append((x, y))
    c.region([(x0, base), (x1, base)] + top[::-1], color="muted", k=0.85, edge="ink", width=0.6)


@figure("b1-11-front-section", size=(5.0, 2.5), alt=ALT)
def front_section(c):
    c.region([(0.0, 0.0)] + WEDGE[::-1] + [(0.0, 0.0)], color="accent", k=0.75)
    c.curve(WEDGE, color="ink", width=1.0)
    c.segment((-0.1, 0.0), (9.6, 0.0), color="ink", width=1.0)
    c.arrow((1.0, 0.45), (2.6, 0.45), color="ink", width=1.2)
    c.text((1.4, 1.0), "cold, dry air", pos="center")
    c.path(warm_path(), color="accent", width=1.2, arrow="->")
    c.text((8.0, 0.45), "warm, damp air", pos="above", halo=True)
    cloud(c, 3.9, 6.9, 2.25, [(4.5, 2.35, 0.5), (5.3, 2.7, 0.75), (6.2, 2.4, 0.55)])
    for x in (4.1, 4.5, 4.9, 5.85, 6.25):
        c.segment((x, 2.15), (x - 0.12, 1.6), color="accent", width=0.6)
    c.point((5.75, 0.0), r=1.6)
    c.text((5.75, -0.08), "front", pos="below")
    c.text((7.1, 2.9), "cloud and rain", pos="right", halo=True)
    c.view(-0.2, 9.8, -0.5, 3.6)

"""M1, Chapter 3: the shared numbers and drawing helpers of the figures of Newton's laws.

The helpers draw the objects of force problems on a phb.figlib canvas: a block, a cart, the ground with hatching,
a spring, a pulley, and a free-body diagram as a dot with force arrows. The numbers of the worked examples are here
too, so that each figure and the text use the same values, and the asserts check them.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import tint

G = 9.81  # m/s^2, the local value used in the text of the chapter

# Opening: one push to 1.0 m/s, three constant decelerations (m/s^2).
V0_CART = 1.0
DECEL = {"carpet": 0.80, "smooth floor": 0.15, "air track": 0.005}
TRACK_LENGTH = 2.0

# Worked examples of 3.3.
CAR_M, CAR_V0, CAR_D = 1200.0, 20.0, 40.0
CAR_A = CAR_V0**2 / (2 * CAR_D)
CAR_F = CAR_M * CAR_A
LIFT_M, LIFT_A = 60.0, 1.5
LIFT_FN = LIFT_M * (G + LIFT_A)

assert abs(CAR_A - 5.0) < 1e-12 and abs(CAR_F - 6000.0) < 1e-9
assert abs(LIFT_FN - 678.6) < 1e-9


def ground(c, x0: float, x1: float, y: float = 0.0, step: float = 0.18, depth: float = 0.14, color="muted"):
    """A line of the ground from x0 to x1 at height y, hatched below."""
    c.segment((x0, y), (x1, y), color="ink", width=0.8)
    x = x0 + step / 2
    while x < x1:
        c.segment((x, y), (x - depth, y - depth), color=color, width=0.4)
        x += step


def block(c, x0: float, y0: float, w: float, h: float, label: str | None = None, fill="accent", k: float = 0.8):
    """A block with a light fill, with an optional label at its centre."""
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=tint(fill, k), color="ink",
              width=0.8)
    if label:
        c.label((x0 + w / 2, y0 + h / 2), label, pos="center")


def cart(c, x0: float, y0: float, w: float = 1.0, h: float = 0.35, r: float = 0.09, label: str | None = None,
         fill="accent", k: float = 0.8):
    """A cart on two wheels: the body from x0, its wheels touch the line y = y0."""
    block(c, x0, y0 + 2 * r, w, h, label, fill=fill, k=k)
    for xc in (x0 + 0.2 * w, x0 + 0.8 * w):
        c.circle((xc, y0 + r), r, color="ink", width=0.8, fill="white")


def spring(c, p, q, coils: int = 6, amp: float = 0.08, ends: float = 0.12, color="ink", width: float = 0.8):
    """A spring as a zigzag from p to q, with straight ends of length `ends`."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.linalg.norm(d)
    u = d / n
    v = np.array([-u[1], u[0]])
    pts = [p, p + ends * u]
    m = 2 * coils
    for i in range(1, m):
        s = ends + (n - 2 * ends) * i / m
        pts.append(p + s * u + (amp if i % 2 else -amp) * v)
    pts += [q - ends * u, q]
    c.path(pts, color=color, width=width)


def pulley(c, centre, r: float = 0.18, color="ink"):
    """A pulley wheel with its axle."""
    c.circle(centre, r, color=color, width=0.8, fill=tint("muted", 0.85))
    c.point(centre, r=1.2)


def fbd(c, origin, forces, dot: float = 2.2, scale: float = 1.0):
    """A free-body diagram: the body as a dot at origin, and one arrow for each force.

    forces is a list of (vector, label, pos) or (vector, label, pos, color); the vector is in the units of the
    drawing (times scale), and the label sits at the tip in the direction pos."""
    o = np.asarray(origin, float)
    for f in forces:
        vec, lab, pos = f[0], f[1], f[2]
        color = f[3] if len(f) > 3 else "ink"
        c.arrow(o, o + scale * np.asarray(vec, float), color=color, width=1.0, label=lab, pos=pos)
    c.point(o, r=dot)


def rope(c, p, q, color="ink"):
    """A string or a rope: a thin straight line."""
    c.segment(p, q, color=color, width=0.6)


def ramp_profile(h: float, run1: float, slope2_deg: float, xmax: float):
    """The track of Galileo's ramps: down from height h over run1, then up a second ramp at slope2_deg until the
    height h (or a level track when the slope is zero), cut at xmax. Gives the points and the place where the ball
    stops (None on the level track)."""
    pts = [(-run1, h), (0.0, 0.0)]
    if slope2_deg <= 0:
        pts.append((xmax, 0.0))
        return pts, None
    run2 = h / math.tan(math.radians(slope2_deg))
    end = min(run2, xmax)
    pts.append((end, end * math.tan(math.radians(slope2_deg))))
    return pts, (run2, h)


def text_yticks(ax, values, fmt: str):
    """Y tick labels as text objects, so that a sidecar can give them a decimal comma. Matplotlib writes its own tick
    labels only when it draws, after the sidecar has run."""
    ax.set_yticks(values)
    ax.set_yticklabels([])
    trans = ax.get_yaxis_transform()
    for v in values:
        ax.annotate(fmt.format(v), (0, v), xycoords=trans, xytext=(-4.5, 0), textcoords="offset points",
                    ha="right", va="center", fontsize=8)
    ax.yaxis.labelpad = 6 + 4.5 * max(len(fmt.format(v)) for v in values)  # the label clears the text ticks

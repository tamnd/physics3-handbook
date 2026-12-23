"""S15, Chapter 2 (Work): the drawing helpers of the figures s15-02-... (the numbers are in _s15_02a.py). An open
arrow for a displacement (as in S14), a bag with a handle, a hand (the outline of S14), a stick person and a sitter
whose head sits on the neck, a flight of stairs, a table, a luggage scale, and the mark of an angle with its label
in the clear space inside the arc.
"""

import math

import numpy as np

from phb.figlib import style


def unit(t):
    """The unit vector at t degrees from the x axis."""
    return np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])


def open_arrow(c, p, q, color="ink", w=0.035, head=0.13):
    """A displacement or a velocity: an open arrow from p to q, a white shaft w wide each side and a head `head`
    long, outlined in thin ink."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / np.hypot(*d)
    n = np.array([-u[1], u[0]])
    b = q - head * u
    pts = [p + w * n, b + w * n, b + 2.6 * w * n, q, b - 2.6 * w * n, b - w * n, p - w * n]
    c.path([tuple(x) for x in pts], color=color, width=style.CTRL, closed=True, fill="white")


def bag(c, center, w, h, angle=0.0, label=None, dashed=False):
    """A bag seen from the side: a box w by h about its centre, turned by `angle` degrees, with a handle on top.
    dashed=True draws it as a grey dashed outline (a place the bag had or will have). Gives back the middle of the
    handle grip and the corners (bottom left, bottom right, top right, top left)."""
    ctr = np.asarray(center, float)
    u, n = unit(angle), unit(angle + 90)

    def at(x, y):
        return ctr + x * u + y * n

    box = [at(-w / 2, -h / 2), at(w / 2, -h / 2), at(w / 2, h / 2), at(-w / 2, h / 2)]
    grip = [at(-0.22 * w, h / 2), at(-0.15 * w, h / 2 + 0.32 * h), at(0.15 * w, h / 2 + 0.32 * h),
            at(0.22 * w, h / 2)]
    if dashed:
        kw = dict(color="muted", width=style.CTRL, dash="dashed")
        c.path([tuple(x) for x in box], closed=True, **kw)
        c.path([tuple(x) for x in grip], **kw)
    else:
        c.path([tuple(x) for x in box], color="ink", width=style.VECTOR, closed=True, fill="muted!25")
        c.path([tuple(x) for x in grip], color="ink", width=style.VECTOR)
    if label:
        c.label(tuple(ctr), label, pos="center")
    return at(0.0, h / 2 + 0.32 * h), box


# a hand, palm up, fingers to the right, the forearm to the lower left (S14)
HAND = [(-0.5, -0.2), (-0.36, -0.06), (-0.18, -0.005), (0.1, 0.0), (0.2, 0.025), (0.26, 0.07), (0.3, 0.06),
        (0.29, 0.0), (0.22, -0.07), (0.05, -0.11), (-0.2, -0.14), (-0.4, -0.27)]


def hand(c, p, s=1.0, turn="up", angle=0.0):
    """A hand with the middle of the palm at p, s units long: "up" palm up, "right" palm to the right (the
    fingers up, the forearm to the lower left, nothing to the right of p), then turned by `angle` degrees."""
    p = np.asarray(p, float)
    u, n = unit(angle), unit(angle + 90)
    pts = []
    for x, y in HAND:
        if turn == "right":
            x, y = min(y, 0.0), x
        pts.append(tuple(p + s * (x * u + y * n)))
    c.path(pts, color="ink", width=style.CTRL, closed=True, fill="muted!15", smooth=True)


def person(c, p, h, arm=-60.0, back=None, lean=0.0, stride=0.13, color="ink"):
    """A stick person of height h with the feet about p, facing right, as ph.person but with the head on the
    neck. arm is the angle of the front arm (degrees, 0 forward), back that of the other arm (None: it hangs
    back), lean moves the neck forward and stride sets the half gap of the feet. Gives back the front hand."""
    x, y = float(p[0]), float(p[1])
    hr = 0.11 * h
    hip, neck = np.array([x, y + 0.48 * h]), np.array([x + lean, y + 0.78 * h])
    c.circle(tuple(neck + (0.0, hr)), hr, color=color, width=style.VECTOR, fill="white")
    for q in (neck, (x - stride * h, y), (x + stride * h, y)):
        c.path([tuple(hip), tuple(q)], color=color, width=style.CURVE)
    sh = neck - (0.0, 0.05 * h)
    tip = sh + 0.32 * h * unit(arm)
    c.path([tuple(sh), tuple(tip)], color=color, width=style.CURVE)
    other = sh + (-0.12 * h, -0.26 * h) if back is None else sh + 0.32 * h * unit(back)
    c.path([tuple(sh), tuple(other)], color=color, width=style.CURVE)
    return tip


def sitter(c, x, y, s=0.62):
    """The sitter of _s15_01a.py (hips at (x, y), facing right, holding the front of the seat) with the head on
    the neck."""
    hip = np.array([x, y])
    neck = hip + (0.03 * s, 0.42 * s)
    hr = 0.1 * s
    c.circle(tuple(neck + (0.0, hr)), hr, color="ink", width=style.VECTOR, fill="white")
    c.path([tuple(hip), tuple(neck)], color="ink", width=style.CURVE)
    knee = hip + (0.3 * s, 0.07 * s)
    c.path([tuple(hip), tuple(knee), tuple(knee + (0.12 * s, -0.08 * s))], color="ink", width=style.CURVE)
    sh = neck - (0.0, 0.05 * s)
    c.path([tuple(sh), tuple(sh + (0.22 * s, -0.2 * s))], color="ink", width=style.CURVE)


def stairs(c, x0, y0, run, rise, n):
    """A flight of n steps from (x0, y0) that rises `rise` over the run `run`, filled down to y0. Gives back the
    nose of each step, from the bottom to the top."""
    dx, dy = run / n, rise / n
    pts, noses = [(x0, y0)], []
    for i in range(n):
        pts += [(x0 + i * dx, y0 + (i + 1) * dy), (x0 + (i + 1) * dx, y0 + (i + 1) * dy)]
        noses.append((x0 + i * dx, y0 + (i + 1) * dy))
    c.path(pts + [(x0 + run, y0)], color=None, closed=True, fill="muted!20", layer=1)
    c.path(pts, color="ink", width=style.VECTOR)
    return noses


def table(c, x0, x1, top, leg=None, thick=0.06, fill="muted!35"):
    """A table seen from the side with its top surface at `top` and its feet on y = top - leg (default 0)."""
    foot = 0.0 if leg is None else top - leg
    c.path([(x0, top - thick), (x1, top - thick), (x1, top), (x0, top)], color="ink", width=style.VECTOR,
           closed=True, fill=fill)
    lw = 0.04
    for xl in (x0 + 0.08, x1 - 0.08 - lw):
        c.path([(xl, foot), (xl + lw, foot), (xl + lw, top - thick), (xl, top - thick)], color="ink",
               width=style.CTRL, closed=True, fill=fill)


def luggage_scale(c, p, angle, length=0.32, w=0.07):
    """A luggage scale from its hook at p along the direction `angle` (degrees): a short hook line, a round
    ended case with a small dial, and a handle loop at the far end. Gives back the middle of the handle."""
    p = np.asarray(p, float)
    u, n = unit(angle), unit(angle + 90)
    a, b = p + 0.06 * length * u, p + 0.2 * length * u
    c.path([tuple(p), tuple(a)], color="ink", width=style.VECTOR)
    case = [b + w / 2 * n, b + 0.62 * length * u + w / 2 * n, b + 0.62 * length * u - w / 2 * n, b - w / 2 * n]
    c.path([tuple(a), tuple(b)], color="ink", width=style.VECTOR)
    c.path([tuple(x) for x in case], color="ink", width=style.VECTOR, closed=True, fill="muted!35")
    dial = b + 0.31 * length * u
    c.circle(tuple(dial), 0.32 * w, color="ink", width=style.CTRL, fill="white")
    e = b + 0.62 * length * u
    loop = [e + 0.3 * w * n, e + 0.1 * length * u + 0.45 * w * n, e + 0.18 * length * u + 0.3 * w * n,
            e + 0.18 * length * u - 0.3 * w * n, e + 0.1 * length * u - 0.45 * w * n, e - 0.3 * w * n]
    c.path([tuple(x) for x in loop], color="ink", width=style.VECTOR)
    return e + 0.12 * length * u


def angle_mark(c, v, a, b, label, r=16.0, at=0.3):
    """The arc of the angle at v from the ray toward a to the ray toward b (counterclockwise), r points, with its
    label centred on the bisector `at` units from v: in the clear space inside the angle, off both rays."""
    v, a, b = (np.asarray(x, float) for x in (v, a, b))
    c.angle(tuple(v), tuple(a), tuple(b), None, r=r)
    t0 = math.atan2(*(a - v)[::-1])
    t1 = math.atan2(*(b - v)[::-1])
    while t1 < t0:
        t1 += 2 * math.pi
    m = (t0 + t1) / 2
    c.label(tuple(v + at * np.array([math.cos(m), math.sin(m)])), label, pos="center")


def porter(c, feet, h=1.75, arm=-35.0, bw=0.5, bh=0.35, stride=0.13, label=None):
    """A porter (a stick person h high, feet at `feet`, facing right) who carries a bag bw by bh by its handle in
    the front hand, the arm at `arm` degrees. Gives back the middle of the grip, where the push of the hand acts,
    and the corners of the bag."""
    grip = person(c, feet, h, arm=arm, stride=stride)
    top = 0.32 * bh + bh / 2
    g, box = bag(c, (grip[0], grip[1] - top), bw, bh, label=label)
    return g, box

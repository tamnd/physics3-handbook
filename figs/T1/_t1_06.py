"""T1, Chapter 6: the drawings and the numbers that several figures of the chapter share.

toy() draws a toy Stirling engine in cross-section, not to scale: a bottom plate, a short can with a foam displacer
inside, a top plate, a power piston in a tube on the top plate, and a flywheel on a post with the two rods to its
crank. vessel() draws a mug or a bowl under it. mid_arrow() puts an arrowhead on a process line of a p-V diagram.

The ideal gas numbers: R = 8.314 J/(mol K) and gamma = 1.40 for air, as in examples/T1/cycle.
"""

import math

from phb.figlib import style, tint

R, GAMMA = 8.314, 1.40
HOT = tint("accent", 0.85)     # hot water
COLD = tint("muted", 0.85)     # cold water and ice
METAL = tint("muted", 0.5)
FOAM = tint("muted", 0.82)


def rect(c, x0, y0, x1, y1, fill=None, color="ink", width=style.VECTOR):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def toy(c, x, y, turn=30.0, tape=False):
    """A toy Stirling engine whose bottom plate has its lower middle at (x, y). turn is the angle of the crank in
    degrees. Gives back the points that the labels need."""
    rect(c, x - 0.8, y, x + 0.8, y + 0.05, METAL)                       # the hot plate
    c.path([(x - 0.74, y + 0.05), (x - 0.74, y + 0.4)], color="ink", width=style.VECTOR)
    c.path([(x + 0.74, y + 0.05), (x + 0.74, y + 0.4)], color="ink", width=style.VECTOR)
    rect(c, x - 0.8, y + 0.4, x + 0.8, y + 0.45, METAL)                 # the cold plate
    d = 0.06 * math.sin(math.radians(turn + 90))                         # the displacer leads by a quarter turn
    c.rounded_rect(x - 0.66, y + 0.13 + d, x + 0.66, y + 0.29 + d, 0.03, color="ink", width=style.CTRL, fill=FOAM)
    # the flywheel and its post
    cx, cy, r, k = x - 0.2, y + 1.3, 0.42, 0.11
    c.path([(cx - 0.05, y + 0.45), (cx - 0.05, cy), (cx + 0.05, cy), (cx + 0.05, y + 0.45)], color="ink",
           width=style.CTRL, fill=METAL)
    c.circle((cx, cy), r, color="ink", width=style.CURVE)
    c.circle((cx, cy), r - 0.06, color="ink", width=style.CONSTR)
    a = math.radians(turn)
    pin_p = (cx + k * math.cos(a), cy + k * math.sin(a))
    pin_d = (cx + k * math.cos(a + math.pi / 2), cy + k * math.sin(a + math.pi / 2))
    # the power piston in its tube
    xp, s = x + 0.42, 0.05 * math.sin(a)
    c.path([(xp - 0.12, y + 0.45), (xp - 0.12, y + 0.82)], color="ink", width=style.VECTOR)
    c.path([(xp + 0.12, y + 0.45), (xp + 0.12, y + 0.82)], color="ink", width=style.VECTOR)
    rect(c, xp - 0.11, y + 0.6 + s, xp + 0.11, y + 0.7 + s, METAL, width=style.CTRL)
    c.path([(xp, y + 0.7 + s), pin_p], color="ink", width=style.CTRL)
    # the rod of the displacer through the cold plate
    xd = x - 0.45
    c.path([(xd, y + 0.29 + d), (xd, y + 0.75 + d)], color="ink", width=style.CTRL)
    c.path([(xd, y + 0.75 + d), pin_d], color="ink", width=style.CTRL)
    c.point(pin_p, r=1.1)
    c.point(pin_d, r=1.1)
    c.point((cx, cy), r=1.4)
    rim = (cx + r * math.cos(math.radians(60)), cy + r * math.sin(math.radians(60)))
    if tape:
        t = math.radians(60)
        u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
        c.polygon([(cx + (r - 0.07) * u[0] + 0.04 * v[0], cy + (r - 0.07) * u[1] + 0.04 * v[1]),
                   (cx + (r + 0.01) * u[0] + 0.04 * v[0], cy + (r + 0.01) * u[1] + 0.04 * v[1]),
                   (cx + (r + 0.01) * u[0] - 0.04 * v[0], cy + (r + 0.01) * u[1] - 0.04 * v[1]),
                   (cx + (r - 0.07) * u[0] - 0.04 * v[0], cy + (r - 0.07) * u[1] - 0.04 * v[1])],
                  fill="white", color="ink", width=style.CTRL)
    return {"hot": (x + 0.8, y + 0.025), "cold": (x + 0.8, y + 0.425), "displacer": (x - 0.66, y + 0.21 + d),
            "piston": (xp + 0.12, y + 0.65 + s), "wheel": (cx, cy), "r": r, "rim": rim}


def vessel(c, x, y, kind="mug", fill=HOT, ice=False):
    """A mug (kind="mug") or a wide bowl whose rim is at height y, centred on x. Gives back the level of the water."""
    if kind == "mug":
        w, h = 0.62, 0.95
        c.polygon([(x - w, y - h), (x + w, y - h), (x + w, y - 0.1), (x - w, y - 0.1)], fill=fill, color=None)
        c.path([(x - w, y), (x - w, y - h), (x + w, y - h), (x + w, y)], color="ink", width=style.CURVE)
        c.path([(x + w, y - 0.2), (x + w + 0.25, y - 0.25), (x + w + 0.27, y - 0.6), (x + w, y - 0.7)], color="ink",
               width=style.CURVE, smooth=True)
        return y - 0.1
    w0, w1, h = 0.95, 0.6, 0.6
    c.polygon([(x - w1, y - h), (x + w1, y - h), (x + w0 - 0.05, y - 0.12), (x - w0 + 0.05, y - 0.12)], fill=fill,
              color=None)
    if ice:
        for (u, v) in ((-0.55, -0.3), (-0.2, -0.24), (0.15, -0.32), (0.5, -0.26), (-0.35, -0.5), (0.3, -0.5)):
            c.polygon([(x + u - 0.11, y + v - 0.09), (x + u + 0.11, y + v - 0.09), (x + u + 0.11, y + v + 0.09),
                       (x + u - 0.11, y + v + 0.09)], fill="white", color="ink", width=style.CONSTR)
    c.path([(x - w0, y), (x - w1, y - h), (x + w1, y - h), (x + w0, y)], color="ink", width=style.CURVE)
    return y - 0.12


def mid_arrow(c, f, p, q, color="accent", width=style.CURVE, t=0.5):
    """An arrowhead at the fraction t of the way from p to q, in the data units of the frame f, pointing to q."""
    a = (p[0] + (t - 0.02) * (q[0] - p[0]), p[1] + (t - 0.02) * (q[1] - p[1]))
    b = (p[0] + (t + 0.02) * (q[0] - p[0]), p[1] + (t + 0.02) * (q[1] - p[1]))
    c.path([f(*a), f(*b)], color=color, width=width, arrow="->")


def band(c, p, q, w, fill, head=1.6, length=0.16):
    """A broad arrow of width w from p to q, along x or along y, for an energy diagram."""
    (x0, y0), (x1, y1) = p, q
    if abs(x1 - x0) > abs(y1 - y0):
        s = 1 if x1 > x0 else -1
        xb = x1 - s * length
        pts = [(x0, y0 - w / 2), (xb, y0 - w / 2), (xb, y0 - head * w / 2), (x1, y0), (xb, y0 + head * w / 2),
               (xb, y0 + w / 2), (x0, y0 + w / 2)]
    else:
        s = 1 if y1 > y0 else -1
        yb = y1 - s * length
        pts = [(x0 - w / 2, y0), (x0 - w / 2, yb), (x0 - head * w / 2, yb), (x0, y1), (x0 + head * w / 2, yb),
               (x0 + w / 2, yb), (x0 + w / 2, y0)]
    c.polygon(pts, fill=fill, color="ink", width=style.CTRL)

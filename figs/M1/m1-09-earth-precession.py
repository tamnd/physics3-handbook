"""M1, Chapter 9, fig:earth-precession. The precession of the Earth's axis, not to scale: the Earth with its equatorial
bulge drawn much too large, its axis tilted by 23.4 degrees from the line at right angles to the plane of the orbit,
and the cone of the axis. The Sun and the Moon pull harder on the near side of the bulge. The north pole of the sky
moves on a circle among the stars, opposite to the spin: Polaris now, Vega in about 12 000 years (refs:
capitaine2003 for the rate)."""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("A side view of the Earth, not to scale, drawn as a flattened ball with a tinted bulge at the equator. A "
       "horizontal dashed line through its centre is the plane of the orbit, and a vertical dashed line is at right "
       "angles to it. The axis of the Earth, an arrow L, is tilted 23.4 degrees from the vertical. Two lines from the "
       "centre make a cone around the vertical, and a flat ellipse at the top of the cone is the path of the axis. "
       "On the ellipse, Polaris is at the tip of the axis now, and Vega is on the opposite side, for about 12 000 "
       "years from now. An arrow on the ellipse shows that the axis turns the opposite way to the spin, once in "
       "about 25 800 years. On the right, an arrow points to the Sun. Arrows from the two sides of the bulge point "
       "the same way: a stronger pull on the near side, a weaker pull on the far side.")

EPS = 23.4


def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=120, rot=0.0):
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = []
    for k in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * k / n)
        x, y = rx * math.cos(t), ry * math.sin(t)
        out.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return out


def star(c, p, r=0.11, color="ink"):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else 0.42 * r
        a = math.radians(90 + 36 * k)
        pts.append((p[0] + rr * math.cos(a), p[1] + rr * math.sin(a)))
    c.polygon(pts, color=color, width=style.CTRL, fill=tint("accent", 0.4))


@figure("m1-09-earth-precession", size=(FULL, 3.0), alt=ALT)
def earth(c):
    c.view(-3.2, 4.2, -1.3, 3.4)
    e = math.radians(EPS)
    ax = (-math.sin(e), math.cos(e))           # the spin axis
    eq = (math.cos(e), math.sin(e))            # the equator, in the page
    H = 2.6
    rc = H * math.tan(e)
    # the plane of the orbit and the line at right angles to it
    c.segment((-3.1, 0), (2.4, 0), color="muted", width=style.CTRL, dash="dashed")
    c.text((-3.1, 0.02), "plane of the orbit", pos="above right", color="mutedtext")
    c.segment((0, -1.1), (0, H + 0.35), color="muted", width=style.CTRL, dash="dashed")
    # the cone and the path of the pole
    c.segment((0, 0), (rc, H), color="muted", width=style.CONSTR)
    c.segment((0, 0), (-rc, H), color="muted", width=style.CONSTR)
    c.path(ellipse(0, H, rc, 0.32), color="muted", width=style.CTRL, closed=True)
    c.path(ellipse(0, H, rc, 0.32, 160, 105), color="ink", width=style.VECTOR, arrow="->")
    c.text((0, H + 0.32), "one turn in 25 800 years", pos="above", color="mutedtext")
    # the Earth with its bulge, drawn much too large
    c.path(ellipse(0, 0, 0.95, 0.80, rot=EPS), color="ink", width=style.VECTOR, closed=True, fill=tint("accent", 0.85))
    c.path(ellipse(0, 0, 0.95, 0.80, -22, 22, rot=EPS), color=None, closed=True, fill=tint("accent", 0.55))
    c.path(ellipse(0, 0, 0.95, 0.80, 158, 202, rot=EPS), color=None, closed=True, fill=tint("accent", 0.55))
    c.segment((-0.95 * eq[0], -0.95 * eq[1]), (0.95 * eq[0], 0.95 * eq[1]), color="ink", width=style.CTRL)
    c.text((0.95 * eq[0] - 0.05, 0.95 * eq[1] + 0.12), "bulge", pos="above right", color="mutedtext")
    # the axis
    c.segment((-1.0 * ax[0], -1.0 * ax[1]), (0, 0), color="ink", width=style.VECTOR)
    top = (H / math.cos(e) * ax[0], H / math.cos(e) * ax[1])
    c.arrow((0, 0), (0.86 * top[0], 0.86 * top[1]), color="ink", width=style.CURVE, label=r"\mathbf{L}", pos="left",
            at=0.7)
    c.segment((0.86 * top[0], 0.86 * top[1]), top, color="ink", width=style.CTRL)
    c.arc((0, 0), 1.45, 90, 90 + EPS, color="ink", width=style.CTRL)
    c.label((1.45 * math.cos(math.radians(90 + EPS / 2)), 1.45 * math.sin(math.radians(90 + EPS / 2))),
            r"23.4^\circ", pos="above", size="footnotesize")
    # the pole stars
    star(c, (-rc, H))
    c.text((-rc - 0.15, H), "Polaris, now", pos="left")
    star(c, (rc, H))
    c.text((rc + 0.15, H), "Vega, in 12 000 years", pos="right")
    # the pull of the Sun and the Moon on the bulge
    near = (0.95 * eq[0], 0.95 * eq[1])
    far = (-0.95 * eq[0], -0.95 * eq[1])
    c.arrow(near, (near[0] + 1.25, near[1] - 0.10), color="accent", width=style.CURVE)
    c.text((near[0] + 1.3, near[1] - 0.1), "stronger pull", pos="right")
    c.arrow(far, (far[0] + 0.7, far[1] + 0.05), color="accent", width=style.CURVE)
    c.text(far, "weaker pull", pos="below left")
    c.arrow((2.6, 0), (3.6, 0), color="mutedtext", width=style.VECTOR)
    c.text((3.6, 0), "to the Sun", pos="below left", color="mutedtext")

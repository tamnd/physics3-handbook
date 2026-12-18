"""E1, Chapter 1, fig:chg-torsion-balance. Coulomb's torsion balance, a simplified side view.

A glass cylinder with a glass lid; a tube rises from the lid to the torsion head, which has a pointer and a scale of
degrees. A thin silver wire hangs from the head down the tube and holds a light horizontal needle, with a small pith
ball at one end and a paper counterweight at the other. A second ball on an insulating rod through the lid is fixed
beside the moving ball. A band with a scale in degrees runs around the cylinder at the height of the needle. Not to
scale: Coulomb's cylinder was about 30 cm across and his wire about 75 cm long.
"""

import math

from phb.figlib import figure, style, tint

RX, RY = 2.0, 0.32             # the half axes of the ellipses that draw the circular rims of the cylinder
Y0, Y1 = 0.0, 2.1              # the bottom and the top of the cylinder
YN = 1.15                      # the height of the needle and of the scale band
TUBE = 0.13                    # the half width of the tube
YT = 3.55                      # the top of the tube
BALL = 0.12                    # the radius of the two balls

ALT = ("A sketch of Coulomb's torsion balance. A glass cylinder holds a light horizontal needle hung from a thin "
       "silver wire. The needle carries a small pith ball at one end and a paper counterweight at the other. A second "
       "ball on an insulating rod is fixed inside the cylinder. A scale in degrees runs around the cylinder. At the "
       "top, a torsion head with a pointer and a scale lets the experimenter twist the wire by a measured angle.")


def ellipse(c, cx, cy, rx, ry, t0=0.0, t1=360.0, **kw):
    n = 72
    pts = [(cx + rx * math.cos(math.radians(t0 + (t1 - t0) * k / n)),
            cy + ry * math.sin(math.radians(t0 + (t1 - t0) * k / n))) for k in range(n + 1)]
    c.path(pts, **kw)


def leader(c, p, q, words, pos):
    """A thin line from the part at p to the words at q."""
    c.segment(p, q, color="muted", width=style.CONSTR)
    c.text(q, words, pos=pos, size="footnotesize")


@figure("e1-01-torsion-balance", size=(4.5, 3.4), alt=ALT)
def torsion_balance(c):
    glass = tint("series2", 0.93)
    # the cylinder: body, rims, and the lid
    c.polygon([(-RX, Y0), (RX, Y0), (RX, Y1), (-RX, Y1)], color=None, fill=glass, layer=0)
    ellipse(c, 0, Y0, RX, RY, 180, 360, color=None, fill=glass, layer=0)
    c.segment((-RX, Y0), (-RX, Y1), color="muted", width=style.VECTOR)
    c.segment((RX, Y0), (RX, Y1), color="muted", width=style.VECTOR)
    ellipse(c, 0, Y0, RX, RY, 180, 360, color="muted", width=style.VECTOR)
    ellipse(c, 0, Y0, RX, RY, 0, 180, color="muted", width=style.CONSTR, dash="dashed")
    ellipse(c, 0, Y1, RX, RY, color="muted", width=style.VECTOR, fill=tint("series2", 0.85))
    # the scale band in degrees, on the front of the cylinder at the height of the needle
    ellipse(c, 0, YN - 0.12, RX, RY, 180, 360, color="ink", width=style.CTRL)
    for k in range(-17, 18):
        t = math.radians(270 + 5 * k)
        x, y = RX * math.cos(t), YN - 0.12 + RY * math.sin(t)
        c.segment((x, y), (x, y + (0.14 if k % 3 == 0 else 0.08)), color="ink", width=style.CTRL)
    # the tube and the torsion head with its pointer and scale
    c.polygon([(-TUBE, Y1), (TUBE, Y1), (TUBE, YT), (-TUBE, YT)], color="muted", width=style.CTRL, fill=glass)
    hx, hy = 0.5, 0.12
    c.polygon([(-hx, YT), (hx, YT), (hx, YT + 0.18), (-hx, YT + 0.18)], color="ink", width=style.CTRL,
              fill=tint("muted", 0.8))
    ellipse(c, 0, YT, hx, hy, 180, 360, color="ink", width=style.CTRL, fill=tint("muted", 0.8))
    ellipse(c, 0, YT + 0.18, hx, hy, color="ink", width=style.CTRL, fill=tint("muted", 0.9))
    for k in range(-5, 6):
        t = math.radians(270 + 14 * k)
        x, y = hx * math.cos(t), YT + hy * math.sin(t)
        c.segment((x, y), (x, y + 0.07), color="ink", width=style.CONSTR)
    c.polygon([(-0.07, YT + 0.2), (0.07, YT + 0.2), (0.07, YT + 0.36), (-0.07, YT + 0.36)], color="ink",
              width=style.CTRL, fill=tint("muted", 0.8))                                          # the knob
    c.polygon([(0.1, YT - 0.32), (0.2, YT - 0.32), (0.15, YT - 0.14)], color="ink", width=style.CONSTR,
              fill="ink")                                                                   # the fixed pointer
    leader(c, (hx, YT + 0.1), (1.25, YT + 0.1), "torsion head", "right")
    # the silver wire and the needle, seen a little from above
    c.segment((0, YT), (0, YN), color="ink", width=style.CONSTR)
    leader(c, (0, 2.95), (1.25, 2.95), "silver wire", "right")
    a, b = (-1.35, YN + 0.12), (1.45, YN - 0.12)
    c.segment(a, b, color="ink", width=style.CTRL)
    c.polygon([(a[0] - 0.05, a[1] - 0.18), (a[0] + 0.05, a[1] - 0.2), (a[0] + 0.05, a[1] + 0.2),
               (a[0] - 0.05, a[1] + 0.22)], color="ink", width=style.CONSTR, fill="white")              # paper
    c.circle(b, BALL, color="ink", width=style.CTRL, fill=tint("muted", 0.75))                         # pith ball
    # the fixed ball on its insulating rod through the lid
    f = (0.88, YN + 0.12)            # the fixed ball, just above the needle
    c.segment((f[0], Y1 - 0.25), (f[0], f[1] + BALL), color="series2", width=2.4)
    c.circle(f, BALL, color="ink", width=style.CTRL, fill=tint("muted", 0.75))
    xn = -0.7
    leader(c, (xn, a[1] + (b[1] - a[1]) * (xn - a[0]) / (b[0] - a[0])), (xn, 1.55), "needle", "above")
    leader(c, (f[0] + BALL * 0.8, f[1] + BALL * 0.5), (1.25, 2.55), "fixed ball", "right")
    leader(c, (b[0] + BALL, b[1]), (2.35, YN + 0.45), "moving ball", "right")
    leader(c, (a[0] - 0.06, a[1]), (-2.35, YN + 0.45), "counterweight", "left")
    leader(c, (-1.05, YN - 0.3), (-2.35, YN - 0.55), "scale in degrees", "left")

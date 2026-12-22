"""F2, Chapter 6, fig:prp-exr-cylinder (exr:prp-cylinder). A metal cylinder standing on its end, drawn with an
elliptic top, with its diameter D marked across the top and its height h marked up its side; beside it, a micrometer
(frame, anvil, spindle, sleeve and thimble) and a kitchen scale. The cylinder is drawn with h/D = 2.5, the ratio of
the exercise, but no numbers are printed; the assert checks the ratio.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

D, H = 0.6, 1.5
assert abs(H / D - 50.0 / 20.0) < 1e-12
E = 0.08  # the half height of the ellipses of the ends

ALT = ("Three objects side by side. On the left, a metal cylinder standing on one end, with a double arrow "
       "labelled D across its top and a double arrow labelled h up its side. In the middle, a micrometer: a curved "
       "frame with an anvil and a spindle facing each other, and a sleeve and a thimble on the right. On the right, a "
       "kitchen scale with a flat pan and a display on its front.")


def ellipse(x0, x1, y, a0, a1):
    xm, r = (x0 + x1) / 2, (x1 - x0) / 2
    return [(xm + r * math.cos(math.radians(a)), y + E * math.sin(math.radians(a)))
            for a in [a0 + (a1 - a0) * k / 40 for k in range(41)]]


@figure("f2-06-exr-cylinder", size=(WIDE, 1.9), alt=ALT)
def exr_cylinder(c):
    x0, x1 = 0.3, 0.3 + D
    body = ellipse(x0, x1, 0, 180, 360) + ellipse(x0, x1, H, 0, 180)
    c.polygon(body, color="ink", width=style.CURVE, fill=tint("muted", 0.75))
    c.polygon(ellipse(x0, x1, H, 0, 360), color="ink", width=style.CTRL, fill=tint("muted", 0.88))
    ph.dimension(c, (x0, H + E), (x1, H + E), "D", offset=0.18)
    ph.dimension(c, (x0, 0), (x0, H), "h", offset=0.2)
    # the micrometer: frame, anvil and spindle on the line y = ym
    ym, xa, xs = 0.8, 1.55, 1.8
    c.arc((1.68, 0.5), 0.25, 180, 360, color="ink", width=2.4)
    c.segment((1.43, 0.5), (1.43, ym), color="ink", width=2.4)
    c.segment((1.93, 0.5), (1.93, ym - 0.08), color="ink", width=2.4)
    c.polygon([(1.43, ym - 0.05), (xa, ym - 0.05), (xa, ym + 0.05), (1.43, ym + 0.05)], color="ink",
              width=style.CTRL, fill="light")
    c.polygon([(xs, ym - 0.04), (1.95, ym - 0.04), (1.95, ym + 0.04), (xs, ym + 0.04)], color="ink",
              width=style.CTRL, fill="light")
    c.polygon([(1.93, ym - 0.08), (2.35, ym - 0.08), (2.35, ym + 0.08), (1.93, ym + 0.08)], color="ink",
              width=style.CTRL, fill=tint("muted", 0.88))
    c.segment((1.97, ym), (2.33, ym), color="ink", width=0.4)
    for k in range(8):
        x = 1.99 + 0.045 * k
        c.segment((x, ym), (x, ym + (0.05 if k % 2 == 0 else 0.03)), color="ink", width=0.4)
    c.rounded_rect(2.35, ym - 0.12, 2.68, ym + 0.12, 0.02, color="ink", width=style.CTRL, fill=tint("muted", 0.7))
    for k in range(1, 6):
        x = 2.35 + 0.055 * k
        c.segment((x, ym - 0.12), (x, ym + 0.12), color="ink", width=0.4)
    c.rounded_rect(2.68, ym - 0.06, 2.8, ym + 0.06, 0.015, color="ink", width=style.CTRL, fill="light")
    c.label((1.68, 0.25), r"\text{micrometer}", pos="below", gap=3)
    # the scale
    c.rounded_rect(3.2, 0.0, 4.3, 0.3, 0.04, color="ink", width=style.CURVE, fill="light")
    c.rounded_rect(3.5, 0.07, 4.0, 0.22, 0.02, color="ink", width=style.CTRL, fill="white")
    c.polygon([(3.3, 0.3), (4.2, 0.3), (4.2, 0.36), (3.3, 0.36)], color="ink", width=style.CTRL, fill="muted")
    c.label((3.75, 0.0), r"\text{scale}", pos="below", gap=3)

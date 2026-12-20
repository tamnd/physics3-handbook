"""E1, Chapter 1, fig:chg-balloon-setup. The balloon lab: two rubbed balloons hang from one point.

(a) The front view, as the photo sees it, to scale for the trial of the text: threads of L = 1.00 m to the centres,
balloons 25 cm across, centres d = 0.40 m apart, so sin(theta) = d / (2L) = 0.20 and theta = 11.5 degrees. A ruler
behind the balloons at the height of the centres. (b) The side view: the phone at the height of the centres, at least
2 m in front (the distance is not to scale).
"""

import math

from _e1_01 import NEG, sign

from phb.figlib import FULL, figure, style, tint

L, D, RB = 1.00, 0.40, 0.125
TH = math.asin(D / (2 * L))
assert round(math.degrees(TH), 1) == 11.5
S = 5.0   # drawing units per metre

ALT = ("Two equal balloons hang from one point on a shelf by threads of length L. After both are rubbed, they push "
       "each other apart, and each thread makes an angle theta with the vertical. The distance between the centres "
       "of the balloons is d. A ruler is held behind the balloons at the height of their centres, and a phone takes "
       "a photo from the front.")


def shelf(c, x0, x1, y):
    c.segment((x0, y), (x1, y), color="ink", width=style.CURVE)
    n = int((x1 - x0) / 0.25)
    for i in range(n):
        x = x0 + 0.12 + i * 0.25
        c.segment((x, y), (x + 0.16, y + 0.16), color="muted", width=style.CONSTR)


def balloon(c, p, r, signs=True):
    """A balloon: a disc a little taller than wide, with the knot at the top towards the thread."""
    pts = [(p[0] + r * math.cos(t), p[1] + 1.08 * r * math.sin(t)) for t in [2 * math.pi * i / 90 for i in range(90)]]
    c.polygon(pts, color=NEG, width=style.CTRL, fill=tint(NEG, 0.82))
    if signs:
        for a in (30, 100, 170, 240, 310):
            t = math.radians(a)
            sign(c, (p[0] + 0.62 * r * math.cos(t), p[1] + 0.62 * r * math.sin(t)), -1, size="small")


def ruler(c, x0, x1, y, h=0.22):
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.03, color="muted", width=style.CTRL, fill=tint("series2", 0.8))
    n = int(round((x1 - x0) / (0.1 * S)))
    for i in range(n + 1):
        x = x0 + i * 0.1 * S
        c.segment((x, y + h / 2), (x, y + h / 2 - (0.12 if i % 5 == 0 else 0.06)), color="ink", width=style.CONSTR)


@figure("e1-01-balloon-setup", size=(FULL, 3.4), panels=2, ratios=(1, 1.25), alt=ALT)
def setup(a, b):
    top = (0.0, 0.0)
    yc = -L * math.cos(TH) * S
    cl, cr = (-L * math.sin(TH) * S, yc), (L * math.sin(TH) * S, yc)
    # (a) front view
    shelf(a, -1.6, 1.6, 0.0)
    a.segment(top, (0, yc - 0.3), color="muted", width=style.CONSTR, dash="dashed")
    ruler(a, -2.0, 2.0, yc)
    for cc in (cl, cr):
        a.segment(top, cc, color="ink", width=style.CTRL)
        balloon(a, cc, RB * S)
    a.angle(top, cl, (0, -1), label="\\theta", r=34)
    a.angle(top, (0, -1), cr, label="\\theta", r=34)
    a.label((cl[0] / 2, yc / 2), "L", pos="left", gap=4)
    a.arrow((cl[0], yc - RB * S * 1.08 - 0.35), (cr[0], yc - RB * S * 1.08 - 0.35), color="ink", width=style.CTRL,
            both=True)
    for cc in (cl, cr):
        a.segment((cc[0], yc - 0.1), (cc[0], yc - RB * S * 1.08 - 0.45), color="muted", width=style.CONSTR,
                  dash="dotted")
    a.label((0, yc - RB * S * 1.08 - 0.35), "d", pos="below", gap=3)
    a.text((2.0, yc), "ruler", pos="right", size="footnotesize")
    a.caption = "front view"
    # (b) side view: the threads lie one behind the other
    shelf(b, -0.8, 0.8, 0.0)
    b.segment(top, (0, yc), color="ink", width=style.CTRL)
    b.rounded_rect(-RB * S - 0.18, yc - 0.11, -RB * S - 0.06, yc + 0.11 + 0.9, 0.02, color="muted",
                   width=style.CTRL, fill=tint("series2", 0.8))
    balloon(b, (0, yc), RB * S)
    xp = 4.6
    b.rounded_rect(xp - 0.08, yc - 0.45, xp + 0.08, yc + 0.45, 0.06, color="ink", width=style.VECTOR,
                   fill=tint("muted", 0.6))
    b.segment((xp - 0.1, yc), (RB * S + 0.15, yc), color="muted", width=style.CTRL, dash="dashed")
    y = yc - 1.25
    b.arrow((0, y), (xp, y), color="ink", width=style.CTRL, both=True)
    b.segment((2.15, y - 0.12), (2.25, y + 0.12), color="ink", width=style.CTRL)
    b.segment((2.3, y - 0.12), (2.4, y + 0.12), color="ink", width=style.CTRL)
    b.label((1.1, y), "\\geq 2\\ \\mathrm{m}", pos="below", size="footnotesize")
    b.text((xp, yc + 0.45), "phone", pos="above", size="footnotesize")
    b.text((-RB * S - 0.12, yc + 1.05), "ruler", pos="above", size="footnotesize")
    b.caption = "side view"

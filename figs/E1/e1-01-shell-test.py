"""E1, Chapter 1, fig:chg-shell-test. The null test of Cavendish (1773), simplified.

(a) A small metal sphere stands on an insulating support inside a hollow metal sphere made of two hemispheres; a short
wire through a hole joins them, and the outer sphere is charged: the charge sits on its outer surface. (b) The wire is
taken out. (c) The hemispheres are opened and taken away; an electroscope touched to the inner sphere shows no charge.
"""

import math

from _e1_01 import ring_signs

from phb.figlib import FULL, figure, style, tint

RI, RO = 0.35, 1.0             # the radii of the inner sphere and of the hemispheres
NS = 10                        # the number of + signs on the outer surface
STEM = "series2"               # the colour of the insulating support (as the insulators of chapter figures)
YB = -1.55                     # the base of the support

ALT = ("Three panels. Panel a: a small metal sphere on an insulating support inside a larger hollow sphere made of two "
       "hemispheres; a wire connects them, and the outer sphere carries positive charge on its outer surface. Panel "
       "b: the wire is removed. Panel c: the hemispheres are opened and taken away, and an electroscope touched to "
       "the inner sphere shows no charge.")


def frame(c):
    c.path([(-1.85, YB - 0.3), (1.85, 1.62)], color=None)


def inner(c):
    c.segment((0, -RI), (0, YB), color=STEM, width=2.6)
    c.segment((-0.3, YB), (0.3, YB), color="muted", width=1.2)
    c.circle((0, 0), RI, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))


def hemisphere(c, cx, cy, side):
    """A thin metal hemisphere with centre (cx, cy), open towards -side, with + signs on its outer surface."""
    a0, a1 = (-90, 90) if side > 0 else (90, 270)
    pts = [(cx + RO * math.cos(math.radians(a0 + (a1 - a0) * k / 60)),
            cy + RO * math.sin(math.radians(a0 + (a1 - a0) * k / 60))) for k in range(61)]
    c.path(pts, color="ink", width=2.0)
    ring_signs(c, (cx, cy), RO + 0.14, NS // 2, 1, a0, a1, size="scriptsize")


def closed(c, wire):
    frame(c)
    inner(c)
    hemisphere(c, 0.02, 0, 1)
    hemisphere(c, -0.02, 0, -1)
    if wire:
        c.segment((0, RI), (0, RO + 0.12), color="ink", width=style.CTRL)
        c.text((0, RO + 0.12), "wire", pos="above", size="footnotesize")


def opened(c):
    frame(c)
    inner(c)
    hemisphere(c, 0.8, 0.6, 1)
    hemisphere(c, -0.8, 0.6, -1)
    # a small electroscope, its probe touching the inner sphere
    jx, jy, w, h = 1.1, -1.5, 0.32, 0.5
    c.rounded_rect(jx - w, jy, jx + w, jy + h, 0.08, color="muted", width=style.CTRL, fill=tint("series2", 0.92))
    top = (jx, jy + h + 0.22)
    c.segment(top, (jx, jy + 0.18), color="ink", width=style.CTRL)
    c.segment((jx, jy + 0.22), (jx - 0.015, jy + 0.06), color="series2", width=1.8)
    c.segment((jx, jy + 0.22), (jx + 0.015, jy + 0.06), color="series2", width=1.8)
    t = math.radians(-50)
    touch = (RI * math.cos(t), RI * math.sin(t))
    c.segment(top, touch, color="ink", width=style.CTRL)
    c.circle(top, 0.07, color="ink", width=style.CTRL, fill=tint("muted", 0.8))
    c.text((jx, jy), "no charge", pos="below", size="footnotesize")


@figure("e1-01-shell-test", size=(FULL, 1.9), panels=3, alt=ALT)
def shell_test(a, b, cc):
    closed(a, True)
    a.caption = "connected"
    closed(b, False)
    b.caption = "wire removed"
    opened(cc)
    cc.caption = "opened"

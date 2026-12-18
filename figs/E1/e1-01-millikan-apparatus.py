"""E1, Chapter 1, fig:chg-millikan-apparatus. Millikan's oil-drop apparatus in cross-section, simplified.

An atomizer sprays oil into a chamber above two horizontal plates; drops fall through a small hole in the upper
plate. A lamp lights the space between the plates from the side, and a microscope looks at the bright drop; two
cross-hairs about 1 cm apart mark the timing distance. A battery of about 3400 V drives the plates through a switch,
and an X-ray tube can make ions in the air between the plates. One unit of the drawing is 10 mm, so the plates are
drawn 16.00 mm apart and the cross-hairs 10 mm apart.
"""

import math

from phb.figlib import FULL, figure, style, tint

MM = 0.1                 # drawing units per millimetre
D_MM = 16.00             # plate separation, mm
HAIR_MM = 10.0           # cross-hair separation, mm (about 1 cm)
VOLT = 3400              # battery, V

UP = 0.5                 # lower face of the upper plate
LO = UP - D_MM * MM      # upper face of the lower plate
T = 0.12                 # plate thickness
YD = (UP + LO) / 2       # height of the drop and of the light beam
H1, H2 = YD + HAIR_MM * MM / 2, YD - HAIR_MM * MM / 2

assert abs((UP - LO) / MM - 16.00) < 1e-9 and abs((H1 - H2) / MM - 10.0) < 1e-9
assert LO < H2 < H1 < UP and VOLT == 3400

ALT = ("A cross-section of the Millikan apparatus. An atomizer sprays oil drops into a chamber above two horizontal "
       "brass plates, 16 mm apart. A few drops fall through a small hole in the upper plate. A lamp lights the space "
       "between the plates from the side, and a microscope looks at it from the front, with two cross-hairs about one "
       "centimetre apart. A battery of about 3400 volts connects to the plates through a switch. An X-ray tube to the "
       "side can make ions in the air between the plates.")

XW = 2.6                 # chamber walls at x = +-XW
YB, YT = -1.75, 2.25     # chamber bottom and top
XP = 2.2                 # plates reach x = +-XP
HOLE = 0.07
YC = -2.45               # height of the battery circuit


def tube(c, p, q, w, **kw):
    """A straight tube of width w from p to q, as a closed polygon."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    c.polygon([(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)], **kw)


def ellipse(c, centre, rx, ry, **kw):
    pts = [(centre[0] + rx * math.cos(2 * math.pi * k / 48), centre[1] + ry * math.sin(2 * math.pi * k / 48))
           for k in range(48)]
    c.polygon(pts, **kw)


@figure("e1-01-millikan-apparatus", size=(FULL, 3.4), alt=ALT)
def apparatus(c):
    brass = tint("series4", 0.55)
    # the light beam from the lamp, behind everything
    c.region([(-3.35, YD - 0.16), (0.25, YD - 0.1), (0.25, YD + 0.1), (-3.35, YD + 0.16)], color="series2", k=0.75)
    # chamber with side windows
    c.rounded_rect(-XW, YB, XW, YT, 0.15, color="ink", width=style.CURVE)
    for x in (-XW, XW):
        c.polygon([(x - 0.06, YD - 0.38), (x + 0.06, YD - 0.38), (x + 0.06, YD + 0.38), (x - 0.06, YD + 0.38)],
                  color="ink", width=style.CTRL, fill="white")
    # the plates, the upper one with a hole in the middle
    for x0, x1 in ((-XP, -HOLE), (HOLE, XP)):
        c.polygon([(x0, UP), (x1, UP), (x1, UP + T), (x0, UP + T)], color="ink", width=style.CTRL, fill=brass)
    c.polygon([(-XP, LO - T), (XP, LO - T), (XP, LO), (-XP, LO)], color="ink", width=style.CTRL, fill=brass)
    c.text((1.5, UP + T), "plate", pos="above", size="scriptsize")
    c.text((1.5, LO - T), "plate", pos="below", size="scriptsize")
    # atomizer: a bulb and a nozzle through the upper left wall, and the mist
    c.circle((-3.55, 2.65), 0.28, color="ink", width=style.CTRL, fill=tint("muted", 0.7))
    tube(c, (-3.3, 2.5), (-2.25, 1.85), 0.1, color="ink", width=style.CTRL, fill=tint("muted", 0.85))
    c.text((-3.55, 2.95), "atomizer", pos="above", size="scriptsize")
    mist = [(-2.0, 1.75), (-1.75, 1.55), (-1.8, 1.9), (-1.45, 1.75), (-1.5, 1.35), (-1.2, 1.55), (-1.1, 1.9),
            (-0.95, 1.2), (-0.8, 1.65), (-0.6, 1.4), (-0.45, 1.8), (-0.3, 1.1), (-0.15, 1.5), (0.1, 1.25),
            (0.3, 1.65), (0.45, 1.05), (0.6, 1.45), (-0.7, 0.95), (0.05, 0.85)]
    for p in mist:
        c.circle(p, 0.025, color="muted", width=0.3, fill="muted")
    c.path([(0.0, 0.85), (0.0, UP + T)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([(0.0, UP), (0.0, YD + 0.06)], color="muted", width=style.CONSTR, dash="dotted")
    # the drop between the cross-hairs
    for y in (H1, H2):
        c.segment((-0.4, y), (0.4, y), color="ink", width=style.CONSTR, dash="dashed")
    c.circle((0.0, YD), 0.05, color="series2", width=style.CTRL, fill=tint("series2", 0.3))
    c.text((0.08, YD), "oil drop", pos="right", size="scriptsize")
    c.text((0.42, H1), "cross-hairs", pos="right", size="scriptsize")
    c.arrow((-0.55, H2), (-0.55, H1), color="ink", width=style.CONSTR, both=True)
    c.label((-0.6, H2 + 0.12), "\\approx 1\\ \\mathrm{cm}", pos="left", size="scriptsize")
    c.arrow((-2.0, LO), (-2.0, UP), color="ink", width=style.CONSTR, both=True)
    c.label((-1.95, UP - 0.22), "16.00\\ \\mathrm{mm}", pos="right", size="scriptsize")
    # lamp on the left
    c.rounded_rect(-3.95, YD - 0.32, -3.35, YD + 0.32, 0.08, color="ink", width=style.CTRL, fill=tint("series2", 0.6))
    c.text((-3.65, YD - 0.32), "lamp", pos="below", size="scriptsize")
    # microscope on the right, looking at the drop through the window
    a = math.radians(-25)
    p0 = (XW + 0.12, YD - 0.22)
    p1 = (p0[0] + 1.3 * math.cos(a), p0[1] + 1.3 * math.sin(a))
    tube(c, p0, p1, 0.2, color="ink", width=style.CTRL, fill=tint("muted", 0.8))
    p2 = (p1[0] + 0.3 * math.cos(a), p1[1] + 0.3 * math.sin(a))
    tube(c, p1, p2, 0.3, color="ink", width=style.CTRL, fill=tint("muted", 0.6))
    c.text((p2[0] - 0.1, p2[1] - 0.18), "microscope", pos="below", size="scriptsize")
    # X-ray tube on the upper right, aimed at the space between the plates
    ellipse(c, (3.6, 1.45), 0.55, 0.28, color="ink", width=style.CTRL, fill=tint("series3", 0.8))
    c.text((3.6, 1.73), "X-ray tube", pos="above", size="scriptsize")
    s0, e0 = (3.3, 1.22), (XW + 0.1, YD + 0.2)
    dx, dy = e0[0] - s0[0], e0[1] - s0[1]
    L = math.hypot(dx, dy)
    for k in (-1, 0, 1):
        o = (-dy / L * 0.09 * k, dx / L * 0.09 * k)
        c.arrow((s0[0] + o[0], s0[1] + o[1]), (e0[0] + o[0], e0[1] + o[1]), color="series3", width=style.CONSTR,
                dash="dashed")
    # the circuit: upper plate -> switch -> battery -> lower plate
    xl, xr = -2.95, 0.6
    c.path([(-XP, UP + T / 2), (xl, UP + T / 2), (xl, YC), (-2.05, YC)], color="ink", width=style.CTRL)
    c.point((-2.05, YC), r=1.2)
    c.point((-1.45, YC), r=1.2)
    c.segment((-2.05, YC), (-1.5, YC + 0.3), color="ink", width=style.CTRL)
    c.text((-1.75, YC - 0.08), "switch", pos="below", size="scriptsize")
    c.segment((-1.45, YC), (-0.12, YC), color="ink", width=style.CTRL)
    for x, h, w in ((-0.12, 0.26, style.CTRL), (-0.02, 0.13, 1.4), (0.08, 0.26, style.CTRL), (0.18, 0.13, 1.4)):
        c.segment((x, YC - h), (x, YC + h), color="ink", width=w)
    c.label((0.03, YC - 0.28), f"{VOLT}\\ \\mathrm{{V}}", pos="below", size="scriptsize")
    c.path([(0.18, YC), (xr, YC), (xr, LO - T)], color="ink", width=style.CTRL)

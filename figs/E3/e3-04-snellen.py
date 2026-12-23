"""E3, Chapter 4, fig:opi-snellen. Snellen's letters and the minute of arc.

(a) A letter E on a grid of 5 x 5 squares, in minutes of arc: the letter covers 5', each stroke and each gap 1'.
(b) The eye at 6 m from the letter, not to scale: the letter is 6 m x 5 x 2.91e-4 = 8.7 mm tall (SNELLEN_H, asserted
in _e3_04b). The rays from the top and the bottom of the letter cross at the nodal point N of the reduced eye, RE_NR
in front of the retina, and make the angle of 5' there. The eye of _e3_04 (s units per mm).
(c) To scale, in um: the image of one stroke of 1' on the retina, a band 16.7 mm x 2.91e-4 = 4.9 um wide (STROKE),
on the cones of fig:opi-airy-cones (CONE = 2.4 um apart): about two cones wide.
"""

from _e3_02 import mark, ray
from _e3_04 import EYE_L, RE_NR, W, eye
from _e3_04b import CONE, STROKE, cones, hex_centres
from phb.figlib import figure, style
from phb.figlib import physics as ph

# the E on its grid: the three arms and the back, in grid squares (x from 0 to 5, y from 0 to 5)
E_RECTS = [(0, 0, 5, 1), (0, 2, 5, 3), (0, 4, 5, 5), (0, 0, 1, 5)]

H = 1.6            # (b) the drawn height of the letter
XE = 4.2           # (b) the vertex of the cornea
S_EYE = 0.10       # (b) drawing units per mm of the eye
assert abs(RE_NR - 16.67) < 0.01

X0, X1, Y0, Y1 = -5.4, 5.4, -5.3, 5.3   # (c) the patch of the retina, um
R_CONE = 1.1

ALT = ("Three drawings. (a) A letter E on a grid of five by five squares. The letter is five squares tall, marked as "
       "5 minutes of arc, and each of its three strokes and two gaps is one square, marked as 1 minute of arc. (b) An "
       "eye 6 metres from the letter, not to scale. The letter is 8.7 millimetres tall. Rays from its top and its "
       "bottom cross inside the eye and reach the retina; at the eye they make an angle of 5 minutes of arc. (c) The "
       "image of one stroke on the retina, a band 4.9 micrometres wide, drawn to scale over the cones, which lie 2.4 "
       "micrometres apart: the band is about two cones wide.")


def letter_e(c, x0, y0, s, color="ink"):
    """The letter E of E_RECTS, its lower left corner at (x0, y0), s units per grid square."""
    for a, b, p, q in E_RECTS:
        c.path([(x0 + s * a, y0 + s * b), (x0 + s * p, y0 + s * b), (x0 + s * p, y0 + s * q),
                (x0 + s * a, y0 + s * q)], color=None, closed=True, fill=color)


@figure("e3-04-snellen", size=(W(1.0), 1.8), panels=3, ratios=(1.35, 1.8, 1.3), share=False, alt=ALT)
def snellen(a, b, c):
    # (a) the letter on its grid
    letter_e(a, 0.0, 0.0, 1.0, color="ink!80")
    for k in range(6):
        a.segment((k, 0.0), (k, 5.0), color="muted", width=style.CONSTR, layer=3)
        a.segment((0.0, k), (5.0, k), color="muted", width=style.CONSTR, layer=3)
    ph.dimension(a, (-0.6, 0.0), (-0.6, 5.0), "5'", offset=1e-9, ext=False)
    for y in (4.0, 5.0):
        a.segment((5.1, y), (6.0, y), color="muted", width=style.CONSTR)
    ph.dimension(a, (5.75, 4.0), (5.75, 5.0), "1'", offset=-1e-9, ext=False)
    a.caption = "the letter E"

    # (b) the eye at 6 m, not to scale
    letter_e(b, -H, -H / 2, H / 5)
    P = eye(b, XE, 0.0, S_EYE)
    n = P(EYE_L - RE_NR, 0.0)
    xr = XE + S_EYE * EYE_L
    for y in (H / 2, -H / 2):
        ray(b, (0.0, y), n, at=0.45)
        b.segment(n, (xr - 0.03, -y * (xr - n[0]) / n[0]), color="accent", width=style.CURVE)
    mark(b, n, (0.0, H / 2), (0.0, -H / 2), "5'", r=46.0)
    ph.dimension(b, (-H - 0.35, -H / 2), (-H - 0.35, H / 2), r"8.7\ \mathrm{mm}", offset=1e-9, ext=False)
    yd = -S_EYE * 11.5 - 0.35
    for x in (0.0, XE):
        b.segment((x, -H / 2 - 0.1 if x == 0 else -0.15), (x, yd - 0.15), color="muted", width=style.CONSTR,
                  dash="dotted")
    ph.dimension(b, (0.0, yd), (XE, yd), r"6\ \mathrm{m}", offset=-1e-9, ext=False)
    b.caption = "the eye at 6 m"

    # (c) one stroke of 1' on the cones, to scale
    assert round(STROKE, 1) == 4.9 and 1.9 < STROKE / CONE < 2.1
    pts = hex_centres(X0 + R_CONE, X1 - R_CONE, Y0 + R_CONE, Y1 - R_CONE, CONE)
    xa, xb = min(p[0] for p in pts) - R_CONE, max(p[0] for p in pts) + R_CONE
    c.region([(xa, -STROKE / 2), (xb, -STROKE / 2), (xb, STROKE / 2), (xa, STROKE / 2)], color="accent", k=0.55)
    cones(c, pts, R_CONE)
    for y in (STROKE / 2, -STROKE / 2):
        c.segment((xb, y), (xb + 1.2, y), color="muted", width=style.CONSTR)
    ph.dimension(c, (xb + 0.9, -STROKE / 2), (xb + 0.9, STROKE / 2), r"4.9\ \text{µm}", offset=-1e-9, ext=False)
    c.caption = "one stroke on the retina"

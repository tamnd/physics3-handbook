"""M2, Chapter 5, fig:chn-lab-sag (sec:chn-beaded-string). The cord of the lab at rest, with the vertical scale three
times the horizontal scale. The beads sit a = 0.20 m apart between clamps D = 1.20 m apart; with
theta = s/(4.5 a) = 0.081 from the simulated sag s = 7.3 cm (_m2_05_lab) the beads hang 2.5 a theta, 4 a theta and
4.5 a theta below the line of the clamps, and the six pieces have the slopes 2.5 theta, 1.5 theta, 0.5 theta and their
mirror images. The inset shows bead 1 with its weight mg and the pulls of its two pieces of cord, drawn with the same
stretched vertical scale: the vertical parts of the pulls are 2.5 mg up and 1.5 mg down."""

import math

from _m2_05_lab import A, SAG, THETA
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A cord between two clamps, with five beads on it, drawn with the vertical scale three times the horizontal "
       "scale. The cord sags in a polygon, lowest at the middle bead, which hangs a distance s below the dotted line "
       "between the clamps. The gap between beads 1 and 2 is marked a. The six straight pieces of cord are marked, "
       "from the left, 2.5 theta, 1.5 theta and 0.5 theta, and then 0.5 theta, 1.5 theta and 2.5 theta. An inset on "
       "the right shows bead 1 with three arrows: its weight m g down, a pull up and to the left along the first "
       "piece, with a vertical part of 2.5 m g, and a pull down and to the right along the second piece, with a "
       "vertical part of 1.5 m g.")

SX, SY = 5.0, 15.0                         # units of the drawing per metre, across and down
DEPTH = [0, 2.5, 4.0, 4.5, 4.0, 2.5, 0]   # in units of a theta
SLOPE = [2.5, 1.5, 0.5, 0.5, 1.5, 2.5]


@figure("m2-05-lab-sag", size=(FULL, 1.9), alt=ALT)
def lab_sag(c):
    c.view(-0.4, 11.0, -2.4, 1.6)
    pts = [(SX * j * A, -SY * d * A * THETA) for j, d in enumerate(DEPTH)]
    c.path([pts[0], pts[-1]], color="muted", width=style.CONSTR, dash="dotted")
    c.path(pts, color="ink", width=0.7)
    for x, y in (pts[0], pts[-1]):
        c.polygon([(x - 0.1, y - 0.15), (x + 0.1, y - 0.15), (x + 0.1, y + 0.6), (x - 0.1, y + 0.6)],
                  fill="muted", color="ink", width=0.4)
    for j in range(1, 6):
        ph.ball(c, pts[j], 0.09)
        c.label((pts[j][0], pts[j][1] - 0.09), str(j), pos="below", math=False)
    for i, k in enumerate(SLOPE):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        w = 0.5 if 0 < i < 5 else (0.62 if i == 0 else 0.38)
        c.label((x0 + w * (x1 - x0), y0 + w * (y1 - y0) + 0.06), f"{k}\\theta", pos="above", size="footnotesize")
    xm = pts[3][0]
    ph.dimension(c, (xm, 0), (xm, pts[3][1] + 0.1), "s")
    ph.dimension(c, (pts[1][0], -1.95), (pts[2][0], -1.95), "a")
    for p in (pts[1], pts[2]):
        c.path([(p[0], p[1] - 0.45), (p[0], -2.05)], color="muted", width=style.CONSTR)
    # the inset: bead 1 and its three forces, with the same stretched vertical scale
    b = (9.0, -0.75)
    c.rounded_rect(6.9, -2.3, 10.95, 1.5, 0.12, color="muted", width=style.CONSTR)
    H = 1.15
    left = (b[0] - H, b[1] + 3 * 2.5 * THETA * H)
    right = (b[0] + H, b[1] - 3 * 1.5 * THETA * H)
    c.path([(b[0] - 1.15, b[1] + 3 * 2.5 * THETA * 1.15), b, (b[0] + 1.15, b[1] - 3 * 1.5 * THETA * 1.15)],
           color="muted", width=0.5)
    ph.ball(c, b, 0.09)
    ph.force(c, b, (left[0] - b[0], left[1] - b[1]))
    ph.force(c, b, (right[0] - b[0], right[1] - b[1]))
    ph.force(c, b, (0, -3 * THETA * H))
    c.arrow((left[0], b[1]), left, color="accent", width=style.CTRL, dash="dashed")
    c.arrow((right[0], b[1]), right, color="accent", width=style.CTRL, dash="dashed")
    c.path([(left[0], b[1]), (right[0], b[1])], color="muted", width=style.CONSTR, dash="dotted")
    c.label((left[0], (left[1] + b[1]) / 2), "2.5\\,mg", pos="left", color="accent", size="footnotesize")
    c.label((right[0], (right[1] + b[1]) / 2 - 0.05), "1.5\\,mg", pos="right", color="accent", size="footnotesize")
    c.label((b[0], b[1] - 3 * THETA * H), "mg", pos="below", color="accent")
    c.text((b[0], 1.2), "bead 1", pos="center")

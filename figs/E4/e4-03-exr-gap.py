"""E4, Chapter 3, fig:fim-exr-gap. A magnet in a C-shaped yoke of soft iron with an air gap: the gap with the area of
the magnet, and the gap with half its area between tapered pole pieces.

The drawing is a section, to scale in millimetres, with the depth the same everywhere, so that an area is a width.
The magnet is L_m = 5.0 mm thick and W = 6 mm wide (accent, M upward); it sits in the left limb of the yoke, whose
iron is also 6 mm wide. The gap g = 2.0 mm is cut across the right limb, 18 mm to the right. The dashed line runs
round the middle of the circuit: up through the magnet, along the top of the yoke, down the right limb across the
gap, and back along the bottom.
(a) The right limb keeps the width W at the gap: the gap has the area of the magnet.
(b) Pole pieces taper the right limb over 4 mm on each side of the gap, so that its faces are W/2 = 3 mm wide: the
gap has half the area of the magnet (asserted).
The numbers of the solution, from the loop H_m L_m + H_g g = 0 and the line of the material B = B_r + mu0 mu_rec H
with B_r = 1.3 T and mu_rec = 1.05, are asserted: 0.915 T and 0.634 T in an equal gap of 2.0 and 5.0 mm, and 0.707 T
in the magnet and 1.41 T in the gap of half the area.
"""

import math

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

BR, MREC = 1.3, 1.05
LM, G, W = 5.0, 2.0, 6.0


def b_gap(g, ratio):
    """B in the magnet for a gap of width g and area ratio times that of the magnet."""
    return BR / (1 + MREC * g / (ratio * LM))


assert f"{b_gap(2.0, 1.0):.3f}" == "0.915" and f"{b_gap(5.0, 1.0):.3f}" == "0.634"
assert f"{b_gap(2.0, 0.5):.3f}" == "0.707" and f"{2 * b_gap(2.0, 0.5):.2f}" == "1.41"

XR = 18.0                                         # the middle of the right limb
YT = 8.0                                          # the middle of the top and bottom bars
TAPER = 4.0
FACE = W / 2
assert abs(FACE / W - 0.5) < 1e-12
MAGNET = tint("accent", 0.75)
IRONC = tint("muted", 0.72)

ALT = ("Two sections of a magnetic circuit, side by side. In each, a grey C-shaped yoke of soft iron is a "
       "rectangular frame with a narrow cut, the air gap of width g, across its right limb. The left limb holds "
       "the magnet, an accent block of thickness L m with an accent arrow M pointing up. A dashed line runs round "
       "the middle of the frame, up through the magnet, along the top, down the right limb across the gap, and back "
       "along the bottom. (a) The right limb has the full width of the magnet at the gap. (b) The right limb "
       "narrows in two tapered pole pieces toward the gap, so that the faces across the gap are half as wide as "
       "the magnet.")


def yoke(c, tapered):
    h = W / 2
    xl, xr = -h, XR + h
    yb, yt = -YT - h, YT + h
    # the iron: the left limb and the two bars in one piece, the right limb in two pieces round the gap
    c.polygon([(xl, yb), (XR + h, yb), (XR + h, -YT + h), (xl + W, -YT + h), (xl + W, YT - h),
               (XR + h, YT - h), (XR + h, yt), (xl, yt)], fill=IRONC, color=None, layer=0)
    for s in (1, -1):
        y_face, y_start = s * G / 2, s * (G / 2 + TAPER)
        if tapered:
            pts = [(XR - h, s * (YT + h)), (XR - h, y_start), (XR - FACE / 2, y_face), (XR + FACE / 2, y_face),
                   (XR + h, y_start), (XR + h, s * (YT + h))]
        else:
            pts = [(XR - h, s * (YT + h)), (XR - h, y_face), (XR + h, y_face), (XR + h, s * (YT + h))]
        c.polygon(pts, fill=IRONC, color=None, layer=0)
    # outlines
    c.path([(XR - h, YT - h), (xl + W, YT - h), (xl + W, -YT + h), (XR - h, -YT + h)], color="ink",
           width=style.VECTOR)
    for s in (1, -1):
        if tapered:
            side = [(XR - h, s * (YT - h)), (XR - h, s * (G / 2 + TAPER)), (XR - FACE / 2, s * G / 2),
                    (XR + FACE / 2, s * G / 2), (XR + h, s * (G / 2 + TAPER)), (XR + h, s * (YT + h))]
        else:
            side = [(XR - h, s * (YT - h)), (XR - h, s * G / 2), (XR + h, s * G / 2), (XR + h, s * (YT + h))]
        c.path(side, color="ink", width=style.VECTOR)
        c.segment((XR + h, s * (YT + h)), (xl, s * (YT + h)), color="ink", width=style.VECTOR)
    c.segment((xl, yb), (xl, yt), color="ink", width=style.VECTOR)
    # the magnet in the left limb
    c.polygon([(-h, -LM / 2), (h, -LM / 2), (h, LM / 2), (-h, LM / 2)], fill=MAGNET, color="accent",
              width=style.VECTOR)
    c.arrow((0, -LM / 2 + 0.6), (0, LM / 2 - 0.6), color="accent", width=style.CURVE)
    c.label((0.3, 0.0), "\\mathbf{M}", pos="right", color="accent", size="footnotesize")
    # the circuit
    r = 1.5
    pts = []
    for cx, cy, a0 in ((XR - r, -YT + r, -90), (XR - r, YT - r, 0), (r, YT - r, 90), (r, -YT + r, 180)):
        for k in range(9):
            t = math.radians(a0 + 90 * k / 8)
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    c.path(pts, color="ink", width=style.CTRL, dash="dashed", closed=True)
    # the marks
    ph.dimension(c, (xl, -LM / 2), (xl, LM / 2), "L_\\mathrm{m}", offset=1.6)
    xf = XR + (FACE / 2 if tapered else h)
    ph.dimension(c, (xf, G / 2), (xf, -G / 2), "g", offset=XR + h + 1.6 - xf)


@figure("e4-03-exr-gap", size=(4.75, 2.0), panels=2, alt=ALT)
def gap(a, b):
    for c, tapered in ((a, False), (b, True)):
        c.view(-6.8, 25.0, -12.0, 12.0)
        yoke(c, tapered)
        c.text((XR / 2, 1.2), "soft iron", size="footnotesize")
        c.segment((XR / 2, 2.4), (XR / 2, YT - W / 2 + 0.6), color="ink", width=style.CONSTR)
    a.caption = "equal areas"
    b.caption = "half the area at the gap"

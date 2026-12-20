"""E1, Chapter 9, fig:mmt-disc-magnet. (a) A disc magnet of diameter 10 mm and thickness 5 mm, magnetized along its
axis, with M = 1.02e6 A/m (the moment 0.40 A m^2 divided by the volume 3.93e-7 m^3). The bound current flows round its
side with the current per length K_b = M. (b) The same current in one turn of wire of the same diameter: the total
current is I = K_b h = 1.02e6 A/m x 0.005 m = 5.1e3 A. Both drawings are to the same scale (assert on the numbers)."""

import math

from _e1_09 import ellipse_pts

from phb.figlib import FULL, figure, style, tint

D, T = 10.0, 5.0      # mm
M = 0.40 / (math.pi * (D / 2000) ** 2 * (T / 1000))
assert abs(M - 1.02e6) < 0.01e6 and abs(M * T / 1000 - 5.1e3) < 0.05e3
R, RY = D / 2, 1.3

ALT = ("(a) A flat disc magnet, 10 millimetres across and 5 millimetres thick, with an arrow M up inside it and "
       "rings of current round its side in the accent colour, labelled K b equals M. (b) A single ring of wire of "
       "the same size, carrying a current I of 5.1 kiloamperes in the same sense.")


@figure("e1-09-disc-magnet", size=(FULL, 1.9), panels=2, alt=ALT)
def disc(a, b):
    for c in (a, b):
        c.view(-8.5, 8.5, -3.2, 7.6)
    a.path(list(ellipse_pts(0, 0, R, RY, math.pi, 2 * math.pi)) + list(ellipse_pts(0, T, R, RY, 0, math.pi)),
           color=None, closed=True, fill=tint("accent", 0.8), layer=0)
    a.path(ellipse_pts(0, T, R, RY), color="ink", width=style.CTRL, closed=True, fill=tint("accent", 0.65))
    a.path(ellipse_pts(0, 0, R, RY, math.pi, 2 * math.pi), color="ink", width=style.CTRL)
    a.segment((-R, 0), (-R, T), color="ink", width=style.CTRL)
    a.segment((R, 0), (R, T), color="ink", width=style.CTRL)
    for y in (1.2, 2.5, 3.8):
        pts = ellipse_pts(0, y, R + 0.05, RY, math.pi, 2 * math.pi, n=60)
        a.path(pts, color="accent", width=style.VECTOR)
        a.arrow(pts[27], pts[33], color="accent", width=style.VECTOR)
    a.arrow((0, T + 0.6), (0, T + 2.4), color="ink", width=style.CURVE)
    a.label((0, T + 2.4), r"\mathbf{M}", pos="above")
    a.label((R + 0.2, 2.5), r"K_\mathrm{b} = M", pos="right", color="accent")
    a.segment((-R, -RY - 0.9), (R, -RY - 0.9), color="muted", width=style.CTRL)
    a.label((0, -RY - 0.9), r"10\,\mathrm{mm}", pos="below")
    a.label((-R - 0.2, 2.5), r"5\,\mathrm{mm}", pos="left")
    a.caption = "a disc magnet"

    pts = ellipse_pts(0, T / 2, R, RY, 0, 2 * math.pi, n=120)
    b.path(pts, color="accent", width=style.CURVE + 0.6, closed=True)
    b.arrow(pts[87], pts[93], color="accent", width=style.CURVE)
    b.label((0, T / 2 - RY), r"I = K_\mathrm{b} h = 5.1\,\mathrm{kA}", pos="below", color="accent")
    b.caption = "one turn with the same current"

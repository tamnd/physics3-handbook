"""M2, Chapter 10, fig:dsp-stiff-bending. (a) A bent piece of wire: the outer side is stretched and the inner side is
squeezed, and the two together turn the ends back toward straight. (b) Two waves of the same amplitude: the wave of
half the wavelength bends the wire four times as sharply (the curvature of A sin(k x) is A k^2 sin(k x))."""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("Left: a short piece of wire bent into an arc. Its outer edge is stretched and its inner edge is squeezed. "
       "Curved arrows at the two ends show that the wire turns its ends back to make itself straight. Right: two "
       "waves on a wire with the same height. The upper one is long and gently curved. The lower one has half the "
       "wavelength, and at its crests it bends four times as sharply.")

R0, W, A0 = 2.0, 0.32, 0.55        # the radius of the middle line, the thickness, the half-angle (rad) of the arc


def arc_pts(r, a0, a1, n=60):
    return [(r * math.sin(a0 + (a1 - a0) * i / n), r * math.cos(a0 + (a1 - a0) * i / n) - R0) for i in range(n + 1)]


@figure("m2-10-stiff-bending", size=(FULL, 2.0), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def bending(a, b):
    ro, ri = R0 + W / 2, R0 - W / 2
    band = arc_pts(ro, -A0, A0) + arc_pts(ri, A0, -A0)
    a.path(band, closed=True, color="ink", width=style.VECTOR, fill=tint("accent", 0.8))
    a.path(arc_pts(R0, -A0, A0), color="mutedtext", width=style.CONSTR, dash="dashed")
    # stretched outer side: arrows pointing away along the outer edge; squeezed inner side: arrows toward the middle
    for s in (1, -1):
        p = arc_pts(ro + 0.12, 0.0, s * 0.32, 8)
        a.path(p, color="accent", width=style.VECTOR, arrow="->")
        q = arc_pts(ri - 0.12, s * 0.34, s * 0.08, 8)
        a.path(q, color="ink", width=style.VECTOR, arrow="->")
    a.label((0.0, ro - R0 + 0.12), "stretched", pos="above", math=False, color="accent", gap=4)
    a.label((0.0, ri - R0 - 0.12), "squeezed", pos="below", math=False, gap=4)
    # the ends turn back toward straight: the right end counterclockwise, the left end clockwise
    er = (R0 * math.sin(A0), R0 * math.cos(A0) - R0)
    a.arc(er, 0.34, -80, 10, color="ink", width=style.CTRL, arrow="->")
    a.arc((-er[0], er[1]), 0.34, 170, 260, color="ink", width=style.CTRL, arrow="<-")
    a.caption = "a bent piece of wire"
    # (b) the same amplitude, two wavelengths
    L, A = 4.0, 0.32
    for y0, m, lab in ((0.9, 1, "\\lambda"), (-0.4, 2, "\\lambda/2")):
        k = 2 * math.pi * m / L
        pts = [(L * i / 200, y0 + A * math.sin(k * L * i / 200)) for i in range(201)]
        b.path([(0, y0), (L, y0)], color="mutedtext", width=style.CONSTR, dash="dotted")
        b.curve(pts, color="accent")
        xc = L / (4 * m)
        b.point((xc, y0 + A), color="ink")
        b.label((L + 0.05, y0), lab, pos="right", gap=4)
    b.label((L / 4, 0.9 + 0.32), "\\text{curvature } A k^2", pos="above", gap=4)
    b.label((L / 8, -0.4 + 0.32), "4 A k^2", pos="above right", gap=3)
    b.caption = "the same height, half the wavelength"

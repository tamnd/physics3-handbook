"""E1, Chapter 6, fig:cur-continuity. Charge conservation for a closed surface.

(a) A closed surface S round a volume with the charge Q inside. Current density arrows cross S; the net outward
current is the flux of J through S, and it equals -dQ/dt. (b) A small box dx dy dz: the current in through the left
face, J_x(x) dy dz, minus the current out through the right face, J_x(x + dx) dy dz, changes the charge in the box.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

ALT = ("Two panels. The first shows a closed blob-shaped surface S with the charge Q inside. Arrows of the current "
       "density J cross the surface: some point in and more point out. A note says that the current out of S "
       "equals minus dQ by dt. The second panel shows a small box with sides dx, dy and dz. An arrow J_x at x enters "
       "through the left face, and an arrow J_x at x plus dx leaves through the right face.")


@figure("e1-06-continuity", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def cont(a, b):
    t = np.linspace(0, 2 * np.pi, 160)
    r = 0.9 + 0.12 * np.cos(3 * t) + 0.05 * np.sin(2 * t)
    pts = np.stack([1.2 * r * np.cos(t), r * np.sin(t)], axis=1)
    a.region(pts, color="muted", k=0.92)
    a.path(pts, color="ink", width=style.VECTOR, closed=True)
    a.label((0, 0), "Q", pos="center")
    a.label(pts[44], "S", pos="above right")
    for ang, out in ((0.3, True), (1.1, True), (2.2, False), (3.4, True), (4.4, True), (5.4, False)):
        k = int(ang / (2 * np.pi) * 160)
        p = pts[k]
        n = p / np.linalg.norm(p)
        if out:
            a.arrow(p - 0.2 * n, p + 0.35 * n, color="accent", width=style.VECTOR)
            if ang == 0.3:
                tip = p + 0.35 * n
        else:
            a.arrow(p + 0.45 * n, p - 0.1 * n, color="accent", width=style.VECTOR)
    a.label(tip, r"\mathbf{J}", pos="right", color="accent")
    a.label((0, -1.25), r"I_\text{out} = -\mathrm{d}Q/\mathrm{d}t", pos="below")
    a.caption = "a closed surface"

    # an oblique box
    w, h, d = 1.6, 1.0, (0.5, 0.35)
    f = [(0, 0), (w, 0), (w, h), (0, h)]
    bk = [(x + d[0], y + d[1]) for x, y in f]
    b.polygon(f, color="ink", width=style.VECTOR, fill=tint("muted", 0.92))
    b.path([f[1], bk[1], bk[2], bk[3], f[3]], color="ink", width=style.VECTOR)
    b.path([f[2], bk[2]], color="ink", width=style.VECTOR)
    b.path([f[0], bk[0], bk[1]], color="muted", width=style.CTRL, dash="dashed")
    b.path([bk[0], bk[3]], color="muted", width=style.CTRL, dash="dashed")
    b.label((w / 2, 0), r"\mathrm{d}x", pos="below")
    b.label((0, h / 4), r"\mathrm{d}y", pos="left")
    b.label(((w + bk[1][0]) / 2, bk[1][1] / 2), r"\mathrm{d}z", pos="right")
    ym = (h + d[1]) / 2
    b.arrow((-1.05, ym), (d[0] / 2, ym), color="accent", width=style.VECTOR)
    b.label((-1.05, ym), r"J_x(x)", pos="above right", color="accent")
    b.arrow((w + d[0] / 2, ym), (w + 1.6, ym), color="accent", width=style.VECTOR)
    b.label((w + d[0] + 0.05, ym - 0.05), r"J_x(x + \mathrm{d}x)", pos="below right", color="accent")
    b.caption = "a small box"

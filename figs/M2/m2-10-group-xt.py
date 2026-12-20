"""M2, Chapter 10, fig:dsp-group-xt. The sum of two waves of close wave numbers drawn in the plane of x and t. The
crests follow the lines x - v_p t = const (thin, accent) and the nodes of the envelope follow x - v_g t = const
(dashed). Example values: v_p = 2 and v_g = 1 (one mean wavelength per unit of time), Dk = 0.2 k, so the nodes are
5 wavelengths apart. The grey shading is the size of the envelope, |cos(Dk (x - v_g t)/2)|."""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

VP, VG, X1, T1 = 2.0, 1.0, 10.0, 4.0
NODE = 5.0

ALT = ("A diagram with the position x across and the time t up. Many thin parallel lines rise steeply to the right: "
       "they are the paths of the crests, which move at the phase velocity. A few dashed lines rise more steeply: "
       "they are the paths of the nodes of the envelope, which move at the group velocity. Each crest line crosses "
       "the dashed lines, so crests pass through the groups.")


def clip_line(x0, v):
    """The part of the line x = x0 + v t inside the box 0 <= x <= X1, 0 <= t <= T1."""
    ta, tb = max(0.0, -x0 / v), min(T1, (X1 - x0) / v)
    return None if ta >= tb else ((x0 + v * ta, ta), (x0 + v * tb, tb))


@figure("m2-10-group-xt", size=(FULL, 2.6), alt=ALT)
def group_xt(c):
    f = ph.Frame(c, (0, X1), (0, T1), box=(0, 0, 10.0, 4.2))
    f.axes("x", "t", xticks=[], yticks=[], grid=False, over=0.3)
    # shading: the envelope size on a grid of cells
    nx, nt = 80, 32
    for i in range(nx):
        for j in range(nt):
            x, t = (i + 0.5) * X1 / nx, (j + 0.5) * T1 / nt
            e = abs(np.cos(np.pi * (x - VG * t - 2.5) / NODE + np.pi / 2))
            if e > 0.05:
                xa, xb = i * X1 / nx, min(X1, (i + 1.7) * X1 / nx)        # the cells overlap: no seams
                ta, tb = j * T1 / nt, min(T1, (j + 1.7) * T1 / nt)
                c.path([f(xa, ta), f(xb, ta), f(xb, tb), f(xa, tb)],
                       closed=True, color=None, fill=tint("muted", 1 - 0.22 * e), layer=0)
    for n in range(-8, 11):
        seg = clip_line(float(n), VP)
        if seg:
            c.path([f(*seg[0]), f(*seg[1])], color="accent", width=style.CTRL)
    for m in range(-1, 3):
        seg = clip_line(2.5 + NODE * m - VG * 0.0, VG)
        if seg:
            c.path([f(*seg[0]), f(*seg[1])], color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(X1, 3.55), "\\text{crest: } x - v_\\mathrm{p} t = \\text{const}", pos="right", color="accent", gap=4)
    c.label(f(X1, 2.2), "\\text{node: } x - v_\\mathrm{g} t = \\text{const}", pos="right", color="ink", gap=4)

"""S15, Chapter 8, fig:cmo-plumb-lines (sec:cmo-plumb-lab, tbl:cmo-plumb-readings). The card L laid flat after the
lab, with the three plumb lines of the simulated readings (_s15_08c.LINES, seed 19). (a) The whole card on x and y
axes from its outer corner O: the three holes, the paper square on the back across the gap (dashed), the three lines
drawn where they lie over paper, and a small square around the crossings that (b) enlarges. (b) The region from 6.0
to 7.0 cm in x and y on a millimetre grid: each line as a band 0.7 mm wide (the width of a pencil line) with its
middle line, the three crossing points (_s15_08c.CROSS) as dots, and the sign of the computed centre of mass
(6.44, 6.44) cm among them.
"""

from _s15_08c import CROSS, G0, HOLES, L_L, LINES, OUTLINE, PATCH_POLY, paper_segments

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) An L shape of card lies flat on x and y axes from O, its outer corner. Three small holes "
       "are marked 1 at the top of the upright, 2 at the end of the foot and 3 near the outer corner. A dashed "
       "square marks paper across the gap between the arms. Three straight lines run from the holes across the "
       "card and the paper, and they meet in the gap. A small square marks where they meet. (b) That small region, "
       "enlarged, on a grid of millimetres, with x and y marked from 6.0 to 7.0 cm. The three lines, marked 1, 2 "
       "and 3, are drawn as narrow bands. They cross at three dots close together, and the sign of the centre of "
       "mass, a circle in four quarters, sits among the dots.")

Z0, Z1 = 6.0, 7.0                                # the window of (b), cm
BAND = 0.07                                      # cm, the width of a pencil line


def clip(poly, x0, x1, y0, y1):
    """The polygon poly clipped to the rectangle [x0, x1] x [y0, y1] (Sutherland and Hodgman)."""
    def cut(pts, inside, meet):
        out = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if inside(p):
                if not inside(q):
                    out.append(meet(q, p))
                out.append(p)
            elif inside(q):
                out.append(meet(q, p))
        return out

    def mx(x):
        return lambda q, p: (x, q[1] + (p[1] - q[1]) * (x - q[0]) / (p[0] - q[0]))

    def my(y):
        return lambda q, p: (q[0] + (p[0] - q[0]) * (y - q[1]) / (p[1] - q[1]), y)

    pts = list(poly)
    pts = cut(pts, lambda p: p[0] >= x0, mx(x0))
    pts = cut(pts, lambda p: p[0] <= x1, mx(x1))
    pts = cut(pts, lambda p: p[1] >= y0, my(y0))
    pts = cut(pts, lambda p: p[1] <= y1, my(y1))
    return pts


def band(p, u, w, t=2.0):
    n = (-u[1] * w / 2, u[0] * w / 2)
    a = (p[0] - t * u[0], p[1] - t * u[1])
    b = (p[0] + t * u[0], p[1] + t * u[1])
    return [(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]),
            (a[0] - n[0], a[1] - n[1])]


def edge_point(p, u, side):
    """Where the line through p with direction u leaves the window of (b): side is top or right."""
    if side == "top":
        t = (Z1 - p[1]) / u[1]
    else:
        t = (Z1 - p[0]) / u[0]
    return p[0] + t * u[0], p[1] + t * u[1]


@figure("s15-08-plumb-lines", size=(5.0, 2.7), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def plumb_lines(a, b):
    a.caption = "the whole card"
    b.caption = "the crossings, enlarged"
    # (a)
    a.polygon(OUTLINE, fill="light", color="ink", width=style.VECTOR)
    a.polygon(PATCH_POLY, color="muted", width=style.CTRL, dash="dashed")
    a.path([(0, 0), (24.0, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, 0), (0, 24.0)], color="ink", width=style.AXIS, arrow="->")
    a.label((24.0, 0), "x", pos="right")
    a.label((0, 24.0), "y", pos="above")
    a.label((0, 0), "O", pos="below left", math=False, gap=3)
    for k, (p, u) in LINES.items():
        for s, e in paper_segments(p, u, [OUTLINE, PATCH_POLY], back=30.0, ahead=30.0):
            a.segment(s, e, color="accent", width=style.CTRL)
    for k, pos in ((1, "right"), (2, "above"), (3, "above left")):
        a.point(HOLES[k], hollow=True, r=1.6)
        a.text(HOLES[k], str(k), pos=pos, gap=3)
    a.polygon([(Z0, Z0), (Z1, Z0), (Z1, Z1), (Z0, Z1)], color="ink", width=style.CONSTR)
    # (b)
    b.grid(Z0, Z1, Z0, Z1, step=0.1)
    b.polygon([(Z0, Z0), (Z1, Z0), (Z1, Z1), (Z0, Z1)], color="ink", width=style.AXIS)
    for v in (6.0, 6.5, 7.0):
        b.tick((v, Z0), (0, 1))
        b.tick((Z0, v), (1, 0))
        b.label((v, Z0), f"{v:.1f}", pos="below", tick=True)
        b.label((Z0, v), f"{v:.1f}", pos="left", tick=True)
    b.text((Z1, Z0 - 0.09), "x (cm)", pos="below left")
    b.text((Z0 - 0.02, Z1 + 0.02), "y (cm)", pos="above")
    for k, (p, u) in LINES.items():
        b.region(clip(band(p, u, BAND), Z0, Z1, Z0, Z1), color="accent")
        s = clip(band(p, u, 1e-4), Z0, Z1, Z0, Z1)
        b.segment(s[0], s[1] if len(s) == 2 else s[len(s) // 2], color="accent", width=style.CTRL)
    for k, side, pos in ((1, "top", "above"), (2, "right", "right"), (3, "top", "above")):
        p, u = LINES[k]
        q = edge_point(p, u, side)
        b.text(q, str(k), pos=pos, gap=2)
    for c in CROSS.values():
        b.point(c, r=1.6)
    ph.cm_mark(b, G0, r=0.03)

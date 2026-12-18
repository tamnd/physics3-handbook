"""M1, Chapter 10, fig:exr-stool and exr:stool. A stool with three legs, seen from above: the feet at (0, 0), (0.60, 0)
and (0.30, 0.52) m, and the point P = (0.30, 0.20) m under the centre of gravity of a person of 70 kg. The program checks
the forces of the solution (211.3 N, 211.3 N, 264.1 N), which the figure does not draw."""

from _m1_10 import G, cg_mark

from phb.figlib import HALF, figure, style, tint

FEET = [(0.0, 0.0), (0.60, 0.0), (0.30, 0.52)]
P = (0.30, 0.20)
W = 70.0 * G
F3 = W * P[1] / FEET[2][1]               # the torques about the x axis
F1 = F2 = (W - F3) / 2                   # the torques about the line x = 0.30
assert abs(F3 - 264.1) < 0.05 and abs(F1 - 211.3) < 0.05
assert abs(sum(f * p[0] for f, p in zip((F1, F2, F3), FEET)) - W * P[0]) < 1e-9
S = 3.5       # units of the drawing for each metre

ALT = ("The seat of a stool seen from above, with three feet at the corners of a triangle: (0, 0), (0.60, 0) and "
       "(0.30, 0.52) metres. A mark at (0.30, 0.20) metres, inside the triangle and nearer its base, shows the point "
       "below the centre of gravity of the person.")


@figure("m1-10-exr-stool", size=(HALF, 2.4), alt=ALT)
def stool(c):
    pts = [(x * S, y * S) for x, y in FEET]
    c.circle((0.30 * S, 0.173 * S), 0.38 * S, color="muted", width=style.CONSTR, dash="dashed")
    c.polygon(pts, fill=tint("ink", 0.93), color="ink", width=style.CTRL)
    labels = ("(0, 0)", "(0.60, 0)", "(0.30, 0.52)")
    for p, lab, pos in zip(pts, labels, ("below left", "below right", "above right")):
        c.circle(p, 0.07, color="ink", width=style.VECTOR, fill=tint("ink", 0.6))
        c.label(p, lab, pos=pos, gap=7)
    cg_mark(c, (P[0] * S, P[1] * S), r=0.06)
    c.label((P[0] * S, P[1] * S), "P", pos="right", gap=6)
    c.arrow((-0.85, -0.45), (-0.25, -0.45), color="ink", width=style.CTRL, label="x", pos="right")
    c.arrow((-0.85, -0.45), (-0.85, 0.15), color="ink", width=style.CTRL, label="y", pos="above")

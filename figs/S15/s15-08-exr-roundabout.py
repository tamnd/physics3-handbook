"""S15, Chapter 8, fig:cmo-exr-roundabout (exr:cmo-roundabout). A uniform round platform of 80 kg and radius 1.5 m,
seen from above, with the origin O at its middle, the x axis toward child A and the y axis toward child B. Children
of 30 kg (A), 40 kg (B) and 50 kg (C) sit on the rim at (1.5, 0), (0, 1.5) and (-1.5, 0) m (RB_* of _s15_08d.py).
The centre of mass is left for the reader, so it is not drawn.
"""

from _s15_08d import RB_KIDS, RB_M0, RB_R

from phb.figlib import figure, style

assert RB_M0 == 80.0 and RB_R == 1.5 and [k[0] for k in RB_KIDS] == [30.0, 40.0, 50.0]

ALT = ("A view from above of a round platform, marked 80 kg. Its middle is O, with an x axis to the right and a "
       "y axis up. Three children, drawn as dots on the rim, are marked A, 30 kg on the x axis to the right, B, "
       "40 kg on the y axis at the top, and C, 50 kg on the x axis to the left. A line from O to the rim, down "
       "and to the right, is marked 1.5 m.")

RK = 0.16                      # the radius of a child's dot, m


@figure("s15-08-exr-roundabout", size=(2.9, 2.6), alt=ALT)
def roundabout(c):
    c.circle((0.0, 0.0), RB_R, color="ink", width=style.VECTOR, fill="light")
    c.path([(-2.05, 0.0), (2.25, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0.0, -1.75), (0.0, 2.05)], color="ink", width=style.AXIS, arrow="->")
    c.label((2.25, 0.0), "x", pos="right")
    c.label((0.0, 2.05), "y", pos="above")
    c.label((0.0, 0.0), "O", pos="below left", math=False, gap=3)
    pos = {"A": ("below right", 0.0), "B": ("above right", 0.0), "C": ("below left", 0.0)}
    for (m, (x, y)), name in zip(RB_KIDS, "ABC"):
        c.circle((x, y), RK, color="ink", width=style.VECTOR, fill="ink")
        where = pos[name][0]
        c.label((x, y), rf"\text{{{name}}},\ {m:.0f}\,\mathrm{{kg}}", pos=where, gap=9)
    k = 0.7071
    c.path([(0.0, 0.0), (RB_R * k, -RB_R * k)], color="ink", width=style.CTRL)
    c.label((0.62 * RB_R * k, -0.62 * RB_R * k), r"1.5\,\mathrm{m}", pos="below left", gap=3)
    c.label((-0.62, 0.62), r"80\,\mathrm{kg}", pos="center")
    c.view(-2.5, 2.6, -1.95, 2.35)

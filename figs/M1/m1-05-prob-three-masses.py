"""M1, Chapter 5, fig:prob-three-masses. Three point masses at the corners of a right triangle."""

from phb.figlib import HALF, figure

from _m1_05 import Frame, ball

ALT = ("Axes x and y in metres. A 1 kg mass sits at the origin, a 2 kg mass at x = 4 m on the x axis, and a 3 kg "
       "mass at y = 3 m on the y axis.")


@figure("m1-05-prob-three-masses", size=(HALF, 2.0), alt=ALT)
def three(c):
    f = Frame(c, (0, 5), (0, 4), (0, 0, 5.0, 4.0))
    f.axes(xlabel="x\\,(\\mathrm{m})", ylabel="y\\,(\\mathrm{m})", xticks=(0, 1, 2, 3, 4, 5), yticks=(1, 2, 3, 4), yticklabels=("1", "2", "", "4"))
    c.path([f(0, 0), f(4, 0), f(0, 3)], color="muted", dash="dashed", closed=True, width=0.5)
    for (x, y, m, r, d) in ((0, 0, 1, 0.13, (0.25, 0.25)), (4, 0, 2, 0.16, (0.0, 0.3)), (0, 3, 3, 0.19, (0.3, 0.0))):
        p = f(x, y)
        ball(c, p, r, color="accent")
        c.label((p[0] + d[0], p[1] + d[1]), f"{m}\\,\\mathrm{{kg}}", pos="above right" if d[0] and d[1] else
                ("above" if d[1] else "right"))

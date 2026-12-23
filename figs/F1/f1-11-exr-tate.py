"""F1, Chapter 11, fig:phe-exr-tate. The made-up masses of 20 drops of water from tips of five outer radii
(_f1_11.EXR_TATE_R, EXR_TATE_M20: 0.62 of the drop of Tate's law with a small scatter written by hand), with bars of
0.01 g, the reading of the balance, for exr:phe-tate-fit. The dashed line is Tate's law, 20 times eq:phe-tate.
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame
from _f1_11 import EXR_TATE_M20, EXR_TATE_R, tate_mass

ERR = 0.01                                         # g

ALT = ("A graph of the mass of 20 drops, in grams, from 0 to 2.5 up, against the outer radius of the tip, in "
       "millimetres, from 0 to 3 across. Five dots with short bars lie close to a straight line through the origin: "
       "0.29 g at 0.5 mm, 0.57 g at 1.0 mm, 0.88 g at 1.5 mm, 1.15 g at 2.0 mm and 1.45 g at 2.5 mm. A dashed straight "
       "line from the origin, marked Tate's law, rises more steeply, to 2.33 g at 2.5 mm.")


@figure("f1-11-exr-tate", size=(WIDE, 2.8), alt=ALT)
def exr_tate(c):
    f = Frame(c, (0.0, 3.0), (0.0, 2.5), (0.55, 0.35, 3.85, 2.45))
    f.axes(xlabel=r"$r$ (mm)", ylabel=r"$m_{20}$ (g)", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3],
           yticks=[0, 0.5, 1, 1.5, 2, 2.5], xticklabels=["0", "0.5", "1", "1.5", "2", "2.5", "3"],
           yticklabels=["0", "0.5", "1", "1.5", "2", "2.5"])
    c.path([f(0, 0), f(2.6, 20 * tate_mass(2.6e-3) * 1e3)], color="muted", width=0.9, dash="dashed")
    c.text(f(2.6, 20 * tate_mass(2.6e-3) * 1e3), "Tate's law", pos="right", gap=4)
    for r, m in zip(EXR_TATE_R, EXR_TATE_M20):
        x = r * 1e3
        p, q = f(x, m - ERR), f(x, m + ERR)
        c.path([p, q], color="ink", width=style.CTRL)
        for e in (p, q):
            c.path([(e[0] - 0.03, e[1]), (e[0] + 0.03, e[1])], color="ink", width=style.CTRL)
        f.mark(x, m, r=2.0)

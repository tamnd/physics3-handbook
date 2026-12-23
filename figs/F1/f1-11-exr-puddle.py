"""F1, Chapter 11, fig:phe-exr-puddle. Seven made-up heights of drops of glycerol on a plastic with the contact angle
90 degrees, against their half widths, on log axes (_f1_11.EXR_PUDDLE_A, EXR_PUDDLE_H: solutions of Young and Laplace
rounded to 0.05 mm), with bars of 0.05 mm for the errors of reading, for exr:phe-puddle.
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame
from _f1_11 import EXR_PUDDLE_A, EXR_PUDDLE_H

ERR = 0.05                                         # mm

ALT = ("A graph on log axes of the height of a drop of glycerol, in millimetres, from 0.3 to 10 up, against its half "
       "width, in millimetres, from 0.3 to 50 across. Seven dots with short vertical bars rise along a straight line "
       "from 0.5 mm at a half width of 0.5 mm to 2.7 mm at 4 mm, and then level off: 3.35 mm at 8 mm, 3.4 mm at 16 mm "
       "and 3.3 mm at 32 mm.")


@figure("f1-11-exr-puddle", size=(WIDE, 2.8), alt=ALT)
def exr_puddle(c):
    f = Frame(c, (0.3, 50.0), (0.3, 10.0), (0.5, 0.35, 3.85, 2.45), logx=True, logy=True)
    f.axes(xlabel=r"$a$ (mm)", ylabel=r"$h$ (mm)", xticks=[0.5, 1, 2, 5, 10, 20, 50], yticks=[0.5, 1, 2, 5, 10],
           xticklabels=["0.5", "1", "2", "5", "10", "20", "50"], yticklabels=["0.5", "1", "2", "5", "10"])
    for a, h in zip(EXR_PUDDLE_A, EXR_PUDDLE_H):
        x, y = a * 1e3, h * 1e3
        p, q = f(x, y - ERR), f(x, y + ERR)
        c.path([p, q], color="ink", width=style.CTRL)
        for e in (p, q):
            c.path([(e[0] - 0.03, e[1]), (e[0] + 0.03, e[1])], color="ink", width=style.CTRL)
        f.mark(x, y, r=2.0)

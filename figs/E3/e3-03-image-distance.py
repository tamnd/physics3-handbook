"""E3, Chapter 3, fig:lns-image-distance. The image distance s_i = s_o f/(s_o - f) of a thin lens with f = 100 mm
against the object distance s_o (thin_image of _e3_03), clipped to -400 mm < s_i < 600 mm. The real branch
(s_o > f, s_i > 0) and the virtual branch (s_o < f, s_i < 0); the dotted asymptotes s_o = f and s_i = f. The dots:
s_o = 300, 150 and 60 mm give s_i = 150, 300 and -150 mm (asserted).
"""

import numpy as np

from _e3_03 import W, thin_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 100.0
YLO, YHI = -400.0, 600.0
DOTS = [(300.0, 150.0), (150.0, 300.0), (60.0, -150.0)]
assert all(abs(thin_image(so, F) - si) < 1e-9 for so, si in DOTS)
X_LO = YLO * F / (YLO - F)      # the virtual branch leaves the plot at s_i = -400 mm
X_HI = YHI * F / (YHI - F)      # the real branch enters it at s_i = 600 mm
assert abs(thin_image(X_LO, F) - YLO) < 1e-9 and abs(thin_image(X_HI, F) - YHI) < 1e-9

ALT = ("A graph of the image distance against the object distance for a lens with a focal length of 100 "
       "millimetres. The object distance goes from 0 to 400 millimetres, and the image distance from minus 400 "
       "to 600 millimetres. Dotted lines mark the two asymptotes, at 100 millimetres on each axis. For objects "
       "beyond 100 millimetres the image distance is positive and the images are real. The curve comes down from "
       "the top near the asymptote and flattens towards 100 millimetres. For objects nearer than 100 millimetres "
       "the image distance is negative and the images are virtual. Dots mark objects at 300, 150 and 60 "
       "millimetres, with images at 150, 300 and minus 150 millimetres.")


@figure("e3-03-image-distance", size=(W(0.7), 2.6), alt=ALT)
def image_distance(c):
    f = ph.Frame(c, (0, 400), (YLO, YHI), box=(0.0, 0.0, 5.2, 3.4))
    f.axes(r"s_\mathrm{o}", r"s_\mathrm{i}", "mm", "mm", xticks=[0, 100, 200, 300, 400],
           yticks=[-400, -200, 0, 200, 400, 600])
    c.path([f(0, 0), f(400, 0)], color="ink", width=style.AXIS)
    f.curve(([F, F], [YLO, YHI]), color="ink", width=style.CTRL, dash="dotted")
    f.curve(([0, 400], [F, F]), color="ink", width=style.CTRL, dash="dotted")
    xs = np.linspace(X_HI, 400.0, 300)
    f.curve((xs, [thin_image(x, F) for x in xs]))
    xs = np.linspace(0.0, X_LO, 200)
    f.curve((xs, [thin_image(x, F) if x > 0 else 0.0 for x in xs]))
    for so, si in DOTS:
        f.point(so, si, r=2.4)
    c.text(f(300, 265), "real", pos="center")
    c.text(f(38, -290), "virtual", pos="center")

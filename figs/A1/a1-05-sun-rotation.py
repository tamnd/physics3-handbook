"""A1, Chapter 5, fig:spc-sun-rotation. The rotation of the Sun seen in its spectrum. Left: the disk of the Sun with
north up and east on the left, as on the sky; the Sun turns so that its east edge comes towards us and its west edge
moves away, a sketch not to scale. Right: the line H-alpha near its core from the two edges, a model.

The model takes the profile of H-alpha in the light of the whole Sun from the Kitt Peak flux atlas (Kurucz 2005,
data/A1/solar-spectrum, windows.csv at 0.0005 nm, air wavelengths) and shifts it by -0.0044 nm for the east edge and
+0.0044 nm for the west edge, the shifts of ex:spc-sun-edge (2.0 km/s at 656.28 nm by eq:spc-radial-velocity). The
real profile at each edge differs in shape from that of the whole disk; only the shift is the point. The dashed line
marks the core of the unshifted profile, at 656.2805 nm, the deepest point of the atlas in the window.
"""

import _a1_05 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

DL = 0.0044
assert round(k.C_KMS * DL / k.H_ALPHA, 1) == 2.0
WL, FL = k.window_c("H-alpha")
SEL = [(x, y) for x, y in zip(WL, FL) if 656.17 <= x <= 656.39]
CORE = min(SEL, key=lambda p: p[1])
assert round(CORE[0], 4) == 656.2805 and round(CORE[1], 2) == 0.18
X0, X1, Y0, Y1 = 656.20, 656.36, 0.15, 0.6

ALT = ("Two parts. On the left, the disk of the Sun with north up and east on the left, its axis upright, and a "
       "curved arrow across it from left to right: the east edge, marked coming closer, and the west edge, marked "
       "moving away. On the right, a plot of the residual flux from 0.15 to 0.6 against the wavelength from 656.20 to "
       "656.36 nm, with two dips of the same shape, the core of H-alpha. The dip of the east edge sits 0.0044 nm left "
       "of a dashed line at the rest core, and the dip of the west edge sits 0.0044 nm right of it.")


@figure("a1-05-sun-rotation", size=(FULL, 2.2), alt=ALT)
def sun_rotation(c):
    R = 0.75
    c.circle((0, 0), R, color="ink", width=0.8, fill=k.darker("#FFE9A8", 0.0))
    c.path([(0, -R - 0.15), (0, R + 0.15)], color="muted", width=0.5, dash="dashed")
    c.arc((0, 0.35), 0.62, 200, 340, n=50, color="ink", width=1.0, arrow="->")
    c.text((-R, 0), "E", pos="left", gap=4)
    c.text((R, 0), "W", pos="right", gap=4)
    c.text((0, R + 0.15), "N", pos="above", gap=2)
    c.text((-R, -R - 0.08), "coming closer", pos="below", gap=2)
    c.text((R, -R - 0.08), "moving away", pos="below", gap=2)
    k.not_to_scale(c, (0, -R - 0.5))
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(2.3, -0.9, 4.7, 0.85))
    f.axes(r"\lambda", "F", "nm", "", xticks=[656.20, 656.24, 656.28, 656.32, 656.36],
           xticklabels=["656.20", "656.24", "656.28", "656.32", "656.36"], yticks=[0.2, 0.3, 0.4, 0.5, 0.6], over=0.12)
    c.path([f(CORE[0], Y0), f(CORE[0], Y1)], color="muted", width=0.6, dash="dashed")
    for s, col, dash in ((-DL, "series1", "solid"), (DL, "series2", "dashed")):
        pts = [(x + s, y) for x, y in SEL if X0 <= x + s <= X1 and y <= Y1]
        c.path(f.pts([p[0] for p in pts], [p[1] for p in pts]), color=col, width=1.0, dash=dash)
    k.legend(c, (f(656.252, 0.56)[0], f(656.252, 0.56)[1]), [("east edge", "series1", "solid", 1.0),
                                                            ("west edge", "series2", "dashed", 1.0)], 0.17, 0.25)

"""S15, Chapter 13, fig:flu-scale (ex:flu-buoyancy; the still of the moving figure flu-buoyancy). A stone of
_s15_13a.ST_M = 1.5 kg and _s15_13a.ST_V = 0.50 L hangs on a string from a spring scale. (a) In air, the scale reads
the weight, 14.7 N. (b) Fully under fresh water in a beaker (_s15_13a.ST_DEPTH = 1), the scale reads 9.8 N, and
the water pushes up with F_B = 4.9 N. In the moving version, the stone goes down into the water and the reading
and F_B change with the part of it under the surface.
"""

from _s15_13a import ST_FB, ST_FG, ST_READ, spring_scale, stone, water

from phb.figlib import figure, style
from phb.figlib import physics as ph

TOP = 2.0                     # the beam that holds the scale
SY = 0.85                     # the middle of the stone
SW, SH = 0.36, 0.3
R_AIR = rf"{ST_FG:.1f}\ \mathrm{{N}}"
R_WATER = rf"{ST_READ:.1f}\ \mathrm{{N}}"
FB = rf"F_B = {ST_FB:.1f}\ \mathrm{{N}}"
assert R_AIR == r"14.7\ \mathrm{N}" and R_WATER == r"9.8\ \mathrm{N}" and FB == r"F_B = 4.9\ \mathrm{N}"

ALT = ("Two panels. In each, a spring scale hangs from a beam, and a grey stone hangs from its hook on a string. "
       "(a) In air: the scale reads 14.7 N. (b) The stone hangs fully under the water in a beaker: the scale reads "
       "9.8 N, and an arrow under the stone points up onto it, labelled F_B = 4.9 N.")


def rig(c, reading):
    ph.ceiling(c, -0.45, 0.45, TOP)
    hook = spring_scale(c, (0.0, TOP), reading=reading)
    c.segment(hook, (0.0, SY + SH / 2), color="ink", width=style.CTRL)
    stone(c, (0.0, SY), SW, SH)
    c.view(-0.62, 1.05, 0.15, TOP + 0.2)


def in_air(a):
    rig(a, R_AIR)


def in_water(b):
    x0, x1, floor, surf = -0.5, 0.95, 0.25, 1.15
    water(b, x0, x1, floor, surf)
    b.path([(x0, surf + 0.15), (x0, floor), (x1, floor), (x1, surf + 0.15)], color="ink", width=style.VECTOR)
    rig(b, R_WATER)
    ph.force(b, (0.0, SY - SH / 2 - 0.36), (0.0, 0.34), FB, color="ink", at=0.4, pos="right")


@figure("s15-13-scale", size=(3.6, 2.2), panels=2, alt=ALT)
def picture(a, b):
    a.caption = "in air"
    b.caption = "under water"
    in_air(a)
    in_water(b)

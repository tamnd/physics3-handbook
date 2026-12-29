"""S15, Chapter 13, fig:flu-exr-best-hole (exr:flu-best-hole). A wide tank stands on the floor with water 1.00 m
deep. Three small holes in its right wall are 0.25 m, 0.50 m and 0.75 m above the floor (BH_D, BH_H of
_s15_13c.py). Drawn to scale in metres. Short arrows show that each jet leaves its hole level; the jets are not
drawn on, since the problem asks where they land.
"""

from _s15_13a import water
from _s15_13c import BH_D, BH_H

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{BH_D:.2f}" == "1.00" and BH_H == (0.25, 0.50, 0.75)

X0, X1 = 0.0, 0.42            # m, the inner walls of the tank
TOP = 1.18                    # m, the top of the walls
GAP = 0.018                   # m, half the height of a hole in the drawing
JET = 0.16                    # m, the length of a jet arrow
HL = [rf"H = {hh:.2f}\,\mathrm{{m}}" for hh in BH_H]
DL = rf"{BH_D:.2f}\ \mathrm{{m}}"
assert HL == [r"H = 0.25\,\mathrm{m}", r"H = 0.50\,\mathrm{m}", r"H = 0.75\,\mathrm{m}"] and DL == r"1.00\ \mathrm{m}"

ALT = ("A tall tank stands on the floor, drawn to scale, with water 1.00 m deep, marked by a double arrow on its "
       "left. Its right wall has three small holes, one above another. A short arrow points level out of each "
       "hole. The holes are labelled H equals 0.25 m, H equals 0.50 m and H equals 0.75 m.")


@figure("s15-13-exr-best-hole", size=(2.8, 2.0), alt=ALT)
def best_hole(c):
    ph.ground(c, -0.3, 1.15, 0.0)
    water(c, X0, X1, 0.0, BH_D)
    c.path([(X0, TOP), (X0, 0.0), (X1, 0.0)], color="ink", width=style.VECTOR)
    ys = [0.0] + [y for hh in BH_H for y in (hh - GAP, hh + GAP)] + [TOP]
    for y0, y1 in zip(ys[0::2], ys[1::2]):          # the right wall, with a gap at each hole
        c.segment((X1, y0), (X1, y1), color="ink", width=style.VECTOR)
    for hh, lab in zip(BH_H, HL):
        c.path([(X1 + 0.02, hh), (X1 + JET, hh)], color="series1", width=style.VECTOR, arrow="->")
        c.label((X1 + JET, hh), lab, pos="right", gap=3.0)
    ph.dimension(c, (-0.12, 0.0), (-0.12, BH_D), DL, offset=0.0)
    c.view(-0.45, 1.15, -0.06, 1.22)

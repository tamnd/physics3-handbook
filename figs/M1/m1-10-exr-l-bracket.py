"""M1, Chapter 10, fig:exr-l-bracket and exr:l-bracket. An L-shaped bracket of uniform steel plate: two arms 40 cm long
on the outside and 10 cm wide, with the outer corner O at the origin. A dashed line cuts it into the two rectangles of
the solution: 40 cm x 10 cm along x and 10 cm x 30 cm along y. The centre of gravity (13.6 cm, 13.6 cm), which the
problem asks for, is not drawn."""

from _m1_10 import BODY, dim

from phb.figlib import HALF, figure, style

A, T = 40.0, 10.0
PARTS = [((0, 0), (A, T)), ((0, T), (T, A))]         # the two rectangles, by opposite corners
areas = [(q[0] - p[0]) * (q[1] - p[1]) for p, q in PARTS]
xc = sum(a * (p[0] + q[0]) / 2 for a, (p, q) in zip(areas, PARTS)) / sum(areas)
yc = sum(a * (p[1] + q[1]) / 2 for a, (p, q) in zip(areas, PARTS)) / sum(areas)
assert areas == [400.0, 300.0] and abs(xc - 13.57) < 0.01 and abs(xc - yc) < 1e-12
S = 0.05      # units of the drawing for each centimetre

ALT = ("An L-shaped plate. One arm lies along the bottom, 40 centimetres long and 10 centimetres high; the other arm "
       "rises along the left side to a height of 40 centimetres, 10 centimetres wide. The outer corner is O at the "
       "bottom left. A dashed line across the corner of the L cuts the plate into a long bottom rectangle and a "
       "shorter upright rectangle.")


@figure("m1-10-exr-l-bracket", size=(HALF, 2.4), alt=ALT)
def bracket(c):
    pts = [(0, 0), (A, 0), (A, T), (T, T), (T, A), (0, A)]
    c.polygon([(x * S, y * S) for x, y in pts], fill=BODY, color="ink", width=style.VECTOR)
    c.segment((0, T * S), (T * S, T * S), color="ink", width=style.CTRL, dash="dashed")
    c.point((0, 0), r=1.8)
    c.label((0, 0), "O", pos="below left")
    dim(c, (0, 0), (A * S, 0), "40\\,\\mathrm{cm}", off=(0, -0.22), pos="below")
    dim(c, (0, 0), (0, A * S), "40\\,\\mathrm{cm}", off=(-0.22, 0), pos="left")
    dim(c, (A * S, 0), (A * S, T * S), "10\\,\\mathrm{cm}", off=(0.2, 0), pos="right")
    dim(c, (0, A * S), (T * S, A * S), "10\\,\\mathrm{cm}", off=(0, 0.2), pos="above")

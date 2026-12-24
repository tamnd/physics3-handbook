"""S15, Chapter 3, fig:kpe-shelf (ex:kpe-shelf). The same book of 2.0 kg on a table top 0.80 m above the floor (drawn
dashed, where it was) and on a shelf 2.00 m above the floor (SHELF_* of _s15_03a.py), drawn to scale in metres, three
times. Each part has a dashed blue line at its level of zero, marked h = 0: (a) the floor, (b) the table top, (c) the
shelf. The value of U_g in joules stands above each book, as the table of the example prints it (SHELF_U).
"""

from _s15_03a import COL_UG, SHELF_TABLE, SHELF_TOP, SHELF_U, book, shelf, table

from phb.figlib import figure, style
from phb.figlib import physics as ph

XB_SHELF, XB_TABLE = 0.45, 1.35                # the middles of the books
TEXT = {"floor": ("15.696", "39.24"), "table": ("0", "23.544"), "shelf": ("-23.544", "0")}
for z, (u0, u1) in SHELF_U.items():
    assert abs(u0 - float(TEXT[z][0])) < 5e-4 and abs(u1 - float(TEXT[z][1])) < 5e-4

ALT = ("Three drawings of the same room, side by side. In each, a shelf is fixed to a wall 2.00 m above the floor and "
       "a table top stands 0.80 m above the floor. A book lies on the shelf, and a dashed outline shows where it lay "
       "on the table. A dashed line marks the level of zero, h = 0, and the value of U_g in joules stands above "
       "each book. (a) Zero at the floor: 15.696 on the table, 39.24 on the shelf. (b) Zero at the table top: 0 on "
       "the table, 23.544 on the shelf. (c) Zero at the shelf: minus 23.544 on the table, 0 on the shelf.")


def room(c, zero, key):
    """One part: the floor, the wall at x = 0 with the shelf, the table, the two books and the line of zero."""
    ph.ground(c, -0.15, 2.5, 0.0)
    c.path([(0.0, 0.0), (0.0, 2.45)], color="ink", width=style.VECTOR)
    for i in range(12):
        y = 0.2 * i + 0.1
        c.path([(0.0, y), (-0.1, y - 0.1)], color="ink", width=style.CONSTR)
    shelf(c, 0.0, 0.8, SHELF_TOP)
    table(c, 1.0, 1.7, SHELF_TABLE)
    book(c, XB_TABLE, SHELF_TABLE, dashed=True)
    book(c, XB_SHELF, SHELF_TOP)
    c.path([(0.0, zero), (2.45, zero)], color=COL_UG, width=style.CURVE, dash="dashed")
    c.label((2.45, zero), "h = 0", pos="above left", gap=2, color=COL_UG)
    u_table, u_shelf = TEXT[key]
    c.label((XB_TABLE, SHELF_TABLE + 0.08), u_table, pos="above", gap=2)
    c.label((XB_SHELF, SHELF_TOP + 0.08), u_shelf, pos="above", gap=2)


@figure("s15-03-shelf", size=(5.2, 2.3), panels=3, alt=ALT)
def shelf_zeros(a, b, c):
    a.caption = "zero at the floor"
    room(a, 0.0, "floor")
    b.caption = "zero at the table top"
    room(b, SHELF_TABLE, "table")
    c.caption = "zero at the shelf"
    room(c, SHELF_TOP, "shelf")

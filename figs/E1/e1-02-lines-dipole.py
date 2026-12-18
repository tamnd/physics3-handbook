"""E1, Chapter 2, fig:efl-lines-dipole. The field lines of +q and -q, computed: 16 lines leave +q, and all of them
end on -q, some after a long way round outside the picture."""

from _e1_02 import charge, draw_lines, lines

from phb.figlib import WIDE, figure

ALT = ("The field lines of a positive charge on the left and a negative charge of the same size on the right. The "
       "lines leave the positive charge in all directions and curve round to end on the negative charge. The lines "
       "between the charges are short and close together; the outer ones make wide loops.")
BOX = (-3.4, 3.4, -2.2, 2.2)


@figure("e1-02-lines-dipole", size=(WIDE, 2.75), alt=ALT)
def dipole(c):
    paths = lines([(1.0, (-1.0, 0.0)), (-1.0, (1.0, 0.0))], per_unit=16, box=(-300, 300, -300, 300), r0=0.13, h=0.02,
                  nmax=20000)
    ends = sum(1 for p in paths if abs(p[-1][0] - 1.0) < 0.2 and abs(p[-1][1]) < 0.2)
    assert len(paths) == 16 and ends == 16, (len(paths), ends)
    c.view(*BOX)
    draw_lines(c, paths, heads=(0.5,), clip=BOX)
    charge(c, (-1.0, 0.0), 1, r=0.16, label="+q", pos="above left")
    charge(c, (1.0, 0.0), -1, r=0.16, label="-q", pos="above right")

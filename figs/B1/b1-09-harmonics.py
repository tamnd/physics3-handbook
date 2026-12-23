"""B1, Chapter 9, fig:mus-harmonics, Section 2 (the modes of a string). The frequencies f_n = n f_1 of the first
eight modes of the A string of a guitar, f_1 = 110 Hz (eq:mus-string-modes), as dots, with the line through zero of
slope 110 Hz. The top dot is 880 Hz."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the frequency in hertz, from 0 to 900, against the number of the mode, from 0 to 8. Eight dots "
       "at the modes 1 to 8 lie on a straight line through the origin, from 110 Hz at mode 1 to 880 Hz at mode 8. "
       "The line is labelled with its slope, 110 Hz.")

F1 = 110.0
assert 8 * F1 == 880.0


@figure("b1-09-harmonics", size=(3.6, 2.6), aspect="auto", alt=ALT)
def harmonics(c):
    ph.plot_frame(c, 0, 8.6, 0, 960, x="n", y="f_n", yunit="Hz", xticks=range(0, 9),
                  yticks=[0, 220, 440, 660, 880], grid=True)
    c.segment((0.0, 0.0), (8.4, 8.4 * F1), color="accent", width=1.0)
    for n in range(1, 9):
        c.point((n, n * F1), color="ink", r=1.9)
    c.text((3.0, 3 * F1), "slope 110 Hz", pos="below right", halo=True)

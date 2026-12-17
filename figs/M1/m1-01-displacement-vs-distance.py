"""M1, Chapter 1, fig:displacement-vs-distance. A walk there and back: the displacement and the distance travelled.

A person walks from x = 2 m to x = 8 m, turns, and walks back to x = 5 m. The displacement is 5 - 2 = 3 m. The
distance travelled is 6 + 3 = 9 m.
"""

from phb.figlib import WIDE, figure, style

X0, XT, X1 = 2.0, 8.0, 5.0
assert X1 - X0 == 3.0 and abs(XT - X0) + abs(X1 - XT) == 9.0

ALT = ("A number line from 0 to 10 metres. An arrow goes from 2 to 8 above the line, and a second arrow comes back "
       "from 8 to 5 above the first. Under the line a coloured arrow from 2 to 5 is the displacement of 3 metres.")


@figure("m1-01-displacement-vs-distance", size=(WIDE, 1.7), alt=ALT)
def walk(c):
    c.number_line(0, 10, 1, every=1)
    c.text((10.75, -0.35), "x\\,(\\mathrm{m})", math=True, size="footnotesize")
    c.arrow((X0, 0.6), (XT, 0.6), color="ink", width=style.VECTOR)
    c.arrow((XT, 1.2), (X1, 1.2), color="ink", width=style.VECTOR)
    c.segment((XT, 0.6), (XT, 1.2), color="ink", width=style.VECTOR)
    c.label((3.5, 0.6), "6\\,\\mathrm{m}", pos="above", size="footnotesize")
    c.label(((XT + X1) / 2, 1.2), "3\\,\\mathrm{m}", pos="above", size="footnotesize")
    c.point((X0, 0), r=2.2, label="\\text{start}", pos="above left")
    c.point((X1, 0), r=2.2, hollow=True)
    c.label((X1, 0.0), "\\text{end}", pos="above", size="footnotesize")
    c.arrow((X0, -0.9), (X1, -0.9), color="accent", width=style.CURVE)
    c.label(((X0 + X1) / 2, -0.9), "\\Delta x = 3\\,\\mathrm{m}", pos="below", color="accent")

"""F1, Chapter 12, fig:san-chain. The chain of the impulse of a thruster firing of the Mars Climate Orbiter, from
mcomib1999, pp. 6 and 16: the program SM_FORCES (Small Forces) wrote the impulses in pound-force seconds into the
AMD file; the interface (the Software Interface Specification) asked for newton seconds; the navigation software
read the file as newton seconds, so each push was 4.45 times too small, and the path it computed was too high. The
step where the factor was lost, the reading, is in the accent.
"""

from phb.figlib import FULL, figure, style

from _f1_01 import box
from _f1_12 import LBF

ALT = ("Four rounded boxes in a row joined by arrows. The first box reads program Small Forces. An arrow marked "
       "lbf s goes to the second box, the file, with numbers and no units. Under the file a note reads: the "
       "interface asked for N s. An arrow in the accent marked as N s goes to the third box, the "
       "navigation software. Above this arrow a label in the accent reads each push 4.45 times too small. An arrow "
       "goes on to the fourth box, the predicted path, too high.")

Y = 0.75
W = 1.0


@figure("f1-12-chain", size=(FULL, 1.45), alt=ALT)
def chain(c):
    xs = (0.55, 1.98, 3.41, 4.84)
    texts = (["program", "Small Forces"], ["file: numbers,", "no units"], ["navigation", "software"],
             ["predicted path", "too high"])
    boxes = [box(c, x, Y, W, t) for x, t in zip(xs, texts)]
    for i in range(3):
        (x0, _, w0, _), (x1, _, w1, _) = boxes[i], boxes[i + 1]
        p, q = (x0 + w0 / 2 + 0.03, Y), (x1 - w1 / 2 - 0.03, Y)
        col = "accent" if i == 1 else "ink"
        c.arrow(p, q, color=col, width=style.VECTOR)
        if i == 0:
            c.text(((p[0] + q[0]) / 2, Y + 0.05), "lbf s", pos="above", gap=2)
        if i == 1:
            c.text(((p[0] + q[0]) / 2, Y + 0.05), "as N s", pos="above", gap=2, color="accent")
    c.text((xs[1], Y - 0.32), "the interface asked for N s", pos="below", gap=2)
    c.text((xs[2] - 0.7, Y + 0.45), f"each push {LBF:.2f} times too small", pos="above", gap=2, color="accent")

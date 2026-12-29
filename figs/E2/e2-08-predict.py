"""E2, Chapter 8, fig:dig-predict. The prediction: a tray of NAND gates of two inputs, with the truth table of the
NAND gate, and the gate to build from them, the exclusive OR, with its truth table. The answer, four gates, is
ex:dig-xor-nand.
"""

from _e2_08 import PART, gate

from phb.figlib import WIDE, figure

ALT = ("A drawing in three parts. On the left a tray holds six NAND gates, each with two inputs and a small circle at "
       "its output, and under it the table of a NAND: the output is 0 only for the inputs 1 and 1. In the middle an "
       "arrow with a question mark points from the tray to the right, and under it the choices 3, 4, 5 or 6. On the "
       "right is the symbol of the exclusive OR gate with inputs A and B and output Y, and under it its table: Y is 1 "
       "for the inputs 0 1 and 1 0, and 0 for 0 0 and 1 1.")


def table(c, x0, y0, rows, out, color="ink"):
    """A small truth table of two inputs with its top left corner at (x0, y0)."""
    dx, dy = 0.22, 0.16
    for j, name in enumerate(("A", "B", out)):
        c.label((x0 + dx * j, y0), name, pos="center", size="footnotesize", color=color)
    c.path([(x0 - 0.1, y0 - 0.08), (x0 + 2 * dx + 0.1, y0 - 0.08)], color=color, width=0.5)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c.label((x0 + dx * j, y0 - dy * (i + 1)), str(v), pos="center", size="footnotesize",
                    color="accent" if j == 2 else color)


@figure("e2-08-predict", size=(WIDE, 1.9), alt=ALT)
def predict(c):
    c.rounded_rect(0.0, 0.95, 1.75, 2.05, 0.08, color="muted", width=PART)
    for i in range(3):
        for j in range(2):
            gate(c, "NAND", (0.3 + 0.55 * i, 1.75 - 0.5 * j), s=0.26, lead=0.07)
    c.text((0.87, 2.08), "NAND gates", pos="above", size="footnotesize")
    table(c, 0.62, 0.72, ((0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)), "Y")
    c.arrow((2.0, 1.5), (2.75, 1.5), color="accent")
    c.label((2.375, 1.55), "?", pos="above", color="accent")
    c.text((2.375, 1.32), "3, 4, 5 or 6?", pos="below", size="footnotesize", color="accent")
    p = gate(c, "XOR", (3.25, 1.5), s=0.5)
    c.label(p["A"], "A", pos="left", size="footnotesize")
    c.label(p["B"], "B", pos="left", size="footnotesize")
    c.label(p["Y"], "Y", pos="right", size="footnotesize")
    c.text((3.5, 1.85), "exclusive OR", pos="above", size="footnotesize")
    table(c, 3.3, 0.72, ((0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)), "Y")

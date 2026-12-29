"""E2, Chapter 8, fig:dig-gates. The symbols of the six gates of the chapter, in the shapes of IEEE Std 91 that most
data sheets use: NOT, AND, OR, NAND, NOR and XOR, each with its inputs A and B on the left and its output Y on the
right, and its law under it.
"""

from _e2_08 import gate

from phb.figlib import FULL, figure

GATES = (("NOT", r"Y = \overline{A}"), ("AND", r"Y = AB"), ("OR", r"Y = A + B"),
         ("NAND", r"Y = \overline{AB}"), ("NOR", r"Y = \overline{A + B}"), ("XOR", r"Y = A \oplus B"))

ALT = ("Six gate symbols in two rows of three, each with its name and its law. NOT is a triangle pointing right with a "
       "small circle at its tip, one input A and the output Y equal to not A. AND has a flat back and a round front, "
       "Y equals A B. OR has a curved back and a pointed front, Y equals A plus B. NAND is the AND shape with a small "
       "circle at the output, and NOR the OR shape with a small circle. XOR is the OR shape with a second curve "
       "behind its back, Y equals A exclusive or B.")


@figure("e2-08-gates", size=(FULL, 2.1), alt=ALT)
def gates(c):
    for i, (kind, law) in enumerate(GATES):
        x, y = 0.45 + 1.75 * (i % 3), 1.45 - 1.05 * (i // 3)
        p = gate(c, kind, (x, y), s=0.5)
        c.label(p["A"], "A", pos="left", size="footnotesize")
        if "B" in p:
            c.label(p["B"], "B", pos="left", size="footnotesize")
        c.label(p["Y"], "Y", pos="right", size="footnotesize")
        c.label((x + 0.3, y + 0.3), r"\mathrm{" + kind + "}", pos="above", size="footnotesize", color="accent")
        c.label((x + 0.3, y - 0.3), law, pos="below", size="footnotesize")

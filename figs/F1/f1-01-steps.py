"""F1, Chapter 1, fig:fer-steps. The five steps of a Fermi estimate as five boxes in a row, with the return arrow.

The arrow from the last step back to the second is the return when the check fails: a wrong or a missing factor.
"""

from phb.figlib import FULL, figure, style

from _f1_01 import box

STEPS = [("1 Define", "the quantity", "and its unit"), ("2 Break", "it into", "factors"),
         ("3 Guess", "each factor", "from two bounds"), ("4 Multiply", "and find", "the factor"),
         ("5 Check", "against", "data")]
W, PITCH = 0.9, 1.08

ALT = ("Five boxes in a row, joined by arrows from left to right. They read: 1 Define, the quantity, and its unit; "
       "2 Break, it into, factors; 3 Guess, each factor, from two bounds; 4 Multiply, and find, the factor; "
       "5 Check, against, data. A dashed arrow "
       "runs under the boxes from box 5 back to box 2, with the words: if the check fails.")


@figure("f1-01-steps", size=(FULL, 1.25), alt=ALT)
def steps(c):
    boxes = [box(c, i * PITCH, 0, W, list(s), root=False) for i, s in enumerate(STEPS)]
    h = boxes[0][3]
    for a, b in zip(boxes, boxes[1:]):
        c.arrow((a[0] + W / 2 + 0.03, 0), (b[0] - W / 2 - 0.03, 0), width=style.VECTOR)
    y = -h / 2 - 0.22
    x4, x1 = boxes[4][0], boxes[1][0]
    c.path([(x4, -h / 2 - 0.03), (x4, y), (x1, y), (x1, -h / 2 - 0.03)], color="accent", width=0.7,
           dash="dashed", arrow="->")
    c.text(((x1 + x4) / 2, y - 0.02), "if the check fails", pos="below")

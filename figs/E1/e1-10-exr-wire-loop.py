"""E1, Chapter 10, fig:far-exr-wire-loop. A long straight wire and a square loop on a table, seen from above
(Exercise far-wire-loop).

The current I in the wire flows up the page, away from the reader, and grows. The field of the wire and the induced
current in the loop are the answer of the exercise, so they are not drawn.
"""

from phb.figlib import HALF, figure, style, tint

XW = 0.0                       # the wire
Y0, Y1 = -1.15, 1.15           # its ends on the table
S = 1.0                        # the side of the loop
X0 = 0.55                      # the near side of the loop
assert X0 > XW and abs(Y0) == abs(Y1) and S < Y1 - Y0      # the loop lies to the right of the wire, beside it

ALT = ("A view from above of a table. A long straight wire runs up the page, with an arrow I that points up and the "
       "word grows. A square loop of wire lies on the table to the right of it.")


@figure("e1-10-exr-wire-loop", size=(HALF, 2.3), alt=ALT)
def exr_wire_loop(c):
    c.path([(-0.65, Y0 - 0.15), (X0 + S + 0.35, Y0 - 0.15), (X0 + S + 0.35, Y1 + 0.15), (-0.65, Y1 + 0.15)],
           color="muted", width=style.CONSTR, closed=True, fill=tint("muted", 0.9))
    c.segment((XW, Y0), (XW, Y1), color="ink", width=style.CURVE)
    c.arrow((XW - 0.18, -0.35), (XW - 0.18, 0.35), color="ink", width=style.VECTOR, label="I", pos="left", at=0.5)
    c.text((XW - 0.18, -0.55), "grows", pos="left", size="small")
    c.path([(X0, -S / 2), (X0 + S, -S / 2), (X0 + S, S / 2), (X0, S / 2)], color="ink", width=style.CURVE,
           closed=True)

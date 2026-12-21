"""E1, Chapter 5, fig:cap-mis-net-zero. Charging a capacitor does not change its net charge (mis:cap-stores-charge).

The same circuit twice: a battery V, a switch and two metal plates. Each plate is neutral metal, drawn as a row of
plus signs (the nuclei) and a row of minus signs (the electrons), 6 of each. (a) The switch is open: each plate has
6 plus and 6 minus signs, so each plate and the capacitor have net charge 0. (b) The switch is closed: the battery
has moved 3 electrons from the top plate, round the circuit, to the bottom plate. The top plate now has 6 plus and
3 minus signs (+Q), the bottom plate 6 plus and 9 minus signs (-Q), and the net charge is +Q - Q = 0 as before.
What changed is the field E between the plates, which holds the energy Q^2/(2C) (eq:cap-energy). The 3 electrons
stand for Q; the numbers are for the drawing only.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

N = 6                                              # nuclei (plus signs) on each plate, and electrons when neutral
MOVED = 3                                          # electrons the battery moves from the top plate to the bottom
X0, X1 = 0.0, 2.6                                  # the plates, left and right ends
TOP = (0.9, 1.4)                                   # the top plate, bottom and top faces
BOT = (-0.5, 0.0)                                  # the bottom plate
XB = -0.9                                          # the battery and switch line

# (plus signs, minus signs) on the top and bottom plates
CASES = {"open": ((N, N), (N, N)), "closed": ((N, N - MOVED), (N, N + MOVED))}
for (tp, tm), (bp, bm) in CASES.values():
    assert tp + bp - tm - bm == 0                  # the net charge of the capacitor is zero in both panels
assert CASES["closed"][0][0] - CASES["closed"][0][1] == MOVED                     # top plate +Q
assert CASES["closed"][1][0] - CASES["closed"][1][1] == -MOVED                    # bottom plate -Q
assert max(max(t + b) for t, b in CASES.values()) <= 9                            # the signs fit on a row

ALT = ("Two panels with the same circuit: a battery V, a switch and two horizontal metal plates, one above the other. "
       "Left, switch open: each plate holds a row of 6 plus signs and a row of 6 minus signs; a 0 is beside each "
       "plate and the text below says net charge 0. Right, switch closed: an arrow labelled electrons goes from the "
       "top plate round the circuit to the bottom plate. The top plate now holds 6 plus signs and 3 minus signs and "
       "is labelled plus Q; the bottom plate holds 6 plus signs and 9 minus signs and is labelled minus Q. Arrows "
       "of the field E point down in the shaded gap between the plates. The text below says net charge plus Q "
       "minus Q equals 0.")


def row(c, y, n, s):
    """n signs of sign s spread evenly along a plate at height y."""
    dx = (X1 - X0) / n
    for k in range(n):
        c.label((X0 + dx * (k + 0.5), y), "+" if s > 0 else "-", pos="center", color="accent" if s > 0 else "ink",
                size="footnotesize", gap=0)


def panel(c, closed):
    c.view(-1.7, 3.35, -1.05, 1.75)
    (tp, tm), (bp, bm) = CASES["closed" if closed else "open"]
    ty, by = (TOP[0] + TOP[1]) / 2, (BOT[0] + BOT[1]) / 2
    if closed:                                     # the field in the gap, top (+) to bottom (-)
        c.region([(X0, BOT[1]), (X1, BOT[1]), (X1, TOP[0]), (X0, TOP[0])], color="accent", k=0.9)
        for x in (0.45, 1.05, 1.65):
            c.path([(x, TOP[0] - 0.08), (x, BOT[1] + 0.08)], color="accent", width=style.CTRL, arrow="->")
        c.label((2.25, (TOP[0] + BOT[1]) / 2), r"\mathbf{E}", pos="center", color="accent")
    for y0, y1 in (TOP, BOT):
        c.rounded_rect(X0, y0, X1, y1, 0.05, color="ink", width=style.CTRL, fill=tint("muted", 0.85))
    # the top plate: plus signs on its lower face, minus signs on its upper face
    row(c, TOP[0] + 0.13, tp, +1)
    row(c, TOP[1] - 0.13, tm, -1)
    # the bottom plate: minus signs on its upper face, plus signs on its lower face
    row(c, BOT[1] - 0.13, bm, -1)
    row(c, BOT[0] + 0.13, bp, +1)
    # the circuit
    ph.wire(c, [(X0, ty), (XB, ty), (XB, 0.45)])
    ph.switch(c, (XB, 0.45), (XB, ty), closed=closed, size=0.5)
    ph.battery(c, (XB, by), (XB, 0.25), label="V", side=-1)
    ph.wire(c, [(XB, 0.25), (XB, 0.45)])
    ph.wire(c, [(XB, by), (X0, by)])
    if closed:
        c.label((X1 + 0.12, ty), "+Q", pos="right", color="accent")
        c.label((X1 + 0.12, by), "-Q", pos="right")
        c.path([(0.35, TOP[1] + 0.12), (-1.45, TOP[1] + 0.12), (-1.45, BOT[0] - 0.12), (0.35, BOT[0] - 0.12)],
               color="ink", width=style.CTRL, arrow="->")
        c.text((-0.55, TOP[1] + 0.12), "electrons", pos="above")
        c.text(((X0 + X1) / 2, -0.88), "net charge $+Q - Q = 0$")
        c.caption = "switch closed"
    else:
        c.label((X1 + 0.12, ty), "0", pos="right")
        c.label((X1 + 0.12, by), "0", pos="right")
        c.text(((X0 + X1) / 2, -0.88), "net charge $0$")
        c.caption = "switch open"


@figure("e1-05-net-zero", size=(FULL, 2.0), panels=2, alt=ALT)
def net_zero(a, b):
    panel(a, closed=False)
    panel(b, closed=True)

"""E4, Chapter 3, fig:fim-bound. A slab whose polarization grows from left to right, and its bound charge.

Units of the drawing: the slab is W = 5 wide and H = 2.4 high, and P points along +x with P = P1 x/W, zero at the left
face. (a) Six rows of dipoles, 0.4 apart; in each row the centres are 0.85 apart, the rows shifted by different
fractions of that, and each dipole is a grey stroke from a minus to a plus of length 0.13 x, so that the moment of
each dipole, and P, grows as x. The dipoles shorter than 0.15 (near the left face, where P is almost zero) are left
out, and so are those whose plus sign would come within 0.1 of the right face. The dashed box runs from x = 1.8 to
3.95 and from y = 0.4 to 2.0 (between rows). One dipole crosses its left face and leaves a plus inside; three cross
its right face and leave a minus inside, so the box holds the net charge -2,
rho_b = -div P < 0 (counted from the dipoles drawn, asserted, and no face within 0.04 of a sign).
(b) The bound charge of the whole slab: 12 minus signs spread evenly through the volume (rho_b = -P1/W, uniform since
P grows linearly), 12 plus signs on the right face (sigma_b = P1), none on the left face (P = 0); the total is zero
(asserted). The wedge above the slab is P against x.
"""

from _e4_03a import dipole, minus, plus
from phb.figlib import FULL, figure, style, tint

W, H = 5.0, 2.4
SP, K = 0.85, 0.13
ROWS = [0.2 + 0.4 * j for j in range(6)]
PHASE = [0.0, 0.53, 0.21, 0.74, 0.42, 0.11]
S = 0.075
BOX = (1.8, 3.95, 0.4, 2.0)
SLAB = tint("muted", 0.88)


def dipoles():
    out = []
    for y, ph in zip(ROWS, PHASE):
        i = 0
        while (x := (i + ph) * SP + 0.3) * (1 + K / 2) + S <= W - 0.1:
            if K * x >= 0.15:
                out.append((x, y, K * x))
            i += 1
    return out


DIP = dipoles()
x0, x1, y0, y1 = BOX
inbox = [(x, y, l) for x, y, l in DIP if y0 < y < y1]
left = sum(1 for x, y, l in inbox if x - l / 2 < x0 < x + l / 2)
right = sum(1 for x, y, l in inbox if x - l / 2 < x1 < x + l / 2)
assert (left, right) == (1, 3)
# the charge in the box, from the ends of the dipoles that lie inside it
net = sum((x0 < x + l / 2 < x1) - (x0 < x - l / 2 < x1) for x, y, l in inbox)
assert net == left - right == -2
assert all(min(abs(x + e * l / 2 - f) for e in (-1, 1) for f in (x0, x1)) > 0.04 for x, y, l in inbox)
assert all(l < SP - 2 * S - 0.05 for _, _, l in DIP)        # neighbours in a row do not touch
assert all(x + l / 2 + S <= W - 0.1 for x, _, l in DIP)     # the plus signs stay inside the slab
NEG = [(W * (i + 0.5) / 4, H * (j + 0.5) / 3) for i in range(4) for j in range(3)]
POS = [(W + 0.13, H * (k + 0.5) / 12) for k in range(12)]
assert len(NEG) == len(POS) == 12

ALT = ("Two drawings of a shaded rectangular slab. (a) Six rows of small dipoles, each a short grey stroke with a "
       "minus at its left end and a plus at its right end; the dipoles are short near the left face and longer "
       "toward the right, and an arrow P above the slab points right. A dashed box in the middle has one dipole "
       "crossing its left face, which leaves a plus inside, and three crossing its right face, which leave minuses "
       "inside, so the box holds a net negative charge, marked rho b equals minus the divergence of P. (b) The same "
       "slab with twelve minus signs spread evenly through it and twelve plus signs along its right face, none on "
       "the left face, which is marked P equals 0. A wedge above the slab, P against x, grows from zero at the "
       "left to its largest value at the right.")


def slab(c):
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=SLAB, color="ink", width=style.VECTOR)


@figure("e4-03-bound", size=(FULL, 1.95), panels=2, alt=ALT)
def bound(a, b):
    for c in (a, b):
        c.view(-0.45, W + 0.5, -0.75, H + 0.75)
    # (a) the dipoles and the box
    slab(a)
    for x, y, l in DIP:
        dipole(a, (x, y), l, S)
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CTRL, dash="dashed", closed=True)
    a.arrow((1.0, H + 0.3), (4.0, H + 0.3), color="accent", width=style.CURVE)
    a.label((4.0, H + 0.3), "\\mathbf{P}", pos="right", color="accent")
    a.label(((x0 + x1) / 2, 0), "\\rho_\\mathrm{b} = -\\nabla\\cdot\\mathbf{P}", pos="below", gap=3)
    a.caption = "a small box"

    # (b) the bound charge of the slab
    slab(b)
    b.polygon([(0, H + 0.15), (W, H + 0.15), (W, H + 0.6)], fill=tint("accent", 0.8), color="accent",
              width=style.CTRL)
    b.label((W, H + 0.6), "P", pos="right", color="accent")
    for p in NEG:
        minus(b, p, S)
    for p in POS:
        plus(b, p, S)
    b.label((0, 0), "\\mathbf{P} = 0", pos="below", gap=3)
    b.label((W / 2, 0), "\\rho_\\mathrm{b} < 0", pos="below", gap=3)
    b.label((W + 0.13, 0), "\\sigma_\\mathrm{b} > 0", pos="below", gap=3)
    b.caption = "the whole slab"

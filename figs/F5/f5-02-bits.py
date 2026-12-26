"""F5, Chapter 2, fig:flt-bits. The 64 bits of the float64 nearest 0.1.

Parts of examples/F5/floats gives the sign bit 0, the biased exponent 1019 (01111111011) and the fraction
0x999999999999a. The bits are drawn in two rows of 32: the sign, the 11 bits of the exponent and the first 20 bits
of the fraction, then the other 32 bits of the fraction. The last bits, 1010, show the rounding up of the pattern
1001 1001 ... that 1/10 repeats for ever.
"""

from _f5_02 import parts

from phb.figlib import FULL, figure, style

S, E, F = parts(0.1)
BITS = f"{S:01b}{E:011b}{F:052b}"
assert (S, E, F) == (0, 1019, 0x999999999999A) and len(BITS) == 64

ALT = ("Two rows of 32 boxes, each holding a 0 or a 1. The first box of the top row is labelled sign and holds 0. "
       "The next eleven, labelled exponent, hold 01111111011, which a label reads as 1019. The rest of the top row "
       "and the whole bottom row are labelled fraction and hold 1001 repeated, ending in 1010. Below, a formula "
       "reads x equals minus 1 to the power 0, times one plus f over 2 to the 52, times 2 to the power 1019 minus 1023.")

W = 0.15


def cell(c, x, y, bit, fill):
    """One box of a bit at the lower left corner (x, y)."""
    if fill:
        c.region([(x, y), (x + W, y), (x + W, y + W * 1.4), (x, y + W * 1.4)], color=fill, k=0.85)
    c.path([(x, y), (x + W, y), (x + W, y + W * 1.4), (x, y + W * 1.4)], color="ink", width=style.AXIS, closed=True)
    c.label((x + W / 2, y + W * 0.7), bit, pos="center", math=False)


@figure("f5-02-bits", size=(FULL, 1.7), aspect="auto", alt=ALT)
def bits(c):
    y1, y2 = 0.95, 0.4
    for i, bit in enumerate(BITS):
        row, col = divmod(i, 32)
        fill = "accent" if i == 0 else ("grey" if i < 12 else None)
        cell(c, col * W, y1 if row == 0 else y2, bit, fill)
    top = y1 + W * 1.4
    c.brace((0, top + 0.03), (W, top + 0.03), "", amplitude=2.5)
    c.text((W / 2, top + 0.12), "sign", pos="above")
    c.brace((W, top + 0.03), (12 * W, top + 0.03), "", amplitude=3)
    c.text((6.5 * W, top + 0.12), "exponent, 1019", pos="above")
    c.brace((12 * W, top + 0.03), (32 * W, top + 0.03), "", amplitude=3)
    c.text((22 * W, top + 0.12), "fraction, 52 bits", pos="above")
    c.label((16 * W, y2 - 0.22),
            "x = (-1)^0 \\left(1 + \\frac{f}{2^{52}}\\right) \\times 2^{1019 - 1023}", pos="center")

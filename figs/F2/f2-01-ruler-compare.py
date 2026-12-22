"""F2, Chapter 1, fig:msr-ruler-compare. A measurement as a comparison: the end of a pencil on a ruler, and a zoom.

The end of the pencil is at 143.7 mm: between the marks for 143 mm and 144 mm, nearer to 144 (asserted). The ruler
runs from 132 mm to 150 mm with a mark at each millimetre; the zoom shows 142.6 mm to 144.4 mm, about seven times larger
on the page.
"""

from phb.figlib import figure, style, tint

END = 143.7
assert 143 < END < 144 and abs(END - 144) < abs(END - 143)

R0, R1, K = 132, 150, 0.22         # the ruler: 132 mm to 150 mm, 0.22 in per millimetre
Z0, Z1, KZ = 142.6, 144.4, 1.6     # the zoom: about seven times larger
YR, YZ = 1.3, 0.0                  # the top edge of the ruler, and of the ruler in the zoom
XZ = -0.1                          # the left edge of the zoom on the page

ALT = ("A ruler with a mark at each millimetre and numbers at 135, 140, 145 and 150 mm, and a pencil lying along it "
       "whose sharpened end is between the marks for 143 mm and 144 mm, nearer to 144. Below, a zoom of that part "
       "of the ruler shows the marks for 143 mm and 144 mm far apart and the end of the pencil between them, nearer "
       "to the mark for 144 mm.")


def X(v):
    return (v - R0) * K


def XZm(v):
    return XZ + (v - Z0) * KZ


def pencil(c, tip, k, y, x_back):
    """A pencil seen from the side, lying on the ruler with its tip at x = tip; k is the scale of the drawing."""
    h, cone = 0.075 * k, 0.3 * k
    c.polygon([(x_back, y), (tip - cone, y), (tip - cone, y + 2 * h), (x_back, y + 2 * h)], color="ink",
              width=style.VECTOR, fill=tint("accent", 0.8))
    c.polygon([(tip - cone, y), (tip, y), (tip - cone, y + 2 * h)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.85))


@figure("f2-01-ruler-compare", size=(4.45, 2.5), alt=ALT)
def ruler_compare(c):
    # the ruler, with the pencil on it
    c.polygon([(X(R0) - 0.1, YR - 0.45), (X(R1) + 0.1, YR - 0.45), (X(R1) + 0.1, YR), (X(R0) - 0.1, YR)],
              color="ink", width=style.VECTOR, fill=tint("muted", 0.93))
    for mm in range(R0, R1 + 1):
        n = 0.16 if mm % 10 == 0 else (0.12 if mm % 5 == 0 else 0.07)
        c.segment((X(mm), YR), (X(mm), YR - n), color="ink", width=style.AXIS)
        if mm % 5 == 0:
            c.label((X(mm), YR - 0.18), str(mm), pos="below", size="footnotesize", gap=1.0, tick=True)
    c.text((X(R1) + 0.15, YR - 0.3), "mm", pos="right")
    pencil(c, X(END), 1.0, YR + 0.01, X(R0) - 0.05)
    # the part of the ruler that the zoom shows
    c.polygon([(X(Z0), YR - 0.3), (X(Z1), YR - 0.3), (X(Z1), YR + 0.2), (X(Z0), YR + 0.2)], color="muted",
              width=style.CTRL, dash="dashed")
    # the zoom
    c.polygon([(XZm(Z0), YZ - 0.45), (XZm(Z1), YZ - 0.45), (XZm(Z1), YZ + 0.45), (XZm(Z0), YZ + 0.45)],
              color="muted", width=style.CTRL)
    c.helper((X(Z0), YR - 0.3), (XZm(Z0), YZ + 0.45))
    c.helper((X(Z1), YR - 0.3), (XZm(Z1), YZ + 0.45))
    c.region([(XZm(Z0), YZ - 0.45), (XZm(Z1), YZ - 0.45), (XZm(Z1), YZ), (XZm(Z0), YZ)], color="muted", k=0.93)
    c.segment((XZm(Z0), YZ), (XZm(Z1), YZ), color="ink", width=style.VECTOR)
    for mm in (143, 144):
        c.segment((XZm(mm), YZ), (XZm(mm), YZ - 0.3), color="ink", width=style.CURVE)
        c.label((XZm(mm), YZ - 0.3), f"{mm}\\ \\mathrm{{mm}}", pos="below", gap=2.0)
    pencil(c, XZm(END), 1.8, YZ + 0.01, XZm(Z0))
    c.helper((XZm(END), YZ), (XZm(END), YZ - 0.18))
    c.text((XZm(Z1) + 0.1, YZ + 0.2), "the end of the pencil", pos="right")
    c.arrow((XZm(Z1) + 0.08, YZ + 0.2), (XZm(END) + 0.08, YZ + 0.12), color="muted", width=style.CTRL)

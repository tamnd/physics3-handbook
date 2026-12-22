"""S14, Chapter 1, fig:msr-scale-reading. The end of a pencil read on a ruler with marks every millimetre.

The end of the pencil is at 147.5 mm, between the marks at 147 mm and 148 mm. The reading is 147.5 mm with an
uncertainty of half a division, 0.5 mm; the shaded band from 147 mm to 148 mm is the range of lengths that agree with
it. The interactive figure msr-scale-reading lets the reader move the pencil.
"""

from phb.figlib import FULL, figure, style

MM = 0.3                      # drawing units for one millimetre
LO, HI = 139, 156             # the part of the ruler that is drawn, in mm
END = 147.5                   # the end of the pencil, in mm
HALF = 0.5                    # the uncertainty, half a division, in mm

ALT = ("A ruler with a mark every millimetre and numbers 140, 145, 150 and 155. A pencil lies above it, and its "
       "pointed end is between the marks at 147 and 148. A shaded band covers the ruler from 147 to 148. A label "
       "gives 147.5 mm plus or minus 0.5 mm.")


def X(mm):
    return (mm - LO) * MM


@figure("s14-01-scale-reading", size=(4.8, 1.8), alt=ALT)
def reading(c):
    c.path([(X(LO), 0), (X(HI), 0), (X(HI), -0.8), (X(LO), -0.8)], color="ink", width=style.VECTOR, closed=True)
    c.region([(X(END - HALF), 0), (X(END + HALF), 0), (X(END + HALF), -0.8), (X(END - HALF), -0.8)],
             color="accent", k=0.6)
    for mm in range(LO + 1, HI):
        long = mm % 5 == 0
        c.path([(X(mm), 0), (X(mm), -(0.42 if long else 0.22))], color="ink", width=style.AXIS)
        if long:
            c.label((X(mm), -0.42), str(mm), pos="below", size="footnotesize", gap=2, tick=True)
    c.text((X(HI) - 0.15, -0.8), "mm", pos="above left", size="footnotesize")
    y = 0.32
    tip = X(END)
    c.path([(X(LO) - 0.2, y - 0.16), (tip - 0.9, y - 0.16), (tip, y), (tip - 0.9, y + 0.16), (X(LO) - 0.2, y + 0.16)],
           color="ink", width=style.VECTOR, fill="accent!20")
    c.path([(tip - 0.9, y - 0.16), (tip - 0.9, y + 0.16)], color="ink", width=style.CTRL)
    c.helper((tip, y), (tip, -0.1))
    c.text((X(LO) + 1.0, y), "pencil", pos="center")
    c.arrow((X(END + 3.5), 0.75), (X(END + HALF) + 0.05, 0.05), color="accent", width=style.CTRL)
    c.label((X(END + 3.5), 0.75), r"147.5\,\mathrm{mm} \pm 0.5\,\mathrm{mm}", pos="right", color="accent")

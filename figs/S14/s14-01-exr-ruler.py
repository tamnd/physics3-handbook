"""S14, Chapter 1, fig:msr-exr-ruler. A key on a ruler with marks every millimetre (exr:msr-ruler).

The left end of the key is on the mark of 2 cm (20 mm), and the right end is at 63.5 mm, between the marks at 63 mm
and 64 mm. The answer: the key is 43.5 mm long, uncertain by 1 mm (half a division at each end), so 44 mm +- 1 mm.
"""

from phb.figlib import figure, style

MM = 0.075
LEFT, RIGHT = 20.0, 63.5

ALT = ("A ruler from 0 to 8 centimetres with a mark every millimetre and a number at each centimetre. A key lies "
       "along the ruler: its round head is on the left, at the mark of 2, and the tip of its blade is on the right, "
       "between the marks at 6.3 and 6.4 centimetres.")


def X(mm):
    return mm * MM


@figure("s14-01-exr-ruler", size=(4.8, 1.4), alt=ALT)
def ruler(c):
    c.path([(X(-3), 0), (X(83), 0), (X(83), -0.75), (X(-3), -0.75)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    for mm in range(0, 81):
        long = mm % 10 == 0
        mid = mm % 5 == 0
        c.path([(X(mm), 0), (X(mm), -(0.32 if long else 0.22 if mid else 0.14))], color="ink", width=style.AXIS)
        if long:
            c.label((X(mm), -0.32), str(mm // 10), pos="below", size="footnotesize", gap=2, tick=True)
    c.text((X(80), -0.75), "cm", pos="above left", size="footnotesize")
    y = 0.22
    head_r = 0.18
    hx = X(LEFT) + head_r
    c.circle((hx, y), head_r, color="ink", width=style.VECTOR, fill="accent!25")
    c.circle((hx - 0.05, y), 0.05, color="ink", width=style.CTRL, fill="white")
    bx0, bx1 = hx + head_r, X(RIGHT)
    teeth = [(bx0, y + 0.07), (bx1 - 0.12, y + 0.07), (bx1, y), (bx1 - 0.12, y - 0.07)]
    x, k = bx1 - 0.12, 0
    while x > bx0 + 0.6:
        teeth.append((x, y - 0.07 if k % 2 == 0 else y - 0.13))
        x -= 0.12
        k += 1
    teeth += [(bx0 + 0.6, y - 0.07), (bx0, y - 0.07)]
    c.path(teeth, color="ink", width=style.VECTOR, closed=True, fill="accent!25")
    c.helper((X(LEFT), y - head_r), (X(LEFT), -0.05))
    c.helper((X(RIGHT), y - 0.02), (X(RIGHT), -0.05))

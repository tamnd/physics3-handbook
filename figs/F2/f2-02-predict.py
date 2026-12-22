"""F2, Chapter 2, fig:ins-predict. Three displays for the predictions of the chapter.

(a) A ruler with a mark at each millimetre, drawn from 20 mm to 26 mm, and a block whose edge lies at 23.4 mm, between
the marks for 23 mm and 24 mm (asserted). (b) A digital thermometer that shows 21.4 °C. (c) A stopwatch that shows
9.87 s. The panels have their own scales.
"""

from phb.figlib import FULL, figure, style, tint

EDGE = 23.4
assert 23 < EDGE < 24

ALT = ("Three panels. (a) A ruler with a mark at each millimetre and the numbers 20 to 26, and a block lying on it "
       "whose right edge is between the marks for 23 and 24. (b) A digital thermometer with a probe; its display "
       "shows 21.4 °C. (c) A round stopwatch with a button on top; its display shows 9.87 s.")

K = 0.22                                    # inches per millimetre in (a)


@figure("f2-02-predict", size=(FULL, 1.5), panels=3, share=False, alt=ALT)
def predict(a, b, c):
    # (a) the ruler and the edge of a block
    def X(v):
        return (v - 20) * K

    a.polygon([(X(19.6), -0.35), (X(26.4), -0.35), (X(26.4), 0), (X(19.6), 0)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.93))
    for mm in range(20, 27):
        a.segment((X(mm), 0), (X(mm), -0.12), color="ink", width=style.AXIS)
        a.label((X(mm), -0.12), str(mm), pos="below", size="footnotesize", gap=0.8, tick=True)
    for k in range(20, 26):
        a.segment((X(k + 0.5), 0), (X(k + 0.5), -0.06), color="ink", width=style.AXIS)
    a.polygon([(X(19.6), 0.01), (X(EDGE), 0.01), (X(EDGE), 0.4), (X(19.6), 0.4)], color="ink", width=style.VECTOR,
              fill=tint("accent", 0.8))
    a.caption = "ruler"
    # (b) the digital thermometer
    b.rounded_rect(0, 0, 1.0, 0.6, 0.08, color="ink", width=style.VECTOR)
    b.rounded_rect(0.1, 0.14, 0.9, 0.46, 0.03, color="ink", width=style.AXIS, fill=tint("muted", 0.92))
    b.text((0.5, 0.3), "21.4 °C")
    b.segment((1.0, 0.3), (1.15, 0.3), color="ink", width=style.CURVE)
    b.segment((1.15, 0.3), (1.6, 0.3), color="ink", width=style.VECTOR)
    b.caption = "thermometer"
    # (c) the stopwatch
    c.circle((0, 0), 0.5, color="ink", width=style.VECTOR)
    c.circle((0, 0), 0.43, color="muted", width=style.CONSTR)
    c.polygon([(-0.06, 0.5), (0.06, 0.5), (0.06, 0.6), (-0.06, 0.6)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.8))
    c.polygon([(-0.1, 0.6), (0.1, 0.6), (0.1, 0.65), (-0.1, 0.65)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.8))
    c.rounded_rect(-0.32, -0.14, 0.32, 0.14, 0.03, color="ink", width=style.AXIS, fill=tint("muted", 0.92))
    c.text((0, 0), "9.87 s")
    c.caption = "stopwatch"

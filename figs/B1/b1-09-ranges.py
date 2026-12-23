"""B1, Chapter 9, fig:mus-ranges, Section 1 (frequency and pitch). The range of hearing, 20 Hz to 20 kHz, and the
ranges of the fundamentals of a piano (A0 27.5 Hz to C8 4186 Hz), a guitar (E2 82.4 Hz to the 22nd fret of the top
string, D6 1175 Hz), a violin (G3 196 Hz to E7 2637 Hz), a flute (C4 262 Hz to C7 2093 Hz) and a singing voice
(a bass E2 82 Hz to a soprano C6 1047 Hz), as bars on a log axis of frequency from 10 Hz to 20 kHz. The plot is of
log10 f."""

import math

from phb.figlib import figure

ALT = ("A horizontal log axis of frequency from 10 Hz to 20 kHz, with six bars above it. From the top: hearing, from "
       "20 Hz to 20 kHz; piano, from 27.5 Hz to 4186 Hz; guitar, from 82.4 Hz to 1175 Hz; violin, from 196 Hz to "
       "2637 Hz; flute, from 262 Hz to 2093 Hz; and voice, from 82 Hz to 1047 Hz. Each bar has its name above its "
       "left end.")

BARS = [("hearing", 20.0, 20000.0), ("piano", 27.5, 4186.0), ("guitar", 82.4, 1175.0), ("violin", 196.0, 2637.0),
        ("flute", 262.0, 2093.0), ("voice", 82.0, 1047.0)]
assert round(329.63 * 2 ** (22 / 12)) == 1175 and 440 / 16 == 27.5 and round(440 * 2 ** (39 / 12)) == 4186
TICKS = [(10, "10 Hz"), (100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz")]
X0, X1 = 1.0, math.log10(20000.0)
H = 0.62


@figure("b1-09-ranges", size=(5.2, 2.5), aspect="auto", alt=ALT)
def ranges(c):
    c.arrow((X0, 0.0), (X1 + 0.12, 0.0), color="ink", width=0.8)
    for f, lab in TICKS:
        x = math.log10(f)
        c.segment((x, 0.0), (x, -0.12), color="ink", width=0.7)
        c.text((x, -0.12), lab, pos="below")
        for k in range(2, 10):
            if f * k <= 20000:
                xm = math.log10(f * k)
                c.segment((xm, 0.0), (xm, -0.06), color="ink", width=0.5)
        c.segment((x, 0.2), (x, 6 * H + 0.2), color="light", width=0.6)
    c.label((X1 + 0.12, 0.0), "f", pos="right")
    for i, (name, lo, hi) in enumerate(BARS):
        y = (5 - i) * H + 0.3
        a, b = math.log10(lo), math.log10(hi)
        c.region([(a, y), (b, y), (b, y + 0.2), (a, y + 0.2)], color="muted" if i == 0 else "accent", k=0.3)
        c.text((a, y + 0.2), name, pos="above right", halo=True)
    c.view(X0 - 0.15, X1 + 0.35, -0.55, 6 * H + 0.5)

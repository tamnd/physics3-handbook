"""B1, Chapter 9, fig:mus-intervals, Section 5 (scales). The harmonics up to 1000 Hz of A2 at 110 Hz and of the
notes in the ratios 4/3, 3/2 and 2 above it, D3 (146.67 Hz), E3 (165 Hz) and A3 (220 Hz), each as a row of ticks. A
dot marks each harmonic that is also a harmonic of A2: every one for the octave, every second for the fifth and
every third for the fourth."""

from fractions import Fraction

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Four rows of short vertical ticks along a frequency axis from 0 to 1000 hertz. The top row, A2, has nine "
       "ticks evenly spaced from 110 to 990. The rows below are D3, labelled fourth, 4/3, with ticks every 146.7 "
       "hertz; E3, labelled fifth, 3/2, with ticks every 165 hertz; and A3, labelled octave, 2, with ticks every "
       "220 hertz. Dots sit on the ticks that line up with a tick of A2: two on the D3 row, at 440 and 880, three on "
       "the E3 row, at 330, 660 and 990, and all four on the A3 row.")

F0 = 110
ROWS = [("A2", Fraction(1), None), ("D3", Fraction(4, 3), "fourth, 4/3"), (f"E{3}", Fraction(3, 2), "fifth, 3/2"),
        ("A3", Fraction(2), "octave, 2")]


def harmonics(r):
    f = F0 * r
    return [k * f for k in range(1, 1000) if k * f <= 1000]


def shared(r):
    return [h for h in harmonics(r) if h.denominator == 1 and h % F0 == 0]


assert [int(h) for h in shared(Fraction(4, 3))] == [440, 880]
assert [int(h) for h in shared(Fraction(3, 2))] == [330, 660, 990]
assert len(shared(Fraction(2))) == len(harmonics(Fraction(2))) == 4


@figure("b1-09-intervals", size=(5.3, 2.3), aspect="auto", alt=ALT)
def intervals(c):
    ys = [3, 2, 1, 0]
    ph.plot_frame(c, 0, 1040, -0.6, 3.6, x="f", xunit="Hz", y="", xticks=[0, 200, 400, 600, 800, 1000], yticks=ys,
                  yticklabels=[r"\mathrm{A2}", r"\mathrm{D3}", r"\mathrm{E3}", r"\mathrm{A3}"], grid=False)
    for y, (_, r, name) in zip(ys, ROWS):
        c.segment((0, y), (1000, y), color="light", width=0.5)
        for h in harmonics(r):
            c.segment((float(h), y - 0.25), (float(h), y + 0.25), color="ink", width=1.0)
        if r != 1:
            for h in shared(r):
                c.point((float(h), y), color="accent", r=2.2)
        if name:
            c.text((1010, y), name, pos="right")

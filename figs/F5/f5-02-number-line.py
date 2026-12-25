"""F5, Chapter 2, fig:flt-number-line. The floats of a toy format with 3 bits of fraction.

The numbers (1 + k/8) 2^e for k = 0 to 7 and e = -2 to 2, with 0, between 0 and 8: eight numbers in each interval
from a power of 2 to the next, so the gap doubles at each power of 2. The gaps 1/8, 1/4 and 1/2 are marked above
the line. float64 has the same pattern with 2^52 numbers in each interval.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TOY = sorted({0.0} | {(1 + k / 8) * 2.0 ** e for e in range(-2, 3) for k in range(8)})
assert len(TOY) == 41 and TOY[-1] == 7.5 and TOY[1] == 0.25

ALT = ("A number line from 0 to 8 with ticks at the numbers of a toy format. Between 0.25 and 0.5 the ticks are "
       "close; between each power of 2 and the next there are eight ticks, so their gap doubles at 0.5, 1, 2 and 4. "
       "Taller ticks mark the powers of 2. Braces above the line mark one gap of 1/8 between 1 and 2, one of 1/4 "
       "between 2 and 4, and one of 1/2 between 4 and 8. A tick stands at 0 with an empty stretch up to 0.25.")


@figure("f5-02-number-line", size=(FULL, 1.3), aspect="auto", alt=ALT)
def number_line(c):
    f = ph.Frame(c, (-0.2, 8.2), (-1, 1), box=(0, 0, 5.1, 1.0))
    c.segment(f(-0.2, 0), f(8.2, 0), color="ink", width=style.AXIS)
    for x in TOY:
        tall = x in (0.25, 0.5, 1, 2, 4)
        c.segment(f(x, 0), f(x, 0.32 if tall else 0.18), color="ink", width=style.VECTOR if tall else style.AXIS)
    c.segment(f(8, 0), f(8, 0.32), color="ink", width=style.VECTOR)
    for x, s in [(0, "0"), (1, "1"), (2, "2"), (4, "4"), (8, "8")]:
        c.label(f(x, 0), s, pos="below")
    c.label(f(0.5, 0), "\\tfrac12", pos="below")
    for x0, x1, s in [(1, 1.125, "1/8"), (2, 2.25, "1/4"), (4, 4.5, "1/2")]:
        c.brace(f(x0, 0.4), f(x1, 0.4), "", amplitude=2.5)
        c.text(f((x0 + x1) / 2, 0.47), s, pos="above", color="accent")

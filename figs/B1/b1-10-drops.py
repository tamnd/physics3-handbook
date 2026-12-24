"""B1, Chapter 10, fig:col-drops, Section 2 (white clouds). Bars for blue (450 nm), green (550 nm) and red (700 nm),
scaled to 1 for green. (a) Molecules: (550/lambda)^4 = 2.23, 1, 0.38. (b) Cloud drops of about 10 micrometres: equal
bars. The book has no spectral colours, so the bars are named."""

from phb.figlib import figure

ALT = ("Two bar charts with three bars each, labelled blue, green and red. Chart a, labelled molecules: the blue bar "
       "is tallest at 2.23, green is 1 and red is shortest at 0.38. Chart b, labelled cloud drops: the three bars "
       "are equal, each 1.")

A = [(550 / 450) ** 4, 1.0, (550 / 700) ** 4]
assert [round(v, 2) for v in A] == [2.23, 1.0, 0.38]


def bars(c, vals):
    for k, (name, v) in enumerate(zip(("blue", "green", "red"), vals)):
        x = 0.8 + 1.4 * k
        c.region([(x - 0.4, 0), (x + 0.4, 0), (x + 0.4, v), (x - 0.4, v)], color="accent", k=0.45)
        c.text((x, v), "%.2f" % v if v != 1 else "1", pos="above")
        c.text((x, 0), name, pos="below")
    c.segment((0, 0), (4.2, 0), color="ink", width=0.8)
    c.view(-0.2, 4.4, -0.45, 2.75)


@figure("b1-10-drops", size=(4.6, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def drops(a, b):
    bars(a, A)
    a.caption = "molecules"
    bars(b, [1.0, 1.0, 1.0])
    b.caption = "cloud drops"

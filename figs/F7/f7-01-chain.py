"""F7, Chapter 1, fig:rdp-chain, Section 1 (from Ptolemy to the printed page). The catalogue of the Almagest from
Ptolemy to the modern editions, after Peters and Knobel (1915), pages 7 to 14: the Greek tradition on the left, the
Arabic on the right, one row for each date, read down. The rows are in order of time but not to scale; the dates
stand on the axis at the left. Each arrow is a copy or a translation; the dashed arrows cross the gap of about 700
years from Ptolemy to the oldest manuscripts. Grynaeus has no arrow, since it is not known which manuscript he used
(page 10). Halma worked from the Greek manuscripts of Paris, Peters and Knobel from the Greek and the Arabic."""

from phb.figlib import figure

ROWS = ["2nd century", "9th century", "12th century", "1450", "1515", "1528", "1538", "1816", "1915", "1984"]
DY = 0.34
Y = {d: -k * DY - (0.2 if k else 0.0) for k, d in enumerate(ROWS)}
XG, XA, XC, W, H = 1.35, 3.45, 2.4, 1.8, 0.24

ALT = ("A diagram that runs from top to bottom along a time axis on the left, from the second century to the "
       "twentieth. At the top a box reads Ptolemy, Alexandria, second century. A gap marked about 700 years leads "
       "down to two branches. The left branch, Greek, has boxes for the ninth-century codices of Paris and the "
       "Vatican, the codices brought to Rome in 1450, the Latin of Trapezuntius printed in 1528, and the Greek of "
       "Grynaeus printed in 1538. The right branch, Arabic, has boxes for the translation of about 827, the Latin of "
       "Gerard of Cremona in the twelfth century, and the Latin printed by Liechtenstein in 1515. The Greek branch "
       "leads down to Halma, 1816, and both branches to Peters and Knobel, 1915. A last box reads Toomer, 1984.")


def box(c, x, row, words):
    y = Y[row]
    c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.05, color="ink", width=0.5)
    c.text((x, y), words)


def link(c, a, b, dash="solid"):
    """An arrow from the bottom of the box at a = (x, row) to the top of the box at b."""
    (xa, ra), (xb, rb) = a, b
    c.arrow((xa, Y[ra] - H / 2), (xb, Y[rb] + H / 2), color="ink", width=0.5, dash=dash)


@figure("f7-01-chain", size=(5.3, 3.5), aspect="equal", alt=ALT)
def chain(c):
    c.segment((0.08, Y[ROWS[0]] + 0.15), (0.08, Y[ROWS[-1]] - 0.15), color="muted", width=0.5)
    for d in ROWS:
        c.segment((0.04, Y[d]), (0.12, Y[d]), color="muted", width=0.5)
        c.text((0.0, Y[d]), d, pos="left", gap=1.5)
    box(c, XC, "2nd century", "Ptolemy, Alexandria")
    box(c, XG, "9th century", "Paris 2389, Vatican 1594")
    box(c, XA, "9th century", "Arabic, about 827")
    box(c, XA, "12th century", "Gerard of Cremona, Latin")
    box(c, XG, "1450", "codices brought to Rome")
    box(c, XA, "1515", "Liechtenstein, Latin")
    box(c, XG, "1528", "Trapezuntius, Latin")
    box(c, XG, "1538", "Grynaeus, Greek")
    box(c, XC, "1816", "Halma, Greek and French")
    box(c, XC, "1915", "Peters and Knobel")
    box(c, XC, "1984", "Toomer, English")
    link(c, (XC - 0.4, "2nd century"), (XG, "9th century"), dash="dashed")
    link(c, (XC + 0.4, "2nd century"), (XA, "9th century"), dash="dashed")
    c.text((XC, (Y["2nd century"] + Y["9th century"]) / 2), "about 700 years", pos="center", halo=True)
    ym = (Y["2nd century"] - H / 2 + Y["9th century"] + H / 2) / 2
    c.text(((XC - 0.4 + XG) / 2, ym), "Greek", pos="left", gap=9.0, color="muted")
    c.text(((XC + 0.4 + XA) / 2, ym), "Arabic", pos="right", gap=9.0, color="muted")
    link(c, (XA, "9th century"), (XA, "12th century"))
    link(c, (XA, "12th century"), (XA, "1515"))
    link(c, (XG, "1450"), (XG, "1528"))
    # the Greek manuscripts to Halma and to Peters and Knobel, round the left of the Greek boxes
    xl, yg = 0.3, Y["9th century"]
    c.path([(XG - W / 2, yg), (xl, yg), (xl, Y["1915"]), (XC - W / 2, Y["1915"])], color="ink", width=0.5,
           arrow="->")
    c.path([(xl, Y["1816"]), (XC - W / 2, Y["1816"])], color="ink", width=0.5, arrow="->")
    # the Arabic manuscripts to Peters and Knobel, round the right
    xr, ya = XA + W / 2 + 0.15, Y["9th century"]
    c.path([(XA + W / 2, ya), (xr, ya), (xr, Y["1915"]), (XC + W / 2, Y["1915"])], color="ink", width=0.5,
           arrow="->")

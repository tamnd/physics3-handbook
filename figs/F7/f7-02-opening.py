"""F7, Chapter 2, fig:nas-opening, the opening. Five dates of the chapter on one time line: Tycho measures the comet
on 23 November 1577 and prints his book on it in 1588 (Dreyer, Opera omnia IV, 1922, p. 95); Kepler's twelve
oppositions of Mars run from 18 November 1580 to 28 March 1604 (Frisch, Opera omnia III, 1860, p. 241, Julian
dates); the Astronomia nova appears in 1609; Galileo's numbers for the moons of Jupiter run from 12 January to
2 March 1610 (Favaro, Opere III.1, 1892, pp. 80 to 94), the year of the Sidereus nuncius. All marks are dates of the
sources, so all are hollow."""

from phb.figlib import figure

COMET = 1577 + (334 - 0.5) / 365      # 23 November 1577
BOOK, NOVA, NUNCIUS = 1588.5, 1609.5, 1610.5
OPP0, OPP1 = 1580 + 322 / 366, 1604 + 87 / 366
NIGHT0, NIGHT1 = 1610 + 11 / 365, 1610 + 60 / 365
assert 1577.8 < COMET < 1578 and round(OPP1 - OPP0, 1) == 23.4 and NIGHT1 - NIGHT0 < 0.2

ALT = ("A time line from 1570 to 1615. A hollow mark at 1577 is labelled Tycho measures the comet. A hollow mark at "
       "1588 is labelled Tycho's book on the comet. A bracket from 1580 to 1604 is labelled twelve oppositions of "
       "Mars. A hollow mark at 1609 is labelled Astronomia nova. A hollow mark at 1610 is labelled Sidereus nuncius, "
       "and a short bar from January to March 1610 above it is labelled Galileo's nights.")


@figure("f7-02-opening", size=(5.3, 1.9), aspect="auto", alt=ALT)
def opening(c):
    c.view(1565, 1626, -1.3, 1.6)
    c.arrow((1567, 0), (1617, 0), color="ink", width=0.6)
    for x in (1570, 1580, 1590, 1600, 1610):
        c.segment((x, -0.06), (x, 0.06), color="ink", width=0.5)
        c.text((x, -0.06), str(x), pos="below", gap=1.5)
    for x, h, words, pos in ((COMET, 0.55, "Tycho measures the comet", "above"),
                             (BOOK, 1.05, "Tycho's book on the comet", "above"),
                             (NOVA, 0.55, "Astronomia nova", "above left"),
                             (NUNCIUS, 1.05, "Sidereus nuncius", "above left")):
        c.segment((x, 0), (x, h), color="muted", width=0.4)
        c.text((x, h), words, pos=pos, gap=1.5)
        c.point((x, 0), hollow=True, r=2.2)
    # Galileo's nights: a short bar above the axis
    c.segment((NIGHT0, 0.3), (NIGHT1, 0.3), color="ink", width=2.0)
    c.text((NIGHT1 + 0.4, 0.3), "Galileo's nights", pos="right", gap=1.5)
    # the twelve oppositions of Mars: a bracket below the axis
    low = -0.8
    c.segment((OPP0, low + 0.12), (OPP0, low), color="ink", width=0.5)
    c.segment((OPP1, low + 0.12), (OPP1, low), color="ink", width=0.5)
    c.segment((OPP0, low), (OPP1, low), color="ink", width=0.5)
    c.text(((OPP0 + OPP1) / 2, low), "twelve oppositions of Mars", pos="below", gap=1.5)

"""F7, Chapter 1, fig:rdp-opening, the opening. Four dates of Ptolemy's star catalogue on one time line, in the
astronomical count of years (year 0 is 1 BCE): Hipparchus observes Regulus in 128 BCE (year -127), the longitudes of
15 stars carry the year A.D. 54 with a standard error of 3 years (Section 3), Peters and Knobel found A.D. 58, Ptolemy
names the beginning of the reign of Antoninus, A.D. 137.5, and observes Regulus on 23 February 139. Hollow marks are
values of the sources, the accent mark the value computed in the chapter."""

from phb.figlib import figure

HIPP, YEAR, SE, PK, EPOCH, OBS = -127, 54, 3, 58, 137.5, 139
assert round(EPOCH - (HIPP - 0.5)) == 265
TICKS = [(-199, "200 BCE"), (-99, "100 BCE"), (1, "AD 1"), (100, "AD 100"), (200, "AD 200")]

ALT = ("A time line from 200 BCE to AD 200. A hollow mark at 128 BCE is labelled Hipparchus observes Regulus. A "
       "filled mark at AD 54 has an error bar from 51 to 57 and is labelled the year the longitudes carry. A hollow "
       "mark at AD 58 is labelled Peters and Knobel 1915. A hollow mark at AD 137.5 is labelled the epoch Ptolemy "
       "names, and a small mark at AD 139 is labelled Ptolemy observes Regulus. A bracket between 128 BCE and AD "
       "137.5 is labelled 265 years.")


@figure("f7-01-opening", size=(5.3, 1.9), aspect="auto", alt=ALT)
def opening(c):
    c.view(-225, 235, -1.25, 1.7)
    c.arrow((-215, 0), (228, 0), color="ink", width=0.6)
    for x, word in TICKS:
        c.segment((x, -0.06), (x, 0.06), color="ink", width=0.5)
        c.text((x, -0.06), word, pos="below", gap=1.5)
    # above the line: Hipparchus, the year of the longitudes, the epoch
    c.segment((HIPP, 0), (HIPP, 0.45), color="muted", width=0.4)
    c.text((HIPP, 0.45), "Hipparchus observes Regulus", pos="above", gap=1.5)
    c.segment((YEAR, 0), (YEAR, 0.45), color="accent", width=0.4)
    up = 0.2
    c.text((YEAR, 0.45), "the year the longitudes carry", pos="above", gap=1.5, color="accent")
    c.segment((EPOCH, 0), (EPOCH, 0.95), color="muted", width=0.4)
    c.text((EPOCH, 0.95), "the epoch Ptolemy names", pos="above left", gap=1.5)
    # below the line: Peters and Knobel, Ptolemy's observation
    c.segment((PK, 0), (PK, -0.55), color="muted", width=0.4)
    c.text((PK, -0.55), "Peters and Knobel 1915", pos="below", gap=1.5)
    c.segment((OBS, 0), (OBS, -0.95), color="muted", width=0.4)
    c.text((OBS, -0.95), "Ptolemy observes Regulus", pos="below left", gap=1.5)
    # the marks
    c.segment((YEAR - SE, up), (YEAR + SE, up), color="accent", width=0.8)
    for x in (YEAR - SE, YEAR + SE):
        c.segment((x, up - 0.07), (x, up + 0.07), color="accent", width=0.6)
    c.point((YEAR, up), color="accent", r=2.2)
    c.point((HIPP, 0), hollow=True, r=2.2)
    c.point((PK, 0), hollow=True, r=2.2)
    c.point((EPOCH, 0), hollow=True, r=2.2)
    c.point((OBS, 0), r=1.2)
    # the bracket of 265 years
    top = 1.45
    c.segment((HIPP, top - 0.1), (HIPP, top), color="ink", width=0.5)
    c.segment((EPOCH, top - 0.1), (EPOCH, top), color="ink", width=0.5)
    c.segment((HIPP, top), (EPOCH, top), color="ink", width=0.5)
    c.text(((HIPP + EPOCH) / 2, top), "265 years", pos="above", gap=1.5)

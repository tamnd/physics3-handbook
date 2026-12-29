"""F7, Chapter 2, fig:exr-nas-sunset, exr:nas-sunset. The evening of 12 January 1610 at Padua (11.877 degrees E).
The sunset at 15.876 h UT is computed with the methods of Meeus (1998, ch. 15, 25 and 28); the first hour of the
night is one hour later, 16.876 h UT. Local mean time is UT + 11.877 x 4 min = UT + 0.792 h, so the upper scale is
drawn shifted by that amount, the same instant above the same point."""

from phb.figlib import figure

SUNSET, LON = 15.876, 11.877
SHIFT = LON * 4 / 60
FIRST = SUNSET + 1
assert round(SHIFT, 2) == 0.79 and round(FIRST + SHIFT, 3) == 17.668

ALT = ("Two horizontal time scales one above the other. The lower one is labelled UT and runs from 15 to 19 hours. The "
       "upper one is labelled local mean time at Padua and runs from 15.8 to 19.8 hours, shifted by 0.79 hour. A "
       "hollow mark on the UT scale at 15.876 hours is labelled sunset. An accent mark at 16.876 hours UT is labelled "
       "first hour of the night, with a vertical line up to the upper scale. A bracket between the two marks is "
       "labelled 1 hour.")

UP = 1.3


@figure("f7-02-exr-sunset", size=(4.25, 1.9), aspect="auto", alt=ALT)
def exr_sunset(c):
    c.view(14.2, 19.4, -1.25, 2.0)
    c.segment((15, 0), (19, 0), color="ink", width=0.6)
    c.segment((15, UP), (19, UP), color="ink", width=0.6)
    for h in range(15, 20):
        c.tick((h, 0), direction=(0, 1))
        c.label((h, 0), str(h), pos="below", gap=2, tick=True)
    for h in range(16, 20):
        c.tick((h - SHIFT, UP), direction=(0, 1))
        c.label((h - SHIFT, UP), str(h), pos="above", gap=2, tick=True)
    c.text((15, 0), "UT (h)", pos="left", gap=4)
    c.text((15, UP + 0.45), "local mean time at Padua (h)", pos="above right", gap=1)
    c.segment((FIRST, 0), (FIRST, UP), color="accent", width=0.8)
    c.point((SUNSET, 0), hollow=True, r=2.4)
    c.text((SUNSET, 0), "sunset", pos="above left", gap=3)
    c.point((FIRST, 0), color="accent", r=2.4)
    c.text((FIRST, UP / 2), "first hour of the night", pos="right", gap=3, color="accent")
    c.brace((FIRST, -0.55), (SUNSET, -0.55), label="1 hour", math=False)

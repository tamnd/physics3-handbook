"""T1, Chapter 3, fig:hwk-history. Joule's values of the mechanical equivalent of heat, 1843 to 1878.

Each value is in foot-pounds per pound of water per degree Fahrenheit, as Joule gave it, and the figure shows it in
J/(kg K): 1 ft-lb per lb per degree F is 1.3558 J / 0.45359 kg / (5/9 K) = 5.3803 J/(kg K). The sources:
1843, 838 from a coil turned between magnets and 770 from water forced through narrow tubes (joule1843, pp. 441
and 442); 1845, 890 from the first paddle wheel and 795 from the cooling of air as it expands (joule1845); 1847,
781.5 from the paddle wheel in water (joule1847, and joule1850, p. 64); 1850, 772.692 (joule1850); 1878, 772.55
(joule1878). The paddle-wheel values are dots in the accent colour, the others are open dots. The dashed line is
the modern value, 4186 J/(kg K), which is 778.0 in Joule's units.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

UNIT = 1.3558179483 / 0.45359237 * 1.8
MODERN = 4186
DATA = [(1843, 838, False, "magneto-electric", "right"), (1843, 770, False, "tubes", "below"),
        (1845, 890, True, "", ""), (1845, 795, False, "air", "right"), (1847, 781.5, True, "", ""),
        (1850, 772.692, True, "", ""), (1878, 772.55, True, "", "")]
assert round(UNIT, 4) == 5.3803 and round(MODERN / UNIT, 1) == 778.0
assert round(772.692 * UNIT) == 4157 and round(890 * UNIT) == 4788 and round(838 * UNIT) == 4509

ALT = ("A graph of Joule's values of the mechanical equivalent of heat, in joules per kilogram per kelvin, from 4000 "
       "to 4900, against the year, from 1840 to 1880. In 1843 open dots mark 4509 from a coil turned between magnets "
       "and 4143 from water forced through tubes. In 1845 a filled dot marks 4788 from the first paddle wheel and an "
       "open dot 4277 from air. Filled dots for the paddle wheel follow at 4205 in 1847, 4157 in 1850 and 4157 in 1878. "
       "A dashed line marks the modern value, 4186.")


@figure("t1-03-history", size=(WIDE, 2.4), alt=ALT)
def history(c):
    f = ph.Frame(c, (1840, 1880), (4000, 4900), box=(0, 0, 3.4, 2.0))
    f.axes("", "W/(m\\,\\Delta T)", "", "J/(kg\\,K)", xticks=[1840, 1850, 1860, 1870, 1880],
           yticks=[4000, 4200, 4400, 4600, 4800], over=0.15)
    c.path([f(1840, MODERN), f(1880, MODERN)], color="muted", width=style.VECTOR, dash="dashed")
    c.text(f(1866, MODERN), "modern value", pos="above", gap=3)
    for year, v, paddle, name, pos in DATA:
        if paddle:
            f.point(year, v * UNIT, color="accent", r=2.4)
        else:
            f.point(year, v * UNIT, color="ink", hollow=True, r=2.4)
        if name:
            # the label of the tubes sits right of its dot, clear of the axis
            at = f(year, v * UNIT) + ((0.12, 0) if name == "tubes" else (0, 0))
            c.text(at, name, pos=pos, gap=4)
    c.text(f(1845, 890 * UNIT), "paddle wheel", pos="right", gap=4, color="accent")
    c.text(f(1860, 4000) + (0, -0.24), "year", pos="below", gap=0)

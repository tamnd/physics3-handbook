"""M1, Chapter 10, fig:pisa-margin and lab:leaning-tower. The reduction of the tilt of the Tower of Pisa since 1993, in
arc seconds to the north, from the values that Burland, Jamiolkowski and Viggiani 2009 print (refs/burland2009.yaml).
The values are those of the data set data/M1/pisa-tower (extract/rotation.csv and extract/works.csv), copied here:
year, reduction, uncertainty. The works are shaded. The dashed line is the trend of 1990, a growth of the tilt of
6 arc seconds a year, drawn forward from the middle of 1993."""

from _m1_10 import Frame

from phb.figlib import FULL, figure, style, tint

ROTATION = [(1993.50, 0, 0), (1994.00, 60, 10), (2002.50, 1880, 10), (2008.70, 1948, 5)]
WORKS = [(1993.50, 1994.00, "lead"), (1999.11, 1999.42, ""), (2000.14, 2001.43, "soil removed"),
         (2002.25, 2002.42, "")]
RATE = 6.0    # arc seconds a year, the growth of the tilt in 1990
assert abs(ROTATION[-1][1] / 3600 - 0.541) < 1e-3 and round(ROTATION[-1][1] / 3600 / 5.5, 2) == 0.1
assert abs(ROTATION[-1][1] / RATE - 324.7) < 0.1

ALT = ("A graph of the reduction of the tilt of the Tower of Pisa toward the north, in arc seconds from -400 to "
       "2200, against the year from 1990 to 2010. Shaded bands mark the works: a narrow band in 1993 for the lead, a "
       "narrow band in 1999 for the first stage of soil removal, a wide band from 2000 to 2001 for the full soil "
       "removal, and a narrow band in 2002 for the drainage. Dots with small error bars are at 0 in mid 1993, 60 at "
       "the start of 1994, 1880 in mid 2002 and 1948 in 2008. A thin line joins the dots. A dashed line falls slowly "
       "below zero from 1993: the trend of 1990, a growth of the tilt of 6 arc seconds a year.")


@figure("m1-10-pisa-margin", size=(FULL, 2.4), alt=ALT)
def margin(c):
    f = Frame(c, (1990, 2010), (-400, 2200), (0.0, 0.0, 5.0, 2.1))
    f.axes(xlabel="\\text{year}", ylabel="\\text{reduction}\\ ('')", xticks=[1990, 1995, 2000, 2005, 2010],
           yticks=[0, 500, 1000, 1500, 2000], xat=-400)
    for a, b, lab in WORKS:
        c.region([f(a, -400), f(b, -400), f(b, 2200), f(a, 2200)], color="accent", k=0.85)
        if lab:
            c.text(f((a + b) / 2, 2200), lab, pos="above", color="mutedtext", size="footnotesize")
    c.curve([f(1990, 0), f(2010, 0)], color="muted", width=style.CONSTR)
    c.curve([f(x, y) for x, y, _ in ROTATION], color="ink", width=style.CTRL)
    for x, y, s in ROTATION:
        f.errbar(x, y, sy=s)
        f.point(x, y, color="ink", r=2.2)
    c.curve([f(1993.5, 0), f(2010, -RATE * (2010 - 1993.5))], color="accent", dash="dashed")
    c.text(f(2006.5, -110), "trend of 1990", pos="below", color="accent")
    c.label(f(2008.7, 1948), "1948''", pos="above left")

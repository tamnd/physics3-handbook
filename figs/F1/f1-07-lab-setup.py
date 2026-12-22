"""F1, Chapter 7, fig:scl-lab-setup. The set-up of lab:scl-singing-ruler, from the side: a steel ruler flat on a
table, a heavy book on it with its edge at the edge of the table, the free length L over the edge, the free end in
its two extreme positions (dashed), and a phone on the table that records the sound. Not to scale.
"""

from phb.figlib import WIDE, figure, tint

YT, EDGE, END = 1.2, 2.6, 3.8              # the top of the table, its edge and the free end of the ruler
T = 0.04                                    # the thickness of the ruler on the page


def bend(x, a):
    """The ruler beyond the edge, bent by a at its free end (the shape of a load at the end)."""
    s = (x - EDGE) / (END - EDGE)
    return YT + T / 2 + a * s * s * (3 - s) / 2


ALT = ("A side view of a table with a ruler lying flat on it. A book lies on the ruler, with its right edge at the "
       "edge of the table, and part of the ruler sticks out past the edge. A double arrow over that part is marked "
       "L. Two dashed lines show the free end bent up and bent down. A phone lies on the table at the left.")


@figure("f1-07-lab-setup", size=(WIDE, 2.3), alt=ALT)
def lab_setup(c):
    c.path([(0.05, YT), (EDGE, YT), (EDGE, YT - 0.15), (0.05, YT - 0.15)], color="ink", width=0.8,
           fill=tint("ink", 0.85))
    c.path([(EDGE - 0.25, YT - 0.15), (EDGE - 0.25, 0.1), (EDGE - 0.15, 0.1), (EDGE - 0.15, YT - 0.15)],
           color="ink", width=0.8, closed=True, fill=tint("ink", 0.85))
    c.text((1.2, YT - 0.15), "table", pos="below", gap=4)
    c.path([(0.7, YT), (END, YT), (END, YT + T), (0.7, YT + T)], color="ink", width=0.6, closed=True,
           fill=tint("accent", 0.5))
    c.text((0.95, YT + T), "ruler", pos="above", gap=3)
    c.path([(1.35, YT + T), (EDGE, YT + T), (EDGE, YT + T + 0.4), (1.35, YT + T + 0.4)], color="ink", width=0.8,
           closed=True, fill=tint("ink", 0.9))
    c.text(((1.35 + EDGE) / 2, YT + T + 0.2), "book", pos="center")
    n = 30
    for a in (0.22, -0.22):
        c.path([(EDGE + (END - EDGE) * k / n, bend(EDGE + (END - EDGE) * k / n, a)) for k in range(n + 1)],
               color="accent", width=0.8, dash="dashed")
    c.arrow((EDGE, YT + 0.42), (END, YT + 0.42), both=True, width=0.5)
    c.label(((EDGE + END) / 2, YT + 0.42), "L", pos="above", gap=2)
    c.path([(0.1, YT), (0.55, YT), (0.55, YT + 0.07), (0.1, YT + 0.07)], color="ink", width=0.7, closed=True,
           fill="white")
    c.text((0.32, YT + 0.07), "phone", pos="above", gap=3)

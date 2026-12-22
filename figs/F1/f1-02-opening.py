"""F1, Chapter 2, fig:oom-opening. The ladder of lengths from the proton to the observable universe on one log axis,
with a small picture of each thing: a proton, an atom, a cell, a person (the reader, in the accent), the Earth, the
Sun, the Milky Way and the observable universe. The pictures are not to scale; the dots on the axis are.
"""

import math

from phb.figlib import FULL, figure, style, tint

from _f1_02 import LENGTHS, ladder

LO, HI, DEC = -15, 27, 0.112
ROWS = (0.42, 0.95)
ROW = {"Sun": 1, "observable universe": 1}
assert [round(math.log10(v)) for _, v in LENGTHS] == [-15, -10, -5, 0, 7, 9, 21, 27]

ALT = ("A horizontal log axis of lengths in metres, with a tick at each power of ten and the numbers 10 to the minus "
       "15, minus 10, minus 5, 0, 5, 10, 15, 20 and 25 below it. Eight dots on the axis carry stems up to small "
       "pictures with names: a proton of three dots near 10 to the minus 15, an atom with an orbit near 10 to the "
       "minus 10, a cell with a nucleus near 10 to the minus 5, a person in the accent colour near 1, the Earth near "
       "10 to the 7, the Sun with rays near 10 to the 9, on a higher stem, a spiral galaxy marked Milky Way near 10 "
       "to the 21, and a dotted circle marked observable universe near 10 to the 27, on a higher stem.")


def icon(c, name, p, s=0.085):
    x, y = p
    if name == "proton":
        c.circle(p, s, color="ink", width=0.6)
        for a in (90, 210, 330):
            c.point((x + 0.45 * s * math.cos(math.radians(a)), y + 0.45 * s * math.sin(math.radians(a))), r=1.1)
    elif name == "atom":
        c.point(p, r=1.3)
        for a in (0, 60, 120):
            t = math.radians(a)
            pts = [(x + s * math.cos(u) * math.cos(t) - 0.4 * s * math.sin(u) * math.sin(t),
                    y + s * math.cos(u) * math.sin(t) + 0.4 * s * math.sin(u) * math.cos(t))
                   for u in [i * 2 * math.pi / 48 for i in range(49)]]
            c.path(pts, color="ink", width=0.4)
    elif name == "cell":
        c.circle(p, s, color="ink", width=0.6, fill=tint("ink", 0.92))
        c.circle((x + 0.25 * s, y + 0.15 * s), 0.35 * s, color="ink", width=0.5, fill=tint("ink", 0.7))
    elif name == "person":
        h = 2.6 * s
        y0 = y - h / 2
        c.circle((x, y0 + 0.88 * h), 0.12 * h, color="accent", width=0.7)
        c.path([(x, y0 + 0.76 * h), (x, y0 + 0.4 * h)], color="accent", width=0.8)
        c.path([(x - 0.18 * h, y0), (x, y0 + 0.4 * h), (x + 0.18 * h, y0)], color="accent", width=0.8)
        c.path([(x - 0.22 * h, y0 + 0.5 * h), (x, y0 + 0.68 * h), (x + 0.22 * h, y0 + 0.5 * h)], color="accent",
               width=0.8)
    elif name == "Earth":
        c.circle(p, s, color="ink", width=0.6, fill=tint("ink", 0.85))
        c.path([(x - s, y), (x + s, y)], color="ink", width=0.3)
        c.arc(p, s, -60, 60, color="ink", width=0.3)
    elif name == "Sun":
        c.circle(p, s, color="accent", width=0.6, fill=tint("accent", 0.6))
        for a in range(0, 360, 45):
            t = math.radians(a)
            c.path([(x + 1.25 * s * math.cos(t), y + 1.25 * s * math.sin(t)),
                    (x + 1.6 * s * math.cos(t), y + 1.6 * s * math.sin(t))], color="accent", width=0.5)
    elif name == "Milky Way":
        for k in (0, math.pi):
            pts = [(x + 0.12 * s * math.exp(0.33 * u) * math.cos(u + k), y + 0.06 * s * math.exp(0.33 * u)
                    * math.sin(u + k)) for u in [i * 0.1 for i in range(64)]]
            c.path(pts, color="ink", width=0.5)
        c.point(p, r=1.2)
    else:
        c.circle(p, s, color="ink", width=0.6, dash="dotted")
        for a in (20, 100, 160, 250, 310):
            t = math.radians(a)
            c.point((x + 0.55 * s * math.cos(t), y + 0.55 * s * math.sin(t)), r=0.7, color="muted")


@figure("f1-02-opening", size=(FULL, 1.7), alt=ALT)
def opening(c):
    items = [(v, "", ROW.get(n, 0), "accent" if n == "person" else None) for n, v in LENGTHS]
    x = ladder(c, LO, HI, DEC, 5, items, unit="m", rows=ROWS, numbers=range(-15, 26, 5))
    for n, v in LENGTHS:
        h = ROWS[ROW.get(n, 0)]
        icon(c, n, (x(v), h + 0.12))
        c.text((x(v), h + 0.27), "you" if n == "person" else n, pos="above", gap=1.5,
               color="accent" if n == "person" else "ink")

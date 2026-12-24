"""T1, Chapter 14, fig:stt-einstein-ten. The ten ways in which three oscillators share three quanta.

Each box is one microstate with its three oscillators as columns, and below it the same state as a row of three dots
and two bars, as in der:stt-einstein. Asserted: there are ten, the multiplicity of eq:stt-einstein.
"""

from _t1_14 import solid

from phb.figlib import WIDE, figure, style, tint

STATES = [(a, b, 3 - a - b) for a in range(3, -1, -1) for b in range(3 - a, -1, -1)]
assert len(STATES) == solid(3, 3) == 10

ALT = ("Ten boxes in two rows. Each box has three columns for three oscillators, and three dots stand in them, one "
       "on top of another. The numbers of dots are 300, 210, 201, 120, 111, 102, 030, 021, 012 and 003. Below each "
       "box the same state is a line of three dots with two bars between the oscillators.")


@figure("t1-14-einstein-ten", size=(WIDE, 2.9), alt=ALT)
def einstein_ten(c):
    for i, s in enumerate(STATES):
        x, y = 1.55 * (i % 5), -1.85 * (i // 5)
        c.polygon([(x, y), (x + 1.2, y), (x + 1.2, y + 0.98), (x, y + 0.98)], fill=tint("muted", 0.92), color="muted",
                  width=style.CONSTR)
        for k, q in enumerate(s):
            u = x + 0.2 + 0.4 * k
            c.path([(u - 0.14, y + 0.08), (u + 0.14, y + 0.08)], color="ink", width=style.VECTOR)
            for j in range(q):
                c.circle((u, y + 0.23 + 0.26 * j), 0.1, fill="series2", color="series2", width=style.CONSTR)
        signs = "|".join("." * q for q in s)
        for k, z in enumerate(signs):
            u = x + 0.6 + 0.21 * (k - 2)
            if z == ".":
                c.circle((u, y - 0.27), 0.062, fill="series2", color="series2", width=style.CONSTR)
            else:
                c.path([(u, y - 0.4), (u, y - 0.14)], color="ink", width=style.VECTOR)

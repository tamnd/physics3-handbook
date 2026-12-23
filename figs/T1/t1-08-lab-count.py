"""T1, Chapter 8, fig:ent-lab-count. The entropy count of the run with 99 g of ice, from the readings of fig:ent-lab-curves.

At each reading the heat balance gives the mass that has melted. The ice and its water gain m L/273.15 + m c ln(T/273.15),
the warm water and the flask lose 1285.8 ln(309.90/T). At the end +131.3 and -121.5 J/K, sum +9.8 J/K. Asserted in
_t1_08_lab; here: the sum never falls, and at one minute it has passed half of its last value.
"""

from _t1_08_lab import CURVE, DOWN, UP, count

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LOW = min(range(len(CURVE)), key=lambda i: CURVE[i][1])
PTS = [(t / 60, *count(temp)) for t, temp in CURVE[:LOW + 1]]
SUM = [u + d for _, u, d in PTS]
assert all(q >= p - 1e-9 for p, q in zip(SUM, SUM[1:])) and SUM[60] > 0.6 * SUM[-1] and abs(SUM[-1] - (UP + DOWN)) < 0.3

ALT = ("A graph of the entropy, from minus 150 to 150 joules per kelvin, against the time, from 0 to 7 minutes. The curve of "
       "the ice and its water rises fast to 93 in the first minute and flattens at 131. The curve of the warm water "
       "and the flask falls in the same way to minus 121. A thick curve near zero is their sum. It rises to 8 in the "
       "first minute and ends at 10.")


@figure("t1-08-lab-count", size=(WIDE, 2.9), alt=ALT)
def lab_count(c):
    f = ph.Frame(c, (0, 7), (-150, 150), box=(0, 0, 3.2, 2.3))
    f.axes("t", r"\Delta S", "min", "J/K", xticks=range(0, 8), yticks=range(-150, 151, 50), grid=True, over=0.15)
    for k, col, w in ((1, "ink", style.VECTOR), (2, "muted", style.VECTOR)):
        c.path([f(p[0], p[k]) for p in PTS[::3]], color=col, width=w)
    c.path([f(p[0], s) for p, s in list(zip(PTS, SUM))[::3]], color="accent", width=1.8)
    c.text(f(3.6, 97), "ice and its water", pos="below", gap=4, size="small")
    c.text(f(3.6, -97), "warm water and flask", pos="above", gap=4, size="small")
    c.text(f(3.6, 10), "sum", pos="above", gap=4, size="small", color="accent")

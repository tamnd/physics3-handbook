"""T1, Chapter 8, fig:ent-three-engines. Heat over temperature for three engines between two reservoirs.

(a) The Carnot cycle of fig:eng-carnot-pv: 277.26 J at 500 K and 166.36 J at 300 K, 0.555 J/K each. (b) A coal
station of efficiency 0.34 between 820 K and 290 K, for each 1000 J: 1.22 and 2.28 J/K. (c) The claim of an inventor,
1000 J at 400 K and 600 J at 300 K: 2.50 and 2.00 J/K. The three panels have one scale. Asserted: the six quotients,
and that the claimed efficiency 0.40 is above the limit 0.25.
"""

from _t1_08 import PALE, SOFT, rect

from phb.figlib import FULL, figure, style

CASES = {"carnot": (277.26 / 500, 166.36 / 300), "coal": (1000 / 820, 660 / 290), "claim": (1000 / 400, 600 / 300)}
assert [tuple(round(x, 2) for x in v) for v in CASES.values()] == [(0.55, 0.55), (1.22, 2.28), (2.5, 2.0)]
assert 1 - 600 / 1000 > 1 - 300 / 400

ALT = ("Three pairs of upright bars on one scale, in joules per kelvin. In each pair the left bar is the heat in over "
       "the temperature of the hot reservoir, and the right bar the heat out over the temperature of the cold one. "
       "(a) A Carnot cycle: 0.55 and 0.55, equal. (b) A coal station: 1.22 in and 2.28 out. (c) The claim of an "
       "inventor: 2.50 in and 2.00 out.")
K, B, TOP = 0.52, 0.42, 2.9        # inches for 1 J/K, the width of a bar, the top of the axis in J/K


def panel(c, pair):
    c.path([(0, 0), (0, K * TOP)], color="ink", width=style.AXIS)
    for k in range(3):
        c.path([(-0.05, K * k), (0, K * k)], color="ink", width=style.AXIS)
        c.label((-0.05, K * k), str(k), pos="left", size="footnotesize", gap=2)
    c.label((-0.05, K * TOP), r"\mathrm{J/K}", pos="left", size="footnotesize", gap=2)
    for i, (v, name) in enumerate(zip(pair, ("in", "out"))):
        x = 0.15 + 0.56 * i
        rect(c, x, 0, x + B, K * v, (PALE, SOFT)[i])
        c.label((x + B / 2, K * v), f"{v + 1e-9:.2f}" if v > 0.6 else "0.55", pos="above", size="footnotesize", gap=2)
        c.text((x + B / 2, 0), name, pos="below", size="footnotesize", gap=3)
    c.path([(0, 0), (1.25, 0)], color="ink", width=style.AXIS)


@figure("t1-08-three-engines", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def three_engines(a, b, c):
    for p, k, cap in ((a, "carnot", "Carnot cycle"), (b, "coal", "coal station"), (c, "claim", "inventor")):
        panel(p, CASES[k])
        p.caption = cap

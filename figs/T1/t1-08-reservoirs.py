"""T1, Chapter 8, fig:ent-reservoirs. The machine of the proof of Clausius's inequality.

One large reservoir at T_0 feeds three small Carnot engines C. Each gives the heat Q_i to a body at T_i, and the
system S takes the same Q_i from that body in its cycle. Each engine and the system give out work. The heat that an
engine takes from the reservoir is T_0 Q_i/T_i. A drawing. Asserted: with T_0 = 600 K and bodies at 500, 400 and
300 K, engines that give 100 J each take 120, 150 and 200 J, so the work of each is positive.
"""

from _t1_08 import GREY, PALE, SOFT, rect

from phb.figlib import WIDE, figure, style

TAKEN = [600 * 100 / t for t in (500, 400, 300)]
assert [round(q) for q in TAKEN] == [120, 150, 200] and all(q > 100 for q in TAKEN)

ALT = ("A long box at the top is a large reservoir at the temperature T zero. Below it stand three small circles C, "
       "each a Carnot engine, and under each circle a small box, a body at the temperature T one, T two or T three. "
       "Arrows of heat run down from the reservoir into each engine, from each engine into its body, and from each "
       "body into one long box at the bottom, the system S. The heat into a body and the heat out of it have the "
       "same name, Q one, Q two or Q three. A short arrow to the right of each engine and of the system is its work.")

XS = (0.0, 1.35, 2.7)


@figure("t1-08-reservoirs", size=(WIDE, 3.2), alt=ALT)
def reservoirs(c):
    rect(c, -0.5, 2.75, 3.2, 3.1, GREY, width=style.VECTOR)
    c.text((-0.4, 2.925), "large reservoir", pos="right", gap=0)
    c.label((3.1, 2.925), r"T_0", pos="left", gap=0)
    for i, x in enumerate(XS, 1):
        c.arrow((x, 2.75), (x, 2.42), color="ink", width=style.VECTOR)
        c.label((x, 2.58), rf"Q_{{0{i}}}", pos="left", gap=3, size="footnotesize")
        c.circle((x, 2.2), 0.2, color="ink", width=style.VECTOR, fill="white")
        c.text((x, 2.2), "C", pos="center")
        c.arrow((x + 0.2, 2.2), (x + 0.5, 2.2), color="muted", width=style.VECTOR)
        c.arrow((x, 2.0), (x, 1.62), color="ink", width=style.VECTOR)
        c.label((x, 1.82), rf"Q_{i}", pos="left", gap=3, size="footnotesize")
        rect(c, x - 0.32, 1.28, x + 0.32, 1.6, PALE, width=style.VECTOR)
        c.label((x, 1.44), rf"T_{i}", pos="center")
        c.arrow((x, 1.28), (x, 0.92), color="ink", width=style.VECTOR)
        c.label((x, 1.1), rf"Q_{i}", pos="left", gap=3, size="footnotesize")
    c.rounded_rect(-0.5, 0.5, 3.2, 0.9, 0.08, fill=SOFT, color="ink", width=style.VECTOR)
    c.text((1.35, 0.7), "system S", pos="center")
    c.arrow((3.2, 0.7), (3.55, 0.7), color="muted", width=style.VECTOR)
    c.text((3.24, 2.2), "work", pos="right", gap=0, size="footnotesize")
    c.text((3.59, 0.7), "work", pos="right", gap=0, size="footnotesize")

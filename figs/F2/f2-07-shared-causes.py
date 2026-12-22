"""F2, Chapter 7, fig:cov-shared-causes. Five causes of a shared error (sec:cov-shared-error).

Five panels of the same plan: a box for the shared source at the top, two boxes for the inputs below, and an arrow from
the source to each input. (a) One tape for L_1 and L_2. (b) One reference mass for m_1 and m_2. (c) One room
temperature for two steel rules. (d) One zero reading z subtracted from two readings. (e) One bath for the
thermometers A and B. No numbers.
"""

from phb.figlib import FULL, figure, style, tint

PANELS = (
    (r"\text{tape}", "L_1", "L_2", "one tape"),
    (r"\text{reference mass}", "m_1", "m_2", "one reference"),
    (r"\text{room temperature}", r"\text{rule 1}", r"\text{rule 2}", "one room"),
    (r"\text{zero reading } z", "x_1 - z", "x_2 - z", "one zero"),
    (r"\text{bath}", "A", "B", "one bath"),
)

ALT = ("Five small diagrams in two rows, each a box at the top joined by two arrows to two boxes below. (a) tape, "
       "with arrows to L 1 and L 2. (b) reference mass, with arrows to m 1 and m 2. (c) room temperature, with "
       "arrows to rule 1 and rule 2. (d) zero reading z, with arrows to x 1 minus z and x 2 minus z. (e) bath, with "
       "arrows to A and B.")


def cause(c, top, left, right, caption):
    c.rounded_rect(-1.05, 1.0, 1.05, 1.42, 0.06, color="accent", width=style.VECTOR, fill=tint("accent", 0.85))
    c.label((0, 1.21), top, pos="center", gap=0)
    for x, name in ((-0.72, left), (0.72, right)):
        c.rounded_rect(x - 0.55, 0, x + 0.55, 0.42, 0.06, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
        c.label((x, 0.21), name, pos="center", gap=0)
        c.arrow((x * 0.45, 1.0), (x, 0.42), color="accent", width=style.VECTOR)
    c.caption = caption


@figure("f2-07-shared-causes", size=(FULL, 2.6), panels=5, cols=3, alt=ALT)
def shared_causes(*cs):
    for c, p in zip(cs, PANELS):
        cause(c, *p)

"""Q2, Chapter 4, fig:qho-why-equal. The lowest levels and the free widths at their heights in a box, in the
oscillator and in the potential |x|. Energies in units of the lowest level of the box, of hbar omega and of the unit
of eq:sst-units.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SLOPE = [1.018793, 2.338107, 3.248198, 4.087949]                     # zeros of Ai' and Ai
WELLS = [("a box", lambda x: 0.0, 1.0, [1, 4, 9, 16], 18.5),
         ("the spring", lambda x: x * x / 2, 3.1, [0.5, 1.5, 2.5, 3.5], 4.4),
         ("a slope", abs, 5.0, SLOPE, 4.9)]
assert [f"{b - a:.2f}" for a, b in zip(SLOPE, SLOPE[1:])] == ["1.32", "0.91", "0.84"]
ALT = ("Three potentials with four levels each, drawn as lines between the walls. Panel a, a box: all lines have the "
       "same length, and the gaps grow as 3, 5, 7. Panel b, the parabola: the lines grow longer upwards, and the "
       "gaps are equal. Panel c, a valley with two straight slopes: the lines grow longer faster, and the gaps "
       "shrink.")


@figure("q2-04-why-equal", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def why_equal(*panels):
    for c, (name, u, half, levels, top) in zip(panels, WELLS):
        g = ph.Frame(c, (-half, half), (0, top), box=(0, 0, 2.7, 3.4))
        if name == "a box":
            c.path([g(-1, top), g(-1, 0), g(1, 0), g(1, top)], color="ink", width=style.VECTOR)
        else:
            xs = [-half + half * i / 100 for i in range(201)]
            c.path([g(x, u(x)) for x in xs if u(x) <= top], color="ink", width=style.VECTOR)
        for e in levels:
            w = {"a box": 1.0, "the spring": (2 * e) ** 0.5, "a slope": e}[name]
            c.segment(g(-w, e), g(w, e), color="accent", width=style.VECTOR)
        c.caption = name

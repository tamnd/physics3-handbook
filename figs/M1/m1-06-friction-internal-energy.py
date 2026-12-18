"""M1, Chapter 6, fig:friction-internal-energy. (a) A block slides to the right on a rough floor and stops after the
distance s. The kinetic friction F_f,k of the floor on the block points back; the block pushes the floor forward with
the equal and opposite force. (b) Energy bars before and after: K of the block becomes the internal energy of the
block and the floor together; the dashed line marks a split that mechanics cannot find."""

from _m1_06 import bars, box, ground

from phb.figlib import FULL, figure, style, tint

ALT = ("(a) A block on a hatched rough floor, drawn at its start with a velocity arrow to the right and, dashed, at "
       "the place where it stops, a distance s further on. At the contact an arrow F_f,k on the block points left, and "
       "an equal arrow on the floor points right. (b) Two groups of energy bars. Before: a tall bar K and an empty "
       "place for the internal energy. After: no K, and a bar of internal energy of the same height, split by a "
       "dashed line into a part for the block and a part for the floor, with a question mark.")


@figure("m1-06-friction-internal-energy", size=(FULL, 2.0), alt=ALT)
def friction(c):
    ground(c, -0.2, 5.6, 0.0)
    for x in [0.0 + 0.12 * i for i in range(46)]:
        c.segment((x, 0.0), (x + 0.06, 0.05), color="muted", width=style.CONSTR)
    box(c, 0.9, 0.0, 0.9, 0.6, label=r"m")
    c.polygon([(3.95, 0.0), (4.85, 0.0), (4.85, 0.6), (3.95, 0.6)], fill=None, color="muted", width=style.VECTOR,
              dash="dashed")
    c.arrow((0.6, 0.85), (1.5, 0.85), color="ink", width=style.CURVE, label=r"\mathbf{v}", pos="right")
    c.arrow((0.6, 0.08), (-0.15, 0.08), color="accent", width=style.CURVE, label=r"\mathbf{F}_{f,k}", pos="above left")
    c.arrow((1.2, -0.08), (1.95, -0.08), color="accent", width=style.CURVE, label=r"-\mathbf{F}_{f,k}", pos="below right")
    c.brace((4.4, 1.35), (0.9, 1.35), label=r"s")
    c.text((-0.2, 2.2), "(a)", pos="right")
    s = 1.5
    bars(c, 6.3, 0.0, [1.0, 0.0], ["accent", "muted"], ["K", r"E_\text{int}"], s, w=0.42, gap=0.2)
    bars(c, 8.0, 0.0, [0.0, 1.0], ["accent", "muted"], ["K", r"E_\text{int}"], s, w=0.42, gap=0.2)
    c.segment((8.62, 0.62), (9.04, 0.62), color="ink", width=style.CONSTR, dash="dashed")
    c.label((9.04, 0.62), r"?", pos="right", size="footnotesize")
    c.text((6.8, 1.6), "before", pos="above", size="footnotesize")
    c.text((8.5, 1.6), "after", pos="above", size="footnotesize")
    c.segment((6.1, s), (9.2, s), color="muted", width=style.CONSTR, dash="dotted")
    c.text((5.9, 2.2), "(b)", pos="right")

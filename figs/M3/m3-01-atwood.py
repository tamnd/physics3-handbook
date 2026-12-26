"""M3, Chapter 1, fig:cns-atwood. The Atwood machine, two ways. (a) The free-body diagrams of the two masses, with
the tension F_T up and the weights m_1 g and m_2 g down, in the colours of M1 (ph.FORCES). (b) One coordinate: the
height y of mass 1 above a level line, and mass 2 at h - y; the string appears only as that relation. The figure
uses the series colours, so it draws nothing in the accent."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) Two blocks drawn apart, m 1 and m 2. Each has an arrow F T up. Block 1 has a shorter arrow m 1 g down "
       "and block 2 a longer arrow m 2 g down. (b) A pulley hanging from a ceiling with a string over it and a "
       "block at each end. A dashed level line runs below them. Block 1, on the left, is at the height y above the "
       "line, and block 2, on the right, at h minus y.")


@figure("m3-01-atwood", size=(0.85 * FULL, 2.5), panels=2, alt=ALT)
def atwood(a, b):
    for cv in (a, b):
        cv.view(-1.3, 1.3, -0.35, 2.55)
    b1 = ph.block(a, (-0.65, 1.2), 0.45, 0.4, label="m_1")
    b2 = ph.block(a, (0.65, 1.0), 0.5, 0.5, label="m_2")
    ph.force(a, b1.side("top"), (0, 0.6), r"F_\mathrm{T}", pos="right", kind="tension")
    ph.force(a, b1.side("bottom"), (0, -0.5), "m_1 g", pos="right", kind="weight")
    ph.force(a, b2.side("top"), (0, 0.6), r"F_\mathrm{T}", pos="right", kind="tension")
    ph.force(a, b2.side("bottom"), (0, -0.62), "m_2 g", pos="right", kind="weight")
    a.caption = "free-body diagrams"

    ph.ceiling(b, -0.5, 0.5, 2.45)
    ph.pulley(b, (0, 2.05), 0.3, support=(0, 2.45))
    y1, y2 = 1.25, 0.7
    m1 = ph.block(b, (-0.3, y1), 0.36, 0.32, label="m_1")
    m2 = ph.block(b, (0.3, y2), 0.4, 0.4, label="m_2")
    b.segment((-0.3, 2.05), m1.side("top"), color="ink", width=ph.PART)
    b.segment((0.3, 2.05), m2.side("top"), color="ink", width=ph.PART)
    b.segment((-1.2, 0.0), (1.2, 0.0), color="muted", width=style.CTRL, dash="dashed")
    # the heights are measured to the bottom face of each block, a point fixed in the block
    ph.dimension(b, (-0.3, 0.0), m1.side("bottom"), "y", offset=0.55)
    ph.dimension(b, (0.3, 0.0), m2.side("bottom"), "h - y", offset=-0.55)
    b.caption = "one coordinate"

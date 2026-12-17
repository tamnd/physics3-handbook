"""M1, Chapter 5, fig:recoil-gun. A rifle and its bullet before and after the shot: the momenta are equal and
opposite."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import BULLET_M, BULLET_V, RIFLE_M, RIFLE_V

ALT = ("Top: a rifle and its bullet at rest, total momentum zero. Bottom: after the shot the bullet moves right "
       "at 800 m/s and the rifle moves left at 2 m/s. Their momentum arrows have the same length, 8 kg m/s, and "
       "point in opposite directions.")


def rifle(c, x, y, col="series1"):
    c.polygon([(x, y), (x + 1.6, y), (x + 1.6, y + 0.18), (x + 3.4, y + 0.18), (x + 3.4, y + 0.36),
               (x + 0.9, y + 0.36), (x + 0.2, y + 0.62), (x - 0.4, y + 0.62), (x - 0.4, y + 0.1)],
              color=col, fill=tint(col, 0.75))


@figure("m1-05-recoil-gun", size=(WIDE, 2.3), alt=ALT)
def recoil(c):
    p = BULLET_M * BULLET_V
    assert abs(p - RIFLE_M * RIFLE_V) < 1e-12 and abs(p - 8.0) < 1e-12
    rifle(c, 1.0, 2.6)
    c.circle((4.55, 2.87), 0.07, color="series2", fill=tint("series2", 0.4))
    c.text((5.6, 2.9), "before", pos="right", size="footnotesize")
    c.label((6.6, 2.9), "\\mathbf{P} = 0", pos="right")
    c.text((-1.6, 1.4), "after", pos="right", size="footnotesize")
    rifle(c, 0.6, 0.6)
    c.circle((6.6, 0.87), 0.07, color="series2", fill=tint("series2", 0.4))
    k = 0.25  # cm of arrow for 1 kg m/s
    c.arrow((6.75, 0.87), (6.75 + k * p, 0.87), color="series2", width=1.2, label="m_b\\mathbf{v}_b", pos="above")
    c.arrow((0.5, 0.2), (0.5 - k * p, 0.2), color="series1", width=1.2, label="m_r\\mathbf{v}_r", pos="below")

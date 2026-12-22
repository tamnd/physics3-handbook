"""Q1, Chapter 2, fig:fst-nichols-hull. A sketch, not to scale, of the torsion balance of Nichols and Hull
(1901, 1903): a fibre holds a bar with two vanes in a closed glass vessel; light from a lamp falls on one vane, and a
thin beam reflected from a small mirror on the fibre shows the angle of turn on a far scale."""

from phb.figlib import WIDE, figure, style

ALT = ("A sketch of a torsion balance. A thin vertical fibre holds a horizontal bar with a small vane at each end, "
       "inside a closed glass vessel. A small mirror is fixed to the fibre. A beam of light from a lamp on the left "
       "falls on one vane. A second, thin beam reflects from the small mirror onto a scale on the right. The vane "
       "that the light hits moves back, and the balance turns.")

XF = 1.8                         # the fibre
YB = 0.9                         # the bar
YM = 1.75                        # the small mirror


@figure("q1-02-nichols-hull", size=(WIDE, 2.6), alt=ALT)
def nichols_hull(c):
    # the vessel
    c.rounded_rect(0.4, 0.2, 3.2, 2.9, 0.35, color="muted", width=style.VECTOR, fill="#F3F8FC")
    c.text((3.2, 0.25), "glass vessel", pos="below left", size="footnotesize", color="muted")
    # the fibre, the bar and the vanes
    c.segment((XF, 2.9), (XF, YB), color="ink", width=0.4)
    c.text((XF + 0.05, 2.55), "fibre", pos="right", size="footnotesize")
    c.segment((0.9, YB), (2.7, YB), color="ink", width=style.CURVE)
    for xv in (0.9, 2.7):
        c.polygon([(xv - 0.14, YB - 0.28), (xv + 0.14, YB - 0.28), (xv + 0.14, YB + 0.28), (xv - 0.14, YB + 0.28)],
                  color="ink", fill="#D1D5DB", width=style.CTRL)
    c.text((0.9, YB - 0.3), "vane", pos="below", size="footnotesize")
    c.arc((XF, YB - 0.42), 0.3, 200, 340, color="series5", width=style.VECTOR, arrow="->")
    c.text((XF, YB - 0.75), "turns", pos="below", size="footnotesize", color="series5")
    # the small mirror
    c.polygon([(XF - 0.13, YM - 0.1), (XF + 0.13, YM - 0.1), (XF + 0.13, YM + 0.1), (XF - 0.13, YM + 0.1)],
              color="ink", fill="#E5E7EB", width=style.CTRL)
    c.text((XF - 0.18, YM), "small mirror", pos="left", size="footnotesize")
    # the lamp and its beam
    c.circle((-1.0, YB), 0.18, color="ink", fill="#FDE68A", width=style.VECTOR)
    c.text((-1.0, YB - 0.22), "lamp", pos="below", size="footnotesize")
    c.polygon([(-0.8, YB - 0.1), (0.76, YB - 0.1), (0.76, YB + 0.1), (-0.8, YB + 0.1)], color=None,
              fill="#FDE68A", width=style.CTRL)
    c.arrow((-0.6, YB), (0.7, YB), color="series2", width=style.VECTOR)
    c.arrow((0.9, YB + 0.38), (1.15, YB + 0.38), color="series5", width=style.VECTOR)
    # the thin beam and the scale
    src = (4.6, YM - 0.5)
    spot = (4.6, YM + 0.5)
    c.path([src, (XF + 0.13, YM)], color="series1", width=0.4, arrow="->")
    c.path([(XF + 0.13, YM), spot], color="series1", width=0.4, arrow="->")
    c.segment((4.75, YM - 0.1), (4.75, YM + 1.0), color="ink", width=style.VECTOR)
    for k in range(11):
        yy = YM - 0.05 + 0.1 * k
        c.segment((4.75, yy), (4.85 if k % 5 else 4.95, yy), color="ink", width=style.CTRL)
    c.text((4.8, YM + 1.08), "scale", pos="above", size="footnotesize")

"""T1, Chapter 1, fig:tem-gas-thermometer. A constant-volume gas thermometer, not to scale.

A bulb of gas in a bath; a thin tube from the bulb to the left arm of a mercury manometer, where the mercury touches
a fixed mark; a flexible hose from the foot of the left arm to a reservoir of mercury, the right arm, which moves up
or down (the double arrow) until the mercury touches the mark. The right arm is open to the air. The height h is the
difference of the two mercury levels, so the pressure of the gas is the pressure of the air plus rho g h.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

HG = tint("muted", 0.35)           # the mercury
MARK = 1.6                          # the height of the mark on the left arm
TOP = 2.3                           # the mercury level in the reservoir

ALT = ("A sketch. On the left a round bulb of gas sits in a bath of liquid. A thin tube runs from the bulb up and to "
       "the right into the top of an upright glass tube, where a column of mercury stands up to a fixed mark. A "
       "flexible hose joins the foot of this tube to a second tube, the reservoir, open at the top, whose mercury "
       "stands higher by a height h. A double arrow shows that the reservoir moves up and down.")


@figure("t1-01-gas-thermometer", size=(WIDE, 2.9), alt=ALT)
def gas_thermometer(c):
    # the bath and the bulb
    c.polygon([(0.0, 0.0), (1.4, 0.0), (1.4, 1.1), (0.0, 1.1)], fill=tint("series1", 0.8),
              color=tint("series1", 0.8), width=style.CTRL)
    c.path([(0.0, 1.35), (0.0, 0.0), (1.4, 0.0), (1.4, 1.35)], color="ink", width=style.CURVE)
    c.circle((0.7, 0.5), 0.28, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.text((0.7, 0.5), "gas", size="footnotesize")
    c.text((0.7, 0.0), "bath", pos="below", gap=3, size="footnotesize")
    # the thin tube to the left arm
    c.path([(0.7, 0.78), (0.7, 2.0), (2.3, 2.0), (2.3, MARK)], color="ink", width=style.VECTOR)
    # the left arm: glass with mercury up to the mark
    c.polygon([(2.22, 0.6), (2.38, 0.6), (2.38, MARK), (2.22, MARK)], fill=HG, color="ink", width=style.CTRL)
    c.path([(2.22, MARK), (2.22, 1.95)], color="ink", width=style.CTRL)
    c.path([(2.38, MARK), (2.38, 1.95)], color="ink", width=style.CTRL)
    c.path([(2.12, MARK), (2.48, MARK)], color="series2", width=style.VECTOR)
    c.text((2.12, MARK), "mark", pos="left", gap=3, size="footnotesize", color="series2")
    # the flexible hose
    c.path([(2.3, 0.6), (2.3, 0.3), (3.4, 0.3), (3.4, 1.2)], color="ink", width=style.CURVE)
    c.text((2.85, 0.3), "hose", pos="below", gap=3, size="footnotesize")
    # the reservoir, open at the top
    c.polygon([(3.3, 1.2), (3.5, 1.2), (3.5, TOP), (3.3, TOP)], fill=HG, color="ink", width=style.CTRL)
    c.path([(3.3, TOP), (3.3, 2.7)], color="ink", width=style.CTRL)
    c.path([(3.5, TOP), (3.5, 2.7)], color="ink", width=style.CTRL)
    c.text((3.5, 1.5), "mercury", pos="right", gap=3, size="footnotesize")
    c.text((3.4, 2.7), "air", pos="above", gap=2, size="footnotesize")
    c.arrow((3.85, 1.9), (3.85, 2.6), color="series2", width=style.VECTOR, both=True)
    # the height h between the two levels
    c.path([(2.38, MARK), (3.3, MARK)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (3.05, MARK), (3.05, TOP), "h")

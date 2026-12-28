"""S15, Chapter 7, fig:mom-mass-ratio (sec:mom-elastic, eq:mom-elastic-1, eq:mom-elastic-2). The velocities after an
elastic collision with cart 2 at rest, as fractions of v_1, against the share f = m_1 / (m_1 + m_2) of the mass:
v_1'/v_1 = 2f - 1 (ink) and v_2'/v_1 = 2f (accent), from f = 0 (a light cart on a much heavier one) to f = 1 (a much
heavier cart on a light one). Dots at f = 1/3 (the carts of section 01), 1/2 (equal carts) and 2/3 (the carts of
ex:mom-elastic-carts).
"""

from _s15_07b import MR_DOTS, ratios

from phb.figlib import figure
from phb.figlib import physics as ph

assert ratios(0.0) == (-1.0, 0.0) and ratios(1.0) == (1.0, 2.0) and ratios(0.5) == (0.0, 1.0)

ALT = ("A graph with the share m 1 over m 1 + m 2 from 0 to 1 across, and numbers from -1 to 2 up. Two straight "
       "lines rise to the right with the same slope. The lower line, v 1 prime over v 1, runs from -1 at the left "
       "end to 1 at the right end and crosses 0 at the middle. The upper line, v 2 prime over v 1, runs from 0 at "
       "the left end to 2 at the right end and passes 1 at the middle. Each line has three dots, at one third, one "
       "half and two thirds.")


@figure("s15-07-mass-ratio", size=(4.4, 2.4), aspect="auto", alt=ALT)
def fig(c):
    f = ph.Frame(c, (0, 1), (-1, 2))
    f.axes(r"m_1/(m_1 + m_2)", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-1, 0, 1, 2], over=(0.06, 0.15))
    f.curve(lambda x: ratios(x)[1], 0, 1, color="accent")
    f.curve(lambda x: ratios(x)[0], 0, 1, color="ink")
    for x in MR_DOTS:
        f.point(x, ratios(x)[1], color="accent", r=2.2)
        f.point(x, ratios(x)[0], color="ink", r=2.2)
    c.label(f(1.0, 2.0), r"v_2'/v_1", pos="right", gap=4, color="accent")
    c.label(f(1.0, 1.0), r"v_1'/v_1", pos="right", gap=4)

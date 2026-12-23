"""S15, Chapter 1, fig:fan-sledge-fbd (sec:fan-pulling-at-an-angle, ex:fan-sledge). (a) A child on a sledge on level
snow (sledge and sitter of _s15_01a.py), pulled by a rope at 30 degrees, with the angle marked against a dotted
horizontal line. (b) The free-body diagram of the sledge and the child as one box, to scale at 0.005 units of the
drawing for each newton (SL_* and sledge(30) of _s15_01b.py): the weight F_g = 245.25 N down from the middle, the
normal force F_N = 185.25 N up from the middle of the bottom, the kinetic friction 18.5 N back from the lower back
corner, and the tension F_T = 120 N at 30 degrees from the middle of the front, with its components F_T cos theta =
103.9 N and F_T sin theta = 60.0 N dashed (parts of _s15_01a.py).
"""

import numpy as np

from _s15_01a import parts, sitter
from _s15_01a import sledge as draw_sledge
from _s15_01b import SL_F, SL_FG, sledge, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = 30.0
FX, FY, FN, FF, NET = sledge(T)
assert (f"{FN:.2f}", f"{FF:.1f}", f"{FX:.1f}", f"{FY:.1f}") == ("185.25", "18.5", "103.9", "60.0")
K = 0.005                      # units of the drawing for each newton
BW, BH = 0.5, 0.2              # the box of the diagram

ALT = ("Two panels. (a) A child sits on a sledge on level snow. A rope runs from the front of the sledge up to the "
       "right, at an angle marked 30 degrees above a dotted horizontal line. (b) A box with five solid arrows and two "
       "dashed ones. From the middle a long arrow points down, marked F g equals 245.3 N. From the middle of the "
       "bottom a shorter arrow points up, marked F N equals 185.3 N. A very short arrow points back from the lower "
       "back corner, marked F f k equals 18.5 N. From the middle of the front an arrow points up to the right, "
       "marked F T equals 120 N. A dashed arrow from the same point goes forward, marked F T cos theta, and another "
       "goes up, marked F T sin theta.")


@figure("s15-01-sledge-fbd", size=(5.1, 2.8), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def sledge_fbd(a, b):
    a.caption = "the sledge"
    ph.ground(a, -0.15, 2.25, 0.0)
    rope = draw_sledge(a, 0.0, 0.0)
    sitter(a, 0.4, 0.19)
    end = rope + 1.1 * unit(T)
    a.path([tuple(rope), tuple(end)], color="ink", width=style.CTRL)
    a.path([tuple(rope), tuple(rope + (0.75, 0.0))], color="muted", width=style.CONSTR, dash="dotted")
    a.angle(tuple(rope), tuple(rope + (0.75, 0.0)), tuple(end), r"30^\circ", r=22)

    b.caption = "its free-body diagram"
    ph.block(b, (0.0, 0.0), BW, BH)
    tip = ph.force(b, (0.0, 0.0), (0.0, -K * SL_FG), kind="weight")
    b.label(tuple(tip), r"F_g = 245.3\,\mathrm{N}", pos="right", gap=3, color="series1")
    bottom = np.array([0.0, -BH / 2])
    tip = ph.force(b, bottom, (0.0, K * FN), kind="normal")
    b.label(tuple(tip), r"F_N = 185.3\,\mathrm{N}", pos="above", gap=2, color="series3")
    corner = np.array([-BW / 2, -BH / 2 + 0.03])
    tip = ph.force(b, corner, (-K * FF, 0.0), kind="friction")
    b.label(tuple(tip), r"F_{f,k} = 18.5\,\mathrm{N}", pos="left", gap=3, color="series2")
    front = np.array([BW / 2, 0.0])
    v = K * SL_F * unit(T)
    t1, t2 = parts(b, front, v, color="series4")
    tip = ph.force(b, front, v, kind="tension")
    b.label(tuple(tip), r"F_T = 120\,\mathrm{N}", pos="right", gap=3, color="series4")
    b.label(tuple(t1), r"F_T\cos\theta", pos="below right", gap=2, color="series4")
    b.label(tuple(t2), r"F_T\sin\theta", pos="above right", gap=1.5, color="series4")

"""S15, Chapter 2, fig:wrk-sledge-fbd (ex:wrk-sledge), drawn as fig:fan-sledge-fbd of Chapter 1. (a) The sledge and
the child (sledge of _s15_01a.py; the sitter of _s15_02b.py, with the head on the neck) on level snow, pulled by a
rope at 30 degrees (SL_T of _s15_02a.py), the angle marked against a dotted horizontal line, and the open arrow of
the displacement, 50 m (SL_D), under the snow. (b) The free-body diagram of the sledge and the child as one box, the
forces to scale at 0.005 units of the drawing for each newton: the weight F_g = 245.25 N down from the middle, the
normal force F_N = 185.25 N up from the middle of the bottom, the kinetic friction 18.525 N back from the lower back
corner, and the tension F_T = 120 N at 30 degrees from the middle of the front (SL_FG, SL_FN, SL_FF, SL_F), with
the angle marked against a dotted line along the displacement; the displacement d = 50 m is an open arrow beside
the weight. No components: the works of ex:wrk-sledge use each whole force and its angle to d.
"""

import numpy as np

from _s15_01a import sledge as draw_sledge
from _s15_02a import SL_D, SL_F, SL_FF, SL_FG, SL_FN, SL_T
from _s15_02b import angle_mark, open_arrow, sitter, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.005                      # units of the drawing for each newton
BW, BH = 0.5, 0.2              # the box of the diagram
assert (f"{SL_FG:.2f}", f"{SL_FN:.2f}", f"{SL_FF:.3f}") == ("245.25", "185.25", "18.525")

ALT = ("Two panels. (a) A child sits on a sledge on level snow. A rope runs from the front of the sledge up to the "
       "right, at an angle marked 30 degrees above a dotted horizontal line. Under the snow an open arrow points to "
       "the right, marked 50 m. (b) A box with four solid arrows. From the middle a long arrow points down, marked "
       "F g equals 245.25 N. From the middle of the bottom a shorter arrow points up, marked F N equals 185.25 N. A "
       "very short arrow points back from the lower back corner, marked F f k equals 18.525 N. From the middle of the "
       "front an arrow points up to the right, marked F T equals 120 N, at an angle marked 30 degrees above a dotted "
       "horizontal line. Right of the downward arrow an open arrow points to the right, marked d equals 50 m.")


@figure("s15-02-sledge-fbd", size=(5.1, 2.8), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def sledge_fbd(a, b):
    a.caption = "the sledge"
    ph.ground(a, -0.15, 2.25, 0.0)
    rope = draw_sledge(a, 0.0, 0.0)
    sitter(a, 0.4, 0.19)
    end = rope + 1.1 * unit(SL_T)
    a.path([tuple(rope), tuple(end)], color="ink", width=style.CTRL)
    ref = rope + (0.8, 0.0)
    a.path([tuple(rope), tuple(ref)], color="muted", width=style.CONSTR, dash="dotted")
    angle_mark(a, rope, ref, end, rf"{SL_T:.0f}^\circ", r=20, at=0.52)
    open_arrow(a, (0.0, -0.3), (1.6, -0.3), w=0.035, head=0.13)
    a.label((0.8, -0.34), rf"{SL_D:.0f}\,\mathrm{{m}}", pos="below", gap=2)

    b.caption = "its free-body diagram"
    ph.block(b, (0.0, 0.0), BW, BH)
    tip = ph.force(b, (0.0, 0.0), (0.0, -K * SL_FG), kind="weight")
    b.label(tuple(tip), rf"F_g = {SL_FG:.2f}\,\mathrm{{N}}", pos="right", gap=3, color="series1")
    tip = ph.force(b, (0.0, -BH / 2), (0.0, K * SL_FN), kind="normal")
    b.label(tuple(tip), rf"F_N = {SL_FN:.2f}\,\mathrm{{N}}", pos="above", gap=2, color="series3")
    tip = ph.force(b, (-BW / 2, -BH / 2 + 0.03), (-K * SL_FF, 0.0), kind="friction")
    b.label(tuple(tip), rf"F_{{f,k}} = {SL_FF:.3f}\,\mathrm{{N}}", pos="left", gap=3, color="series2")
    front = np.array([BW / 2, 0.0])
    tip = ph.force(b, front, K * SL_F * unit(SL_T), kind="tension")
    b.label(tuple(tip), rf"F_T = {SL_F:.0f}\,\mathrm{{N}}", pos="above", gap=2, color="series4")
    ref = front + (0.9, 0.0)
    b.path([tuple(front), tuple(ref)], color="muted", width=style.CONSTR, dash="dotted")
    angle_mark(b, front, ref, tip, rf"{SL_T:.0f}^\circ", r=16, at=0.6)
    open_arrow(b, (0.15, -0.42), (0.85, -0.42), w=0.03, head=0.11)
    b.label((0.5, -0.46), rf"d = {SL_D:.0f}\,\mathrm{{m}}", pos="below", gap=2)

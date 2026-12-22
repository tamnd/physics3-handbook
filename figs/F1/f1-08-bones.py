"""F1, Chapter 8, fig:bio-bones. A leg bone of a small animal and three bones of an animal 10^6 times heavier, all drawn
to one length, so that only the ratio of the diameter to the length shows. The first large bone has the ratio that
the exponents of Alexander et al. (1979) give, M^0.01; the second the ratio of elastic similarity, M^(1/8); the third
the ratio that keeps the stress of standing the same when the lengths grow in proportion, M^(1/6).
"""

from phb.figlib import FULL, figure, tint

from _f1_08 import A_KNOB, BONE_RATIO, R_KNOB, bone_outline

L, D0, YB = 1.3, 0.11, 0.6
BONES = [(0.35, 1.0, "small animal", "ink"), (1.45, BONE_RATIO["measured"], "measured", "accent"),
         (2.75, BONE_RATIO["elastic"], "elastic similarity", "ink"),
         (4.4, BONE_RATIO["stress"], "same stress", "ink")]

ALT = ("Four bones stand side by side, each a shaft with two round knobs at each end, all of the same height. The "
       "first bone, marked small animal, is thin. The second, in the accent and marked measured, is only a little "
       "thicker. The third, marked elastic similarity, is about five times as thick as the first. The fourth, marked "
       "same stress, is about ten times as thick and looks almost round. A bracket over the three right bones "
       "reads one million times the mass.")


@figure("f1-08-bones", size=(FULL, 2.6), alt=ALT)
def bones(c):
    for cx, k, name, col in BONES:
        d = D0 * k
        c.path(bone_outline(cx, YB, L, d), color=col, width=0.8, closed=True, fill=tint(col, 0.85))
        c.text((cx, YB - R_KNOB * d - 0.12), name, pos="below")
    x0 = 1.45 - (A_KNOB + R_KNOB) * D0 * BONE_RATIO["measured"]
    x1 = 4.4 + (A_KNOB + R_KNOB) * D0 * BONE_RATIO["stress"]
    yt = YB + L + R_KNOB * D0 * BONE_RATIO["stress"] + 0.12
    c.path([(x0, yt - 0.06), (x0, yt), (x1, yt), (x1, yt - 0.06)], color="muted", width=0.6)
    c.text(((x0 + x1) / 2, yt), "mass $\\times 10^{6}$", pos="above", gap=3)

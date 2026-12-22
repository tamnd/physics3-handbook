"""S14, Chapter 1, fig:msr-targets. Precision and accuracy as shots at a target whose centre is the true value.

Each panel has six shots. (a) Precise and accurate: close together, around the centre. (b) Precise, not accurate:
close together, away from the centre. (c) Accurate, not precise: spread out, around the centre. (d) Neither. The shots
are fixed points chosen for the picture.
"""

from phb.figlib import FULL, figure, style

TIGHT = [(0.06, 0.04), (-0.05, 0.07), (0.02, -0.07), (-0.07, -0.03), (0.08, -0.02), (0.0, 0.0)]
WIDE_ = [(0.45, 0.2), (-0.38, 0.42), (0.1, -0.5), (-0.5, -0.15), (0.3, -0.35), (-0.05, 0.55)]
PANELS = [("(a)", TIGHT, (0.0, 0.0), ("precise", "accurate")),
          ("(b)", TIGHT, (0.45, 0.4), ("precise", "not accurate")),
          ("(c)", WIDE_, (0.0, 0.0), ("not precise", "accurate")),
          ("(d)", WIDE_, (0.35, 0.3), ("not precise", "not accurate"))]

ALT = ("Four targets with three rings each and six shots on each. (a) The shots are close together at the centre. "
       "(b) The shots are close together, up and to the right of the centre. (c) The shots are spread out around the "
       "centre. (d) The shots are spread out, up and to the right of the centre.")


@figure("s14-01-targets", size=(FULL, 1.9), panels=4, alt=ALT)
def targets(*cs):
    for c, (tag, shots, (dx, dy), (w1, w2)) in zip(cs, PANELS):
        for r in (0.9, 0.6, 0.3):
            c.circle((0, 0), r, color="muted", width=style.CTRL)
        c.point((0, 0), color="ink", r=1.4)
        for x, y in shots:
            c.point((x + dx, y + dy), color="accent", r=2.2)
        c.text((0, -0.95), w1, pos="below")
        c.text((0, -1.3), w2, pos="below")

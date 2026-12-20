"""M1, Chapter 7, fig:tennis-ball-test. The ITF bounce test (refs/itf2024.yaml): drop from 254 cm (100 in) onto
concrete, the bounce must reach 134.62 cm to 147.32 cm (53 to 58 in). e = sqrt(hf/hi): 0.728 to 0.762."""

import math

from _m1_07 import ball, floor

from phb.figlib import FULL, figure, style, tint

HI, LO, HIGH = 254.0, 134.62, 147.32
E_LO, E_HI = math.sqrt(LO / HI), math.sqrt(HIGH / HI)
assert abs(HI - 100 * 2.54) < 1e-9 and abs(LO - 53 * 2.54) < 1e-9 and abs(HIGH - 58 * 2.54) < 1e-9
assert abs(E_LO - 0.728) < 5e-4 and abs(E_HI - 0.762) < 5e-4

ALT = ("A side view of the bounce test. A ball is held at 254 centimetres above a concrete floor, next to a scale in "
       "centimetres. A dashed path shows the ball fall to the floor and rise again. A shaded band on the scale from "
       "134.62 to 147.32 centimetres marks the bounce heights that the rules allow. A label beside the band gives e "
       "from 0.728 to 0.762.")

S = 0.012  # drawing units per cm


@figure("m1-07-tennis-ball-test", size=(FULL, 2.6), alt=ALT)
def test(c):
    floor(c, -0.5, 4.5, 0.0)
    c.text((2.0, -0.25), "concrete", pos="below")
    x = 0.0
    c.segment((x, 0), (x, 270 * S), color="ink", width=style.AXIS)
    for cm in range(0, 260, 50):
        c.tick((x, cm * S), (1, 0), length=3)
        if cm:                                   # no 0 on the floor line
            c.label((x, cm * S), str(cm), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((x, 270 * S), r"\mathrm{cm}", pos="above", gap=2)
    c.polygon([(x, LO * S), (4.2, LO * S), (4.2, HIGH * S), (x, HIGH * S)], fill=tint("accent", 0.8), color="accent",
              width=style.CTRL)
    r = 0.17
    ball(c, (1.2, HI * S + r), r, fill=tint("muted", 0.6))
    c.segment((0, HI * S), (1.2, HI * S), color="muted", width=style.CONSTR, dash="dashed")
    c.text((1.45, HI * S + r), "drop from 254 cm", pos="right")
    c.arrow((1.2, HI * S - 0.1), (1.6, 0.25), color="muted", width=style.CTRL, dash="dashed")
    # both heights are measured to the bottom of the ball, as in the rules
    c.arrow((1.7, 0.25), (2.45, (LO + HIGH) / 2 * S - 0.03), color="muted", width=style.CTRL, dash="dashed")
    ball(c, (1.65, r), r, fill=tint("muted", 0.6))
    ball(c, (2.6, (LO + HIGH) / 2 * S + r), r, fill=tint("muted", 0.6))
    c.label((4.2, HIGH * S), r"147.32", pos="above right", gap=1.5)
    c.label((4.2, LO * S), r"134.62", pos="below right", gap=1.5)
    c.label((5.4, (LO + HIGH) / 2 * S), r"0.728 \le e \le 0.762", pos="right")

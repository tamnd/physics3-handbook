"""F2, Chapter 2, fig:ins-analogue. Reading an analogue scale, and parallax.

(a) A dial from 2.0 to 2.6 with a mark every 0.1 (one division) and the pointer at 2.34, between the marks for 2.3 and
2.4. To the nearest mark the reading is 2.3 with a half-width of half a division, 0.05; to a fifth of a division it is
2.34 with a half-width of a tenth of a division, 0.01 (asserted). (b) A side view: the pointer stands 0.4 in above the
scale. The eyes sit 1.4 in above the scale. Straight above, the line of sight meets the scale at 2.34; from the left it
meets the mark for 2.4 and from the right the mark for 2.3, on the far side of the pointer from the eye (asserted).
"""

import math

from phb.figlib import FULL, figure, style, tint

DIV = 0.1
P = 2.34
assert 2.3 < P < 2.4 and round(P, 1) == 2.3
assert math.isclose(DIV / 2, 0.05) and math.isclose(DIV / 10, 0.01) and math.isclose(round(P / (DIV / 5)) * DIV / 5, P)

V0, V1, ANG0, ANG1, R = 2.0, 2.6, 150.0, 30.0, 1.2


def ang(v):
    return math.radians(ANG0 + (v - V0) * (ANG1 - ANG0) / (V1 - V0))


# (b): the side view, 6 in per unit of the scale
H, EYE = 0.4, 1.4


def S(v):
    return 0.3 + (v - 2.2) * 6.0


PX = S(P)


def eye_for(hit):
    """The eye on the line from the scale point `hit` through the pointer, at the height EYE."""
    t = (EYE - 0) / H
    return (S(hit) + (PX - S(hit)) * t, EYE)


LEFT, RIGHT = eye_for(2.4), eye_for(2.3)
assert LEFT[0] < PX < RIGHT[0]

ALT = ("Two panels. (a) An arc-shaped dial with marks every 0.1 from 2.0 to 2.6 and a pointer between the marks for "
       "2.3 and 2.4, a little less than halfway. Below it, two rows: nearest mark, 2.3, a = 0.05; fifth of a "
       "division, 2.34, a = 0.01. (b) A side view of a scale with "
       "marks at 2.2, 2.3, 2.4 and 2.5 and a pointer standing above it. Three eyes look past the pointer at the "
       "scale. The line of sight of the eye straight above meets the scale at 2.34; that of the eye on the left "
       "meets the mark for 2.4, and that of the eye on the right meets the mark for 2.3.")


def eye(c, p):
    x, y = p
    c.path([(x - 0.11, y), (x, y + 0.06), (x + 0.11, y), (x, y - 0.06)], color="ink", width=style.VECTOR,
           closed=True, smooth=True)
    c.point((x, y), r=1.8)


@figure("f2-02-analogue-scale", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def analogue_scale(a, b):
    # (a) the dial
    a.arc((0, 0), R, ANG1, ANG0, color="ink", width=style.VECTOR)
    for k in range(7):
        v = V0 + k * DIV
        t = ang(v)
        u = (math.cos(t), math.sin(t))
        a.segment((R * u[0], R * u[1]), ((R - 0.14) * u[0], (R - 0.14) * u[1]), color="ink", width=style.VECTOR)
        a.label((R * u[0], R * u[1]), f"{v:.1f}", pos=math.degrees(t), size="footnotesize", gap=2.0, tick=True)
    for k in range(6):
        t = ang(V0 + (k + 0.5) * DIV)
        a.segment((R * math.cos(t), R * math.sin(t)), ((R - 0.07) * math.cos(t), (R - 0.07) * math.sin(t)),
                  color="ink", width=style.AXIS)
    t = ang(P)
    a.segment((0, 0), ((R - 0.03) * math.cos(t), (R - 0.03) * math.sin(t)), color="accent", width=style.CURVE)
    a.point((0, 0), r=2.4)
    for y, words, value, half in ((-0.22, "nearest mark", "2.3", "a = 0.05"),
                                  (-0.45, "fifth of a division", "2.34", "a = 0.01")):
        a.text((-0.05, y), words, pos="left")
        a.label((0.05, y), value, pos="right", gap=0)
        a.label((0.5, y), half, pos="right", gap=0)
    a.caption = "a pointer on a dial"
    # (b) parallax, seen from the side
    b.path([(S(2.15), 0), (S(2.55), 0)], color="ink", width=style.CURVE)
    b.region([(S(2.15), 0), (S(2.55), 0), (S(2.55), -0.08), (S(2.15), -0.08)], color="muted", k=0.85)
    for v in (2.2, 2.3, 2.4, 2.5):
        b.segment((S(v), 0), (S(v), 0.05), color="ink", width=style.VECTOR)
        b.label((S(v), -0.08), f"{v:.1f}", pos="below", size="footnotesize", gap=1.5, tick=True)
    b.region([(PX - 0.05, H - 0.025), (PX + 0.05, H - 0.025), (PX + 0.05, H + 0.025), (PX - 0.05, H + 0.025)],
             color="accent", k=0.3, edge="accent")
    b.text((PX + 0.08, H + 0.02), "pointer", pos="right")
    for e, hit, name in ((LEFT, 2.4, "left"), ((PX, EYE), P, "straight on"), (RIGHT, 2.3, "right")):
        b.path([e, (S(hit), 0)], color="muted", width=style.CTRL, dash="dashed")
        b.point((S(hit), 0), hollow=True, r=2.0, color="accent")
        eye(b, e)
        b.text((e[0], e[1] + 0.1), name, pos="above")
    b.caption = "parallax"

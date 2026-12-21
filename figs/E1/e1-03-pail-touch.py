"""E1, Chapter 3, fig:gau-pail-touch. Faraday's test, step 6 of the lab: a charged ball q goes into an insulated tin
with no net charge, touches the bottom and comes out again. (a) The ball inside: the inner wall carries -q, the outer
wall +q, and the leaf stands out. (b) The ball touches the bottom: q and -q cancel, the outer wall keeps +q, and the
leaf does not move. (c) The ball is out with no charge; the tin keeps +q on its outer wall, and the leaf stays
out. The charges of the ball, the inner wall and the outer wall add to q in each state (charge is conserved), and
the outer wall carries q in each state, so the leaf has the same angle (assert). Each sign stands for q/NS."""

from _e1_03 import charge

from phb.figlib import FULL, figure, style, tint

A, H, W = 3.7, 11.0, 0.3            # the radius and the height of the tin (cm, as in the lab) and its wall, drawn
NS = 6                              # signs for the charge q: three on each side
STATES = {"a": (1, -1, 1), "b": (0, 0, 1), "c": (0, 0, 1)}  # the charges of the ball, inner wall, outer wall over q
for ball, inner, outer in STATES.values():
    assert ball + inner + outer == 1 and outer == 1
BALL_Y = {"a": 5.0, "b": W + 0.8, "c": H + 2.2}
assert abs(BALL_Y["b"] - 0.8 - W) < 1e-9 and BALL_Y["c"] - 0.8 > H     # (b) touches the bottom, (c) is out of the tin
LEAF = ((A + W, 5.5), (A + W + 2.2, 5.5 - 3.2))               # the same angle in each state
INNER_Y = (3.0, 6.0, 9.0)
OUTER_Y = (2.0, 8.0, 10.0)
assert NS == 2 * len(INNER_Y) == 2 * len(OUTER_Y)

ALT = ("Three cuts through an open metal tin on an insulating cup, with a foil leaf that hangs from the outside of the "
       "tin and stands out at the same angle in all three. (a) A ball with a plus charge hangs on a thread inside the "
       "tin; minus signs line the inner wall and plus signs the outer wall. (b) The ball touches the bottom and has no "
       "sign; the inner wall has no signs, and the plus signs on the outer wall stay. (c) The ball hangs above the "
       "tin with no charge, and the plus signs on the outer wall stay.")


def state(c, key):
    ball, inner, outer = STATES[key]
    c.path([(-A - W, 0), (A + W, 0), (A + W, H), (A, H), (A, W), (-A, W), (-A, H), (-A - W, H)], color="ink",
           width=style.CTRL, closed=True, fill=tint("muted", 0.6))
    c.path([(-A - 1.0, -1.6), (A + 1.0, -1.6), (A, 0), (-A, 0)], color="ink", width=style.CTRL, closed=True,
           fill="white")
    c.segment(*LEAF, color="accent", width=style.VECTOR)
    for s in (-1, 1):
        if inner:
            for y in INNER_Y:
                c.label((s * (A - 0.55), y), "-", pos="center", gap=0)
        for y in OUTER_Y:
            c.label((s * (A + W + 0.55), y), "+", pos="center", color="accent", gap=0)
    yb = BALL_Y[key]
    c.segment((0, yb + 0.8), (0, H + 3.6), color="ink", width=style.GRID)
    if ball:
        charge(c, (0, yb), ball, r=0.8)
        c.label((0, yb), "q", pos="right", gap=13)
    else:
        c.circle((0, yb), 0.8, color="ink", width=style.VECTOR, fill="white")


@figure("e1-03-pail-touch", size=(FULL, 2.4), panels=3, share=True, alt=ALT)
def touch(a, b, c):
    state(a, "a")
    a.text((LEAF[1][0], LEAF[1][1]), "leaf", pos="below", color="mutedtext")
    a.caption = "the ball inside"
    state(b, "b")
    b.caption = "it touches the bottom"
    state(c, "c")
    c.caption = "it comes out"

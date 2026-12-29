"""S15, Chapter 11, fig:moi-energy-bars (sec:moi-rolling). The kinetic energy at the bottom of a board for the four
bodies of the opening, each from the same m g h (RACE_* of _s15_11b.py): for each body a bar of the kinetic energy
of the motion of the centre, 1/2 m v^2 = m g h/(1 + k), and a bar of the rotational kinetic energy K_rot =
m g h k/(1 + k), with k = I/(m r^2) = 0.04, 0.4, 0.9 and 1 written under the pair. A dashed line at m g h. The
bars use the colours of the energy bars of Chapter 3 (series5 for the kinetic energy) and series3 for K_rot; no
accent, no other numbers.
"""

from _s15_11b import RACE_K, RACE_NAMES, RACE_ROT, RACE_TRANS

from phb.figlib import figure, style

assert [f"{100 * s:.0f}" for s in RACE_ROT] == ["4", "29", "47", "50"]
assert all(abs(a + b - 1) < 1e-12 for a, b in zip(RACE_TRANS, RACE_ROT))

H = 1.3                       # the height of m g h in the drawing
W, GAP = 0.3, 0.06            # a bar and the gap in a pair
XS = (0.0, 1.05, 2.1, 3.15)   # the centres of the pairs
COL = ("series5", "series3")  # 1/2 m v^2, K_rot
VALUES = ("0.04", "0.4", "0.9", "1")

ALT = ("Four pairs of bars, headed full can, ball, empty can and ring, with the numbers 0.04, 0.4, 0.9 and 1 "
       "under them, beside the words I over m r squared. In each pair, the left bar is one half m v squared and "
       "the right bar is K rot, as a key at the top shows. A dashed line across the top is marked m g h. For the "
       "full can, the left bar almost reaches the line and the right bar is tiny. For the ball, the left bar is "
       "about three quarters of the line and the right bar about a quarter. For the empty can, the two bars are "
       "almost equal. For the ring, they are equal, each half the line.")


def bar(c, x, h, col):
    c.path([(x, 0.0), (x + W, 0.0), (x + W, h), (x, h)], color=col, width=style.CTRL, closed=True,
           fill=f"{col}!35")


@figure("s15-11-energy-bars", size=(4.5, 2.0), alt=ALT)
def energy_bars(c):
    for xc, name, val, tr, ro in zip(XS, RACE_NAMES, VALUES, RACE_TRANS, RACE_ROT):
        bar(c, xc - W - GAP / 2, H * tr, COL[0])
        bar(c, xc + GAP / 2, H * ro, COL[1])
        c.text((xc, -0.06), name, pos="below")
        c.label((xc, -0.42), val, pos="below", gap=0)
    c.path([(XS[0] - 0.5, 0.0), (XS[-1] + 0.5, 0.0)], color="ink", width=style.AXIS)
    c.label((XS[0] - 0.5, -0.42), r"\frac{I}{m r^2}", pos="below left", gap=0)
    c.path([(XS[0] - 0.5, H), (XS[-1] + 0.5, H)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((XS[-1] + 0.5, H), "m g h", pos="right", gap=2, color="muted")
    y = H + 0.3
    for x, col, lab in zip((0.3, 1.9), COL, (r"\frac{1}{2} m v^2", r"K_\text{rot}")):
        c.path([(x, y - 0.08), (x + W, y - 0.08), (x + W, y + 0.08), (x, y + 0.08)], color=col, width=style.CTRL,
               closed=True, fill=f"{col}!35")
        c.label((x + W, y), lab, pos="right", gap=3)

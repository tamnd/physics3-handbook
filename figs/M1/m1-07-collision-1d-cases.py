"""M1, Chapter 7, fig:collision-1d-cases. Two carts of 1.0 kg, A at 2.0 m/s and B at rest. (a) Elastic: 0 and 2.0 m/s.
(b) e = 0.5: 0.5 and 1.5 m/s. (c) Perfectly inelastic: both at 1.0 m/s. Bars: the momentum after is 2.0 kg m/s in
each case, the kinetic energy after is 2.0 J, 1.25 J and 1.0 J."""

from _m1_07 import cart, collide, ground, vel

from phb.figlib import FULL, figure, style, tint

M, U = 1.0, 2.0
CASES = [(1.0, "springs"), (0.5, "rubber"), (0.0, "clay")]
OUT = [collide(M, M, U, 0.0, e) for e, _ in CASES]
P = [M * a + M * b for a, b in OUT]
K = [0.5 * M * a * a + 0.5 * M * b * b for a, b in OUT]
assert OUT == [(0.0, 2.0), (0.5, 1.5), (1.0, 1.0)] and P == [2.0, 2.0, 2.0] and K == [2.0, 1.25, 1.0]

ALT = ("Three rows of two carts on a track, before and after a collision. Before, in each row, cart A moves right at "
       "2.0 metres per second and cart B is at rest. After: (a) with springs, A stops and B moves at 2.0; (b) with "
       "rubber, A moves at 0.5 and B at 1.5; (c) with clay, both move together at 1.0. Bars on the right show the "
       "momentum after, the same in all three rows, and the kinetic energy after, 2.0, 1.25 and 1.0 joules.")

K_ARROW = 0.42


def row(c, y, e, word, a, b, tag):
    ground(c, 0.0, 3.0, y)
    cart(c, 0.6, y, label="A", fill=tint("accent", 0.8))
    cart(c, 2.3, y, label="B")
    vel(c, (0.6, y + 0.7), U, K_ARROW, label=r"2.0", pos="above")
    vel(c, (2.3, y + 0.7), 0.0, K_ARROW)
    c.text((-0.25, y + 0.35), tag, pos="left")
    c.text((-0.25, y - 0.05), word, pos="left", color="mutedtext")
    ground(c, 3.6, 6.8, y)
    if e == 0.0:
        cart(c, 4.7, y, label="A", fill=tint("accent", 0.8))
        cart(c, 5.4, y, label="B")
        vel(c, (5.05, y + 0.7), 1.0, K_ARROW, label=r"1.0", pos="above")
    else:
        xa, xb = 4.3, 5.6
        cart(c, xa, y, label="A", fill=tint("accent", 0.8))
        cart(c, xb, y, label="B")
        vel(c, (xa, y + 0.7), a, K_ARROW, label=None if a == 0 else rf"{a:.1f}", pos="above", rest="stops")
        vel(c, (xb, y + 0.7), b, K_ARROW, label=rf"{b:.1f}", pos="above")


@figure("m1-07-collision-1d-cases", size=(FULL, 3.4), alt=ALT)
def cases(c):
    ys = (3.0, 1.5, 0.0)
    for (e, word), (a, b), y, tag in zip(CASES, OUT, ys, ("(a)", "(b)", "(c)")):
        row(c, y, e, word, a, b, tag)
    c.text((1.5, 4.25), "before", pos="center", size="footnotesize")
    c.text((5.2, 4.25), "after", pos="center", size="footnotesize")
    c.text((3.3, 4.25), r"$v$ in m/s", pos="center", size="footnotesize", color="mutedtext")
    # bars of p and K after the collision
    s = 0.42
    for (k, p), y in zip(zip(K, P), ys):
        for j, (val, lab, col) in enumerate(((p, r"p", "ink"), (k, r"K", "accent"))):
            x = 7.4 + 0.75 * j
            c.polygon([(x, y), (x + 0.45, y), (x + 0.45, y + s * val), (x, y + s * val)], fill=tint(col, 0.6 if col == "ink" else 0.35),
                      color=col, width=style.CTRL)
            c.label((x + 0.225, y), lab, pos="below", size="footnotesize", gap=1.5)
            c.label((x + 0.225, y + s * val), f"{val:.2f}".rstrip("0") if val % 1 else f"{val:.1f}", pos="above", gap=1.2)
        c.segment((7.3, y), (8.75, y), color="ink", width=style.AXIS)
    c.text((8.05, 4.25), "after", pos="center", size="footnotesize")

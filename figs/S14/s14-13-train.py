"""S14, Chapter 13, fig:nla-train (02-nla-connected). The train of ex:nla-train (TRAIN_* of _s14_13a.py): carts of
1.0 kg (front), 1.5 kg and 1.5 kg (rear) on a smooth level track, linked by light strings, pulled with 12 N. Top: the
train, with its acceleration a = 3.0 m/s^2. Below: the free-body diagram of each cart, all forces at K drawing units
for each newton: the pulls of the strings (12 N and 9.0 N on the front cart, 9.0 N and 4.5 N on the middle cart,
4.5 N on the rear cart), and on each cart its weight and the push of the track, which balance.
"""

from _s14_03a import acc_arrow
from _s14_13a import TRAIN_M, TRAIN_P, TRAIN_T12, TRAIN_T23, TRAIN_W, fbd_dot

from phb.figlib import figure
from phb.figlib import physics as ph

assert (TRAIN_P, TRAIN_T12, TRAIN_T23) == (12.0, 9.0, 4.5)

ALT = ("Top: three carts in a row on a level track, linked by short strings. From left to right they are marked "
       "1.5 kg, 1.5 kg and 1.0 kg. A string from the right cart ends in an arrow to the right, marked 12 N. Above "
       "the carts a thin arrow to the right is marked a. Below: three free-body diagrams in a row, marked rear "
       "cart, middle cart and front cart. Each is a dot with an arrow up, marked F N, and an arrow of the same "
       "length down, marked F g. The rear cart has one arrow to the right, marked 4.5 N. The middle cart has an "
       "arrow to the right, marked 9.0 N, and a shorter arrow to the left, marked 4.5 N. The front cart has an "
       "arrow to the right, marked 12 N, and a shorter arrow to the left, marked 9.0 N.")

K = 0.04                 # drawing units for each newton
XS = (0.5, 2.0, 3.5)     # the carts, rear to front
COLS = (0.6, 2.5, 4.4)   # the diagrams, rear to front
Y = -1.15                # the dots of the diagrams


def fbd(c, x, title, m, w, right, left):
    p = (x, Y)
    c.text((x, -0.3), title, pos="center")
    ph.force(c, p, (0.0, K * w), kind="normal")
    ph.force(c, p, (0.0, -K * w), kind="weight")
    c.label((x, Y + K * w - 0.1), "F_N", pos="left", gap=3, color="series3")
    c.label((x, Y - K * w + 0.1), "F_g", pos="left", gap=3, color="series1")
    ph.force(c, p, (K * right, 0.0), kind="tension")
    c.label((x + K * right, Y), rf"{right:.1f}\,\mathrm{{N}}".replace("12.0", "12"), pos="right", gap=3,
            color="series4")
    if left:
        ph.force(c, p, (-K * left, 0.0), kind="tension")
        c.label((x - K * left, Y), rf"{left:.1f}\,\mathrm{{N}}", pos="left", gap=3, color="series4")
    fbd_dot(c, p)


@figure("s14-13-train", size=(5.3, 2.95), alt=ALT)
def train(c):
    ph.ground(c, -0.05, 5.2, 0.0)
    h = 0.35
    bodies = []
    for x, m in zip(XS, reversed(TRAIN_M), strict=True):
        bodies.append(ph.cart(c, (x, 0.0), w=1.0, h=h, label=rf"{m:.1f}\,\mathrm{{kg}}", color="muted"))
    for b0, b1 in zip(bodies, bodies[1:]):
        c.path([b0.side("right"), b1.side("left")], color="ink")
    end = bodies[-1].side("right") + (0.4, 0.0)
    c.path([bodies[-1].side("right"), end], color="ink")
    ph.force(c, end, (K * TRAIN_P, 0.0), kind="tension")
    c.label(tuple(end + (K * TRAIN_P / 2, 0.0)), r"12\,\mathrm{N}", pos="above", gap=4, color="series4")
    acc_arrow(c, (1.6, 0.82), (2.4, 0.82))
    c.label((2.4, 0.82), "a", pos="right", gap=3)

    rear, mid, front = (TRAIN_M[2], TRAIN_W[2]), (TRAIN_M[1], TRAIN_W[1]), (TRAIN_M[0], TRAIN_W[0])
    fbd(c, COLS[0], "rear cart", *rear, TRAIN_T23, 0.0)
    fbd(c, COLS[1], "middle cart", *mid, TRAIN_T12, TRAIN_T23)
    fbd(c, COLS[2], "front cart", *front, TRAIN_P, TRAIN_T12)
    c.view(-0.1, 5.3, -1.8, 1.0)

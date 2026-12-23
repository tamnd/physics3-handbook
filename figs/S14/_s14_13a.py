"""S14, Chapter 13, sections index to 3 (part W1): the numbers of index.md, 01-nla-method, 02-nla-connected and
03-nla-atwood, and the drawing helpers of the figures s14-13-* of these sections. Run this file to print every number
that the text gives. g is \\const{g}, 9.81 m/s^2. All values are made up but close to real ones, except those of
Atwood (1784).

BUCKET (ex:nla-bucket, fig:nla-method, fig:nla-bucket): the bucket of fig:spr-pulley, 5.0 kg, hangs from a light rope
over a light smooth pulley. A person pulls the free end down with 60 N, so the rope pulls the bucket up with
F_T = 60 N. The weight is 49.05 N, the net force 10.95 N up and a = 2.19 m/s^2 up. From rest the bucket rises
2.0 m in 1.351 s. Limiting cases: F_T = mg gives a = 0; F_T = 0 gives a = -g.

TRAIN (ex:nla-train, fig:nla-train): three carts on a smooth level track, 2.0 kg (front), 1.5 kg (middle) and 0.50 kg
(rear), 4.0 kg in all, linked by light strings that do not stretch. A pull of 12 N on the front cart gives
a = 3.0 m/s^2. The string between the front and the middle cart pulls with 6.0 N (it speeds up 2.0 kg), and the
string between the middle and the rear cart with 1.5 N. The weights are 19.62 N, 14.715 N and 4.905 N.

TWO BLOCKS (fig:nla-two-blocks): blocks of 3.0 kg and 1.0 kg on a smooth level table, linked by a light string that
does not stretch, pulled by 6.0 N: a = 1.5 m/s^2. Pulled at the 3.0 kg block, the string pulls with 1.5 N; pulled at
the 1.0 kg block, with 4.5 N.

ATWOOD (der:nla-atwood, ex:nla-atwood-bottles, fig:nla-atwood, fig:nla-atwood-graph): m1 = 0.50 kg, m2 = 0.60 kg over
a light smooth pulley with a light string that does not stretch, no air drag. a = (m2 - m1) g / (m1 + m2) =
0.8918 m/s^2, F_T = 2 m1 m2 g / (m1 + m2) = 5.351 N; the weights are 4.905 N and 5.886 N. From rest the heavier one
falls 1.0 m in 1.498 s (free fall: 0.452 s) and reaches 1.336 m/s. Limits: m2 = m1 gives a = 0 and F_T = m1 g;
m2 much larger than m1 gives a near g and F_T near 2 m1 g (9.81 N for m1 = 0.50 kg).

ATWOOD 1784 (fig:nla-atwood-1784, sec:nla-atwood): page 318 of the scan, a moving force m on a mass moved of 64 m,
so a = g/64 = 0.1533 m/s^2; from rest it falls 3.02, 12.07 and 27.16 inches in 1, 2 and 3 s (Atwood: 3, 12 and 27).

OPENING (fig:nla-opening) and PREDICT (fig:nla-predict): the bottles of the Atwood example; strobe images at equal
times 0.25 s apart, positions a t^2 / 2 from rest.
"""

import math

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

G = 9.81                 # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ 01: the bucket
BUCKET_M = 5.0           # kg
BUCKET_T = 60.0          # N, the pull of the person, passed on by the rope
BUCKET_W = BUCKET_M * G
BUCKET_NET = BUCKET_T - BUCKET_W
BUCKET_A = BUCKET_NET / BUCKET_M
BUCKET_H = 2.0           # m
BUCKET_TIME = math.sqrt(2 * BUCKET_H / BUCKET_A)
assert abs(BUCKET_A - 2.19) < 1e-9 and round(BUCKET_TIME, 2) == 1.35

# ------------------------------------------------------------------------------------------------ 02: the train
TRAIN_M = (2.0, 1.5, 0.5)                    # kg, front to rear
TRAIN_P = 12.0                               # N
TRAIN_A = TRAIN_P / sum(TRAIN_M)
TRAIN_T12 = (TRAIN_M[1] + TRAIN_M[2]) * TRAIN_A
TRAIN_T23 = TRAIN_M[2] * TRAIN_A
TRAIN_W = tuple(m * G for m in TRAIN_M)
assert TRAIN_A == 3.0 and TRAIN_T12 == 6.0 and TRAIN_T23 == 1.5
assert abs(TRAIN_P - TRAIN_T12 - TRAIN_M[0] * TRAIN_A) < 1e-12
assert abs(TRAIN_T12 - TRAIN_T23 - TRAIN_M[1] * TRAIN_A) < 1e-12

# ------------------------------------------------------------------------------------------------ 02: two blocks
BLOCK_BIG, BLOCK_SMALL = 3.0, 1.0            # kg
BLOCK_P = 6.0                                # N
BLOCK_A = BLOCK_P / (BLOCK_BIG + BLOCK_SMALL)
BLOCK_T_BIG = BLOCK_SMALL * BLOCK_A          # pulled at the big block
BLOCK_T_SMALL = BLOCK_BIG * BLOCK_A          # pulled at the small block
assert BLOCK_A == 1.5 and BLOCK_T_BIG == 1.5 and BLOCK_T_SMALL == 4.5

# ------------------------------------------------------------------------------------------------ 03: Atwood
M1, M2 = 0.50, 0.60                          # kg, m2 the heavier one


def atwood(m1, m2, g=G):
    """The acceleration and the tension of an Atwood machine (light string, light smooth pulley, no drag)."""
    return (m2 - m1) * g / (m1 + m2), 2 * m1 * m2 * g / (m1 + m2)


AT_A, AT_T = atwood(M1, M2)
AT_W1, AT_W2 = M1 * G, M2 * G
AT_H = 1.0                                   # m
AT_TIME = math.sqrt(2 * AT_H / AT_A)
AT_V = AT_A * AT_TIME
FREE_TIME = math.sqrt(2 * AT_H / G)
assert abs(AT_T - AT_W1 - M1 * AT_A) < 1e-12 and abs(AT_W2 - AT_T - M2 * AT_A) < 1e-12
assert round(AT_A, 3) == 0.892 and round(AT_T, 2) == 5.35 and round(AT_TIME, 2) == 1.50

A1784 = G / 64
A1784_INCHES = tuple(0.5 * A1784 * t * t / 0.0254 for t in (1, 2, 3))
assert [round(x) for x in A1784_INCHES] == [3, 12, 27]


# ------------------------------------------------------------------------------------------------ drawing helpers
def bottle(c, top, w=0.24, h=0.46, fill="accent!35", water=0.8, ghost=False):
    """A plastic bottle that hangs from the point `top` (the top of its cap): a cap, a neck, sloping shoulders and a
    body w wide; the whole bottle is h high. water is the share of the body under the water line. A ghost (an image
    of a strobe photograph) has a grey outline and a pale fill. Gives back the middle of the body and the bottom."""
    x, y = top
    line, wid = ("muted", style.CONSTR) if ghost else ("ink", style.VECTOR)
    cap, neck, sh = 0.045 * h / 0.46, 0.06 * h / 0.46, 0.08 * h / 0.46
    cw, nw = 0.36 * w, 0.3 * w
    bot = y - h
    ys = y - cap - neck                      # the top of the shoulders
    yb = ys - sh                             # the top of the straight body
    body = [(x, bot), (x + w / 2, bot), (x + w / 2, yb), (x + nw / 2, ys), (x + nw / 2, y - cap),
            (x - nw / 2, y - cap), (x - nw / 2, ys), (x - w / 2, yb), (x - w / 2, bot), (x, bot)]
    c.path(body, color=line, width=wid, fill="white")
    wl = bot + water * (yb - bot)
    c.path([(x - w / 2, bot), (x + w / 2, bot), (x + w / 2, wl), (x - w / 2, wl)], color=None, closed=True,
           fill=("accent!12" if ghost else fill))
    c.path(body, color=line, width=wid)
    c.path([(x - cw / 2, y), (x + cw / 2, y), (x + cw / 2, y - cap), (x - cw / 2, y - cap)], color=line,
           width=style.CTRL, closed=True, fill=("white" if ghost else "muted!45"))
    return np.array([x, (bot + yb) / 2]), np.array([x, bot])


def rod_end(c, centre, r=0.07):
    """A round rod (a broom handle) seen end on: a circle with a light fill."""
    c.circle(centre, r, color="ink", width=style.VECTOR, fill="muted!30")


def dashed_ring(c, p, r):
    """A dashed circle round the body that a step of the method picks."""
    pts = [(p[0] + r * math.cos(2 * math.pi * k / 72), p[1] + r * math.sin(2 * math.pi * k / 72)) for k in range(73)]
    c.path(pts, color="ink", width=style.CONSTR, dash="dashed")


def fbd_dot(c, p):
    """The dot that stands for a body in a free-body diagram."""
    c.point(tuple(p), r=1.8)


if __name__ == "__main__":
    print(f"bucket: weight {BUCKET_W:.4f} N, net {BUCKET_NET:.4f} N, a {BUCKET_A:.4f} m/s^2, "
          f"time for {BUCKET_H} m {BUCKET_TIME:.4f} s")
    print(f"train: a {TRAIN_A:.4f} m/s^2, T12 {TRAIN_T12:.4f} N, T23 {TRAIN_T23:.4f} N, weights "
          + ", ".join(f"{w:.4f}" for w in TRAIN_W))
    print(f"two blocks: a {BLOCK_A:.4f} m/s^2, string {BLOCK_T_BIG:.4f} N (pulled at 3.0 kg), "
          f"{BLOCK_T_SMALL:.4f} N (pulled at 1.0 kg)")
    print(f"atwood: a {AT_A:.6f} m/s^2, F_T {AT_T:.6f} N, weights {AT_W1:.4f} {AT_W2:.4f} N, "
          f"time for 1.0 m {AT_TIME:.6f} s, speed {AT_V:.6f} m/s, free fall {FREE_TIME:.6f} s, 2 m1 g {2 * M1 * G:.4f}")
    print(f"atwood 1784: a {A1784:.6f} m/s^2, inches " + ", ".join(f"{x:.3f}" for x in A1784_INCHES))
    for r in (1.0, 1.2, 2.0, 5.0, 10.0):
        a, t = atwood(M1, r * M1)
        print(f"  m2/m1 = {r:4.1f}: a {a:.4f} m/s^2, F_T {t:.4f} N")

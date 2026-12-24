"""T1, Chapter 14: the counts, the distribution of the speeds and the small drawings that its figures share.

ways(n, k) is the binomial coefficient (eq:stt-binomial), solid(n, q) the multiplicity of an Einstein solid
(eq:stt-einstein). mb(u) is the Maxwell-Boltzmann distribution of u = v/v_p, faster(u) the fraction above u
(eq:stt-tail) and vp(t, m) the most likely speed in m/s for the molar mass m in g/mol. collide(h) gives the speeds of
2000 molecules that start with the speed 1 after h hits for each one, with a random generator of its own, the same as
in interactive/stt-speeds. coin, bars and circle are drawings. Asserted: the numbers that the text prints.
"""

import math

from phb.figlib import style, tint

R = 8.314462618                 # J/(mol K)
ways = math.comb


def solid(n, q):
    return math.comb(q + n - 1, q)


def mb(u):
    return 4 / math.sqrt(math.pi) * u * u * math.exp(-u * u)


def faster(u):
    return math.erfc(u) + 2 * u / math.sqrt(math.pi) * math.exp(-u * u)


def vp(t, m):
    return math.sqrt(2 * R * t / (m / 1000))


def lot(seed):
    """A generator of numbers between 0 and 1, by the rule of Park and Miller."""
    s = [seed]

    def draw():
        s[0] = s[0] * 16807 % 2147483647
        return s[0] / 2147483647
    return draw


def collide(h, n=2000):
    """The speeds of n molecules after h hits for each one on average. Each hit keeps energy and momentum."""
    rnd = lot(20240)

    def way():
        z, a = 2 * rnd() - 1, 2 * math.pi * rnd()
        r = math.sqrt(1 - z * z)
        return r * math.cos(a), r * math.sin(a), z

    v = [way() for _ in range(n)]
    for _ in range(round(h * n / 2)):
        i, j = int(rnd() * n), int(rnd() * (n - 1))
        j += j >= i
        a, b = v[i], v[j]
        g = math.sqrt(sum((p - q) ** 2 for p, q in zip(a, b))) / 2
        w = way()
        v[i] = tuple((p + q) / 2 + g * x for p, q, x in zip(a, b, w))
        v[j] = tuple((p + q) / 2 - g * x for p, q, x in zip(a, b, w))
    return [math.sqrt(sum(x * x for x in p)) for p in v]


def coin(c, p, r, head, color="series1"):
    c.circle(p, r, fill=tint(color, 0.35) if head else "white", color="ink", width=style.CTRL)


def bars(c, f, xs, ys, w, color="series1", k=0.5):
    """Bars of the width w around the values xs of the frame f."""
    for x, y in zip(xs, ys):
        if y > 0:
            c.polygon([f(x - w / 2, 0), f(x + w / 2, 0), f(x + w / 2, y), f(x - w / 2, y)], fill=tint(color, k),
                      color=color, width=style.CONSTR)


assert ways(4, 2) == 6 and round(ways(100, 50) / 2 ** 100, 4) == 0.0796
assert solid(3, 3) == 10 and solid(6, 6) == 462
assert [round(vp(t, 28.0134)) for t in (100, 300, 1000)] == [244, 422, 770]
assert [round(faster(u), 3) for u in (0.5, 1, 1.5, 2)] == [0.919, 0.572, 0.212, 0.046]

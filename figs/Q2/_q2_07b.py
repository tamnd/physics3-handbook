"""Q2, Chapter 7, sections 5 to 10: spherical harmonics on a ball, round wells and carbon monoxide.

theta(l, m, t) is the real factor of Y_l^m, with the sign of the text, t in degrees. shade(...) paints |Y|^2 on a ball,
signs(...) the sign of the real part (red positive, white negative), lobes(l, m) the shape as a line around the centre.
bessel(l, x) is u(r) for a free particle inside a ball, LEVELS its levels with a hard wall in units of the lowest one.
part(l, T) is the part of the CO molecules in the level l. Asserted: the numbers that the text prints.
"""

import math

UP = 25  # the axis z is tipped towards the reader by this angle
K = 1.380649e-23
H = 6.62607015e-34
CO1 = 115271.20e6


def near(a, b, d):
    return abs(a - b) < 0.5 * 10 ** -d


def theta(l, m, t):
    """The factor of Y_l^m that depends on the angle t (degrees), normalized over the ball, with the sign (-1)^m for m > 0."""
    k, c, s = abs(m), math.cos(math.radians(t)), math.sin(math.radians(t))
    a = 1.0
    for i in range(1, k + 1):
        a *= (2 * i - 1) * s
    b = 0.0
    for n in range(k + 1, l + 1):
        a, b = ((2 * n - 1) * c * a - (n + k - 1) * b) / (n - k), a
    f = math.sqrt((2 * l + 1) / (4 * math.pi) * math.factorial(l - k) / math.factorial(l + k))
    return f * a * (-1 if m > 0 and m % 2 else 1)


def zeros(l, m):
    """The angles between the poles where theta(l, m, t) is zero."""
    out = []
    for i in range(1, 359):
        a, b = i / 2 + 0.013, i / 2 + 0.513
        if theta(l, m, a) * theta(l, m, b) < 0:
            for _ in range(40):
                h = (a + b) / 2
                a, b = (h, b) if theta(l, m, a) * theta(l, m, h) > 0 else (a, h)
            out.append(a)
    return out


class Ball:
    """A ball on the page with the centre p and the radius r. side turns the axis x away from the reader."""

    def __init__(self, c, p, r, side=25, up=UP):
        self.c, self.p, self.r = c, p, r
        a, e = math.radians(side), math.radians(up)
        self.n = (math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))
        self.e1 = (-math.sin(a), math.cos(a), 0.0)
        self.e2 = (-math.cos(a) * math.sin(e), -math.sin(a) * math.sin(e), math.cos(e))
        self.up = up

    def page(self, v, r=None):
        r = self.r if r is None else r
        return (self.p[0] + r * sum(a * b for a, b in zip(self.e1, v)), self.p[1] + r * sum(a * b for a, b in zip(self.e2, v)))

    def front(self, v):
        return sum(a * b for a, b in zip(self.n, v))

    def limb(self, a):
        return tuple(math.cos(a) * x + math.sin(a) * y for x, y in zip(self.e1, self.e2))

    def fill(self, pts, tint):
        self.c.path(pts, color=None, width=0, closed=True, fill=tint, layer=1)

    def cap(self, t, tint):
        """The visible part of all places that are less than t from the north pole."""
        e, s = math.radians(self.up), math.radians(t)
        if t >= 180 - self.up:
            self.fill([self.page(self.limb(math.radians(a))) for a in range(0, 360, 3)], tint)
            return
        if t <= self.up:
            ring = [direction(t, f) for f in range(0, 360, 4)]
            self.fill([self.page(v) for v in ring], tint)
            return
        edge = math.asin(math.cos(s) / math.cos(e))
        f0 = math.degrees(math.acos(-math.sin(e) * math.cos(s) / (math.cos(e) * math.sin(s))))
        base = math.degrees(math.atan2(self.n[1], self.n[0]))
        ring = [direction(t, base - f0 + 2 * f0 * i / 60) for i in range(61)]
        rim = [self.limb(edge + (math.pi - 2 * edge) * i / 40) for i in range(1, 40)]
        self.fill([self.page(v) for v in ring + rim], tint)

    def patch(self, t0, t1, f0, f1, tint):
        """The visible part of the patch t0 < theta < t1, f0 < phi < f1 (at most half a turn wide)."""
        n = 60
        edge = [(t0, f0 + (f1 - f0) * i / n) for i in range(n)] + [(t0 + (t1 - t0) * i / n, f1) for i in range(n)]
        edge += [(t1, f1 - (f1 - f0) * i / n) for i in range(n)] + [(t1 - (t1 - t0) * i / n, f0) for i in range(n)]
        pts = [direction(t, f) for t, f in edge]
        see = [self.front(v) > 0 for v in pts]
        if all(see):
            self.fill([self.page(v) for v in pts], tint)
            return
        if not any(see):
            return

        def inside(a):
            x, y, z = self.limb(a)
            t, f = math.degrees(math.acos(max(-1, min(1, z)))), math.degrees(math.atan2(y, x))
            return t0 < t < t1 and (f - f0) % 360 < f1 - f0

        def rim(i, j):
            p, q = pts[i], pts[j]
            a, b = self.front(p), self.front(q)
            v = [x + (y - x) * a / (a - b) for x, y in zip(p, q)]
            return math.atan2(sum(x * y for x, y in zip(self.e2, v)), sum(x * y for x, y in zip(self.e1, v)))

        n = len(pts)
        runs = []  # the visible pieces of the edge, each with the angle on the rim at its start and its end
        for i in range(n):
            if see[i] and not see[i - 1]:
                j = i
                while see[(j + 1) % n]:
                    j += 1
                runs.append((rim(i - 1, i), [self.page(pts[k % n]) for k in range(i, j + 1)], rim(j % n, (j + 1) % n)))
        while runs:
            first = runs.pop(0)
            start, line, end = first[0], list(first[1]), first[2]
            while True:
                d = 1 if inside(end + 0.004) else -1
                at, todo = min((((s - end) * d) % (2 * math.pi), k) for k, s in enumerate([start] + [r[0] for r in runs]))
                line += [self.page(self.limb(end + d * at * i / 30)) for i in range(31)]
                if todo == 0:
                    break
                nxt = runs.pop(todo - 1)
                line += nxt[1]
                end = nxt[2]
            self.fill(line, tint)

    def line(self, places, **kw):
        """A line through the places (theta, phi), only where you can see it."""
        part = []
        for t, f in list(places) + [None]:
            v = direction(t, f) if f is not None else None
            if v is not None and self.front(v) > 0:
                part.append(self.page(v))
            else:
                if len(part) > 1:
                    self.c.path(part, **kw)
                part = []

    def outline(self, axis=1.32, width=0.8):
        self.c.circle(self.p, self.r, color="ink", width=width)
        self.c.segment(self.page((0, 0, 1)), self.page((0, 0, axis)), color="ink", width=0.5)


def direction(t, f):
    t, f = math.radians(t), math.radians(f)
    return math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)


def shade(ball, l, m, top, color="ink", dark=0.85, step=3):
    """|Y|^2 as shading. The value top gets the darkest shade."""
    for t in range(180, 0, -step):
        ball.cap(t, f"{color}!{round(100 * dark * theta(l, m, t - step / 2) ** 2 / top)}")
    ball.outline()


def signs(ball, l, m, red="accent!45"):
    """The sign of the real part of Y_l^m: red where it is positive, white where it is negative; the zero lines in ink."""
    cuts = [0] + zeros(l, m) + [180]
    bands = [(a, b, theta(l, m, (a + b) / 2) > 0) for a, b in zip(cuts, cuts[1:])]
    if m == 0:
        for a, b, plus in reversed(bands):
            ball.cap(b, red if plus else "white")
    else:
        ball.cap(180, "white")
        k = abs(m)
        for a, b, plus in bands:
            for i in range(2 * k):
                if (i % 2 == 0) == plus:
                    ball.patch(a, b, (i - 0.5) * 180 / k, (i + 0.5) * 180 / k, red)
        for i in range(2 * k):
            ball.line([(t, (i + 0.5) * 180 / k) for t in range(0, 181, 2)], color="ink", width=0.6)
    for z in cuts[1:-1]:
        ball.line([(z, f) for f in range(0, 361, 3)], color="ink", width=0.6)
    ball.outline()


def lobes(f, a=0.0, b=360.0, n=360):
    """The line with the length f(t) in the direction t, measured from the axis z in the plane of the page."""
    out = []
    for i in range(n + 1):
        t = a + (b - a) * i / n
        r = f(min(t, 360 - t))
        out.append((r * math.sin(math.radians(t)), r * math.cos(math.radians(t))))
    return out


def bessel(l, x):
    """x j_l(x): the function u(r) with x = kr."""
    if x < 0.02 * (l + 1):
        return x ** (l + 1) / math.prod(range(1, 2 * l + 2, 2))
    if x < l:  # a series, because the steps upwards lose digits here
        s, a, i = 0.0, x ** (l + 1) / math.prod(range(1, 2 * l + 2, 2)), 0
        while abs(a) > 1e-15:
            s, i = s + a, i + 1
            a *= -x * x / (2 * i * (2 * l + 2 * i + 1))
        return s
    a, b = math.cos(x), math.sin(x)
    for n in range(l):
        a, b = b, (2 * n + 1) / x * b - a
    return b


def roots(l, top):
    out, x, h = [], l + 0.5, 0.05
    while x < top:
        if bessel(l, x) * bessel(l, x + h) < 0:
            a, b = x, x + h
            for _ in range(50):
                m = (a + b) / 2
                a, b = (m, b) if bessel(l, a) * bessel(l, m) > 0 else (a, m)
            out.append(a)
        x += h
    return out


LETTERS = "spdfghi"
LEVELS = sorted(((x / math.pi) ** 2, l, f"{n + 1}{LETTERS[l]}") for l in range(7) for n, x in enumerate(roots(l, 10.7)))


def part(l, temp):
    z = [(2 * j + 1) * math.exp(-H * CO1 * j * (j + 1) / (2 * K * temp)) for j in range(60)]
    return z[l] / sum(z)


assert near(theta(1, 0, 0) ** 2, 3 / (4 * math.pi), 9) and near(theta(2, 1, 45), -math.sqrt(15 / 8 / math.pi) / 2, 9)
assert near(theta(2, 2, 90), math.sqrt(15 / 32 / math.pi), 9) and near(zeros(2, 0)[0], 54.7, 1)
assert all(len(zeros(l, m)) == l - m for l in range(6) for m in range(l + 1))
assert [n for _, _, n in LEVELS] == ["1s", "1p", "1d", "2s", "1f", "2p", "1g", "2d", "1h", "3s", "2f", "1i"]
assert [f"{e:.2f}" for e, _, _ in LEVELS[:6]] == ["1.00", "2.05", "3.37", "4.00", "4.95", "6.05"]
assert near(roots(1, 5)[0], 4.4934, 4) and [f"{100 * part(l, 10):.1f}" for l in range(4)] == ["25.2", "43.5", "24.0", "6.4"]

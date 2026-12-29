"""Q2, Chapter 10: atoms in the mean field of their own electrons.

Every electron moves in the field of the nucleus and of the cloud of all electrons. The cloud makes the field, and the
field makes the cloud, so atom(Z) goes round until both agree. Units are the Bohr radius and the hartree, energies are
given in eV. An electron must not repel itself. The exchange term of Slater with ALPHA = 1 corrects this inside the
atom, and far outside the field is that of one charge (R. Latter, Phys. Rev. 99, 510, 1955). The radii are on a grid of
equal steps in ln r. level(Z, n, l, charge) finds a level by counting nodes, and wave(l, e, charge) gives u with norm 1.
charge[i] is the charge that an electron feels at R[i]. TABLE has the results for Z = 1 to 54, made by running this file.
"""

import csv
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
HA = 27.2114
ALPHA = 1.0
N, X0, X1 = 420, -8.6, math.log(120)
H = (X1 - X0) / N
R = [math.exp(X0 + i * H) for i in range(N + 1)]


def shells():
    got, noble = {}, {}
    with open(os.path.join(HERE, "..", "..", "data", "Q1", "nist-ionization", "extract", "ionization.csv")) as fh:
        for r in csv.DictReader(s for s in fh if s[0] != "#"):
            c = {}
            for p in r["ground_shells"].split("."):
                m = re.match(r"\[(\w+)\]$", p)
                if m:
                    c.update(noble[m[1]])
                else:
                    c[p[:2]] = int(p[2:] or 1)
            got[int(r["Z"])] = noble[r["symbol"]] = c
    return got


def nodes(l, e, ch):
    w, g, count = H * H / 12, [], 0
    b2, r2 = (l + 0.5) ** 2, None
    a, b, ga, gb = 1e-30, 1e-30 * math.exp((l + 0.5) * H), None, None
    for i in range(N + 1):
        r = R[i]
        gc = b2 - 2 * r * ch[i] - 2 * e * r * r
        if i == 0:
            ga = gc
        elif i == 1:
            gb = gc
        else:
            if gc > 0 and r * math.sqrt(-2 * e) > 45:
                break
            c = ((2 + 10 * w * gb) * b - (1 - w * ga) * a) / (1 - w * gc)
            if (c < 0) != (b < 0):
                count += 1
            a, b, ga, gb = b, c, gb, gc
            if abs(b) > 1e200:
                a, b = a / 1e200, b / 1e200
    return count


def level(z, n, l, ch):
    k = n - l - 1
    lo, hi = -z * z / 2 - 1, -2e-3
    if nodes(l, hi, ch) <= k:
        return None
    while hi - lo > 2e-5 * max(1e-2, -hi):
        m = (lo + hi) / 2 if hi / lo > 0.5 else -math.sqrt(lo * hi)
        if nodes(l, m, ch) > k:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2 * HA


def wave(l, e, ch):
    e, w = e / HA, H * H / 12
    g = [(l + 0.5) ** 2 - 2 * r * c - 2 * e * r * r for r, c in zip(R, ch)]
    t = max(i for i in range(N) if g[i] < 0)
    y = [1e-30, 1e-30 * math.exp((l + 0.5) * H)]
    for i in range(2, t + 1):
        y.append(((2 + 10 * w * g[i - 1]) * y[-1] - (1 - w * g[i - 2]) * y[-2]) / (1 - w * g[i]))
    top = next((i for i in range(t + 2, N + 1) if R[i] * math.sqrt(-2 * e) > 28), N)
    q = [1e-30, 1e-30 * math.exp(math.sqrt(g[top]) * H)]
    for i in range(top - 2, t - 1, -1):
        q.append(((2 + 10 * w * g[i + 1]) * q[-1] - (1 - w * g[i + 2]) * q[-2]) / (1 - w * g[i]))
    y += [v * y[t] / q[-1] for v in q[-2::-1]] + [0.0] * (N - top)
    u = [v * math.sqrt(r) for v, r in zip(y, R)]
    n = math.sqrt(sum(v * v * r for v, r in zip(u, R)) * H)
    return [v / n for v in u]


def top(u):
    return R[max(range(N + 1), key=lambda i: u[i] * u[i])]


def atom(z, conf, steps=60, ch=None):
    ch = ch or [max(1.0, z / (1 + 0.8 * r * z ** (1 / 3)) ** 2) for r in R]
    old = {}
    for _ in range(steps):
        rho, new = [0.0] * (N + 1), {}
        for s, k in conf.items():
            n, l = int(s[0]), "spdf".index(s[1])
            e = level(z, n, l, ch)
            if e is None:
                e = -0.06
            new[s] = e
            u = wave(l, e, ch)
            rho = [p + k * v * v for p, v in zip(rho, u)]
        q, inner = 0.0, []
        for i in range(N + 1):
            d = rho[i] * R[i] * H
            inner.append(q + d / 2)
            q += d
        outer, p = [0.0] * (N + 1), 0.0
        for i in range(N, -1, -1):
            d = rho[i] * H
            outer[i] = p + d / 2
            p += d
        made = []
        for i, r in enumerate(R):
            x = 1.5 * ALPHA * (3 * rho[i] / (4 * math.pi ** 2 * r * r)) ** (1 / 3)
            made.append(max(1.0, z - inner[i] - r * outer[i] + r * x))
        ch = [0.6 * a + 0.4 * b for a, b in zip(ch, made)]
        if old and max(abs(new[s] - old[s]) for s in new) < 1e-3:
            break
        old = new
    return ch, new


if __name__ == "__main__":
    import sys
    CONF, field = shells(), None
    for z in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        field, e = atom(z, CONF[z])
        for s in ("2s", "2p", "3s", "3p", "3d", "4s", "4p", "4d", "5s", "5p"):
            if s not in e:
                e[s] = level(z, int(s[0]), "spdf".index(s[1]), field)
        size = max((top(wave("spdf".index(s[1]), e[s], field)), s) for s in CONF[z])
        print(z, round(size[0], 2), size[1], {s: v and round(v, 2) for s, v in e.items()}, flush=True)

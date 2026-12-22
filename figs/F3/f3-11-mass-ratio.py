"""F3, Chapter 11, fig:eig-mass-ratio. The tower of ex:eig-tower with a top floor of mass mu m.

M = m diag(1, 1, mu), K as in @eq:eig-tower, m = 0.200 kg, k = 800 N/m; the modes solve K a = omega^2 M a, found from
the symmetric matrix M^-1/2 K M^-1/2. (a) The three frequencies against mu from 0.25 to 3 (mode 1 solid, mode 2
dashed, mode 3 dotted). Asserted: 5.68, 15.46, 23.22 Hz at mu = 0.25; 4.48, 12.55, 18.14 Hz at mu = 1; 3.58, 11.36,
17.72 Hz at mu = 2; 3.06, 10.93, 17.62 Hz at mu = 3. Dots mark mu = 1 and mu = 2. (b) The size of the shift of the
top floor in each mode, with the largest shift of that mode scaled to 1: 1, 0.802, 0.445 at mu = 1 and 1, 0.471, 0.192
at mu = 2 (asserted). All three fall or stay as mu grows (asserted: mode 1 stays at 1 for mu >= 0.5, and modes 2 and 3
fall from mu = 1 on).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K = 0.200, 800.0
KM = K * np.array([[2.0, -1.0, 0.0], [-1.0, 2.0, -1.0], [0.0, -1.0, 1.0]])


def modes(mu):
    s = 1 / np.sqrt(M * np.array([1.0, 1.0, mu]))
    lam, v = np.linalg.eigh(s[:, None] * KM * s[None, :])
    a = s[:, None] * v
    top = [abs(a[2, i]) / np.abs(a[:, i]).max() for i in range(3)]
    return np.sqrt(lam) / (2 * math.pi), np.array(top)


for mu, want in ((0.25, (5.68, 15.46, 23.22)), (1, (4.48, 12.55, 18.14)), (2, (3.58, 11.36, 17.72)),
                 (3, (3.06, 10.93, 17.62))):
    assert np.allclose(np.round(modes(mu)[0], 2), want), (mu, modes(mu)[0])
assert np.allclose(np.round(modes(1)[1], 3), (1, 0.802, 0.445))
assert np.allclose(np.round(modes(2)[1], 3), (1, 0.471, 0.192))
MUS = np.linspace(0.25, 3, 221)
DATA = [modes(mu) for mu in MUS]
FR = np.array([d[0] for d in DATA])
TOP = np.array([d[1] for d in DATA])
assert np.allclose(TOP[MUS >= 0.5, 0], 1)
after = MUS >= 1
assert np.all(np.diff(TOP[after, 1]) < 0) and np.all(np.diff(TOP[after, 2]) < 0)
DASH = ("solid", "dashed", "dotted")

ALT = ("Two graphs against the mass ratio mu of the top floor, from 0.25 to 3. (a) The three mode frequencies in "
       "hertz. All three fall as mu grows: mode 1 from 5.7 to 3.1, mode 2 from 15.5 to 10.9 and mode 3 from 23.2 to "
       "17.6. Dots mark mu equal to 1, where they are 4.48, 12.55 and 18.14, and mu equal to 2. (b) The shift of the "
       "top floor in each mode, as a fraction of the largest shift in that mode. Mode 1 stays at 1; mode 2 falls "
       "from 0.80 at mu equal to 1 to 0.47 at 2, and mode 3 from 0.45 to 0.19.")


@figure("f3-11-mass-ratio", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def mass_ratio(a, b):
    f = ph.Frame(a, (0, 3), (0, 25), box=(0, 0, 3.6, 2.6))
    f.axes(r"\mu", "f", "", "Hz", xticks=[0, 1, 2, 3], yticks=[0, 5, 10, 15, 20, 25], over=0.25)
    for i in range(3):
        f.curve((MUS, FR[:, i]), color="ink", width=style.VECTOR, dash=DASH[i])
        a.label(f(3, FR[-1, i]), str(i + 1), pos="right", gap=3)
        for mu in (1, 2):
            f.point(mu, modes(mu)[0][i], color="accent", r=2.2)
    a.caption = "the frequencies"

    g = ph.Frame(b, (0, 3), (0, 1.1), box=(0, 0, 3.6, 2.6))
    g.axes(r"\mu", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], over=0.25)
    b.text(g(0, 1.1) + (0.1, 0.3), "top floor", pos="right")
    for i in range(3):
        g.curve((MUS, TOP[:, i]), color="ink", width=style.VECTOR, dash=DASH[i])
        b.label(g(3, TOP[-1, i]), str(i + 1), pos="right", gap=3)
        for mu in (1, 2):
            g.point(mu, modes(mu)[1][i], color="accent", r=2.2)
    b.caption = "the shift of the top floor"

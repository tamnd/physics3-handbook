"""F1, Chapter 4, fig:dan-string. A pulse on a string: a bump of Gaussian shape on a horizontal line. A short piece
at the top of the bump is drawn in the accent, with the tension F along the string at its two ends. The two pulls
have a part down, toward the line. An arrow over the pulse gives its speed v, and the mass per length mu is marked
on the flat part.
"""

import math

from phb.figlib import WIDE, figure, style

H, W, X0 = 0.55, 0.45, 2.0           # the height, the width and the centre of the bump, in inches
XA, XB = X0 - 0.3, X0 + 0.3          # the ends of the piece


def y(x):
    return H * math.exp(-((x - X0) / W) ** 2)


def dy(x):
    return -2 * (x - X0) / W**2 * y(x)


ALT = ("A horizontal string with a smooth bump in the middle. A short piece at the top of the bump is in the "
       "accent. At each end of the piece, a little above the string, an arrow marked F points away from it along the "
       "string, down and outward. Under the piece a short arrow in the accent points down to the flat line. "
       "Above the bump an arrow marked v points to the right. On the flat part at the left the string is marked "
       "mu.")


@figure("f1-04-string", size=(WIDE, 1.5), alt=ALT)
def string(c):
    xs = [i * 0.02 for i in range(0, 211)]
    c.path([(x, y(x)) for x in xs], color="ink", width=1.0)
    c.path([(x, y(x)) for x in xs if XA <= x <= XB], color="accent", width=2.0)
    for xe, s in ((XA, -1), (XB, 1)):
        d = (1, dy(xe))
        n = math.hypot(*d)
        u = (s * d[0] / n, s * d[1] / n)
        p0 = (xe - 0.09 * d[1] / n, y(xe) + 0.09 * d[0] / n)
        c.arrow(p0, (p0[0] + 0.5 * u[0], p0[1] + 0.5 * u[1]), width=style.VECTOR)
        c.label((p0[0] + 0.3 * u[0], p0[1] + 0.3 * u[1]), "F", pos="above", gap=3)
    c.arrow((X0, y(X0) - 0.08), (X0, 0.12), color="accent", width=style.VECTOR)
    c.arrow((X0 - 0.3, H + 0.25), (X0 + 0.45, H + 0.25), width=style.VECTOR)
    c.label((X0 + 0.45, H + 0.25), "v", pos="right", gap=2)
    c.label((0.5, 0.0), r"\mu", pos="above", gap=3)

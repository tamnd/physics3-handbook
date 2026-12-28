"""E3, Chapter 10, fig:dif-exr-corona. The Airy patterns of the droplets of a corona round the Moon
(exr:dif-corona).

Droplets d = 22.7 um across, each a round obstacle; by Babinet's principle its far pattern outside the direct light
is that of a round hole of the same size, I / I_0 = [2 J1(u) / u]^2 with u = pi d sin(theta) / lambda (airy of
_e3_10b), for lambda = 450 nm (series1, solid), 550 nm (series3, dashed) and 650 nm (series5, dotted), against the
angle theta from the middle of the Moon, 0 to 5 degrees in steps of 0.0025 degrees. The vertical axis is linear and
cut at 0.1, so that the rings show: the central peaks run off the top, and the curves are drawn only where
I / I_0 <= 0.1. A pale band from 0 to 0.26 degrees is the disc of the Moon (half its width of 0.52 degrees), named
in the key with the three colours.

Asserted: the first dark rings lie at 1.39, 1.69 and 2.00 degrees for blue, green and red (u = 3.8317). No angle is
printed in the figure, since the exercise asks for the blue one.
"""

import math

import numpy as np

from _e3_10b import J1_ZEROS, W, airy
from phb.figlib import figure, style
from phb.figlib import physics as ph

D = 22.7e-6
TOP = 0.1
CASES = [(450e-9, "series1", "solid"), (550e-9, "series3", "dashed"), (650e-9, "series5", "dotted")]
ZEROS = [math.degrees(math.asin(J1_ZEROS[0] * lam / (math.pi * D))) for lam, _, _ in CASES]
assert [round(z, 2) for z in ZEROS] == [1.39, 1.69, 2.00], ZEROS
TH = np.arange(0.0, 5.0 + 1e-9, 0.0025)

ALT = ("A graph of the irradiance relative to the centre against the angle from the middle of the Moon, from 0 to 5 "
       "degrees, for blue, green and red light, the vertical axis cut at 0.1. A pale band from 0 to 0.26 degrees "
       "marks the Moon. Each curve comes down steeply from the top, reaches zero at its first dark ring, rises to a "
       "low bright ring and falls to zero again. The blue curve has its dark rings closest to the middle and the "
       "red curve farthest out, at 2.0 degrees.")


@figure("e3-10-exr-corona", size=(W(0.75), 2.2), alt=ALT)
def exr_corona(c):
    f = ph.Frame(c, (0.0, 5.0), (0.0, TOP), box=(0, 0, 3.0, 2.0))
    c.region([f(0.0, 0.0), f(0.26, 0.0), f(0.26, TOP), f(0.0, TOP)], color="muted", k=0.85)
    f.axes(r"\theta", r"I/I_0", r"^\circ", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.05, 0.1], grid=False,
           over=0.12)
    for lam, col, dash in CASES:
        ys = airy(math.pi * D * np.sin(np.radians(TH)) / lam)
        # the parts of the curve below the cut, each closed at the cut by the crossing found by interpolation
        low = ys <= TOP
        i = 0
        while i < len(TH):
            if not low[i]:
                i += 1
                continue
            j = i
            while j + 1 < len(TH) and low[j + 1]:
                j += 1
            xs, vs = list(TH[i:j + 1]), list(ys[i:j + 1])
            if i > 0:
                t = (ys[i - 1] - TOP) / (ys[i - 1] - ys[i])
                xs.insert(0, TH[i - 1] + t * (TH[i] - TH[i - 1]))
                vs.insert(0, TOP)
            if j + 1 < len(TH):
                t = (ys[j] - TOP) / (ys[j] - ys[j + 1])
                xs.append(TH[j] + t * (TH[j + 1] - TH[j]))
                vs.append(TOP)
            f.curve((np.array(xs), np.array(vs)), color=col, width=style.CURVE, dash=dash)
            i = j + 1
    for k, (lam, col, dash) in enumerate(CASES):
        y = 0.088 - 0.014 * k
        c.segment(f(3.3, y), f(3.85, y), color=col, width=style.CURVE, dash=dash)
        c.label(f(3.92, y), rf"{round(lam * 1e9)}\ \mathrm{{nm}}", pos="right", gap=1)
    y = 0.088 - 0.014 * 3                                    # the band of the Moon, in the key
    c.region([f(3.3, y - 0.003), f(3.85, y - 0.003), f(3.85, y + 0.003), f(3.3, y + 0.003)], color="muted", k=0.85,
             edge="muted", width=style.CONSTR)
    c.text(f(3.92, y), "Moon", pos="right", gap=1)

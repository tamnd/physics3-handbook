"""E1, Chapter 13, fig:emw-windows. The fraction of the light from space that reaches the ground, against the
wavelength: a sketch.

The curve is drawn by hand from smooth steps, not computed from data, and the caption says so. It keeps the edges
named in sec:emw-spectrum: nothing below 300 nm (ozone, oxygen, nitrogen), the visible window to about 1 um, a few
narrow windows in the infrared (near 1.6, 2.2, 3.8 and 10 um), none from about 25 um to 1 cm (water vapour and
carbon dioxide), the radio window from 1 cm to 20 m, and nothing above (the ionosphere reflects it).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X0, X1 = -12.5, 3.0          # log10 of the wavelength in m


def step(x, x0, w):
    return 1 / (1 + math.exp(max(-60.0, min(60.0, -(x - x0) / w))))


def window(x, a, b, h, w=0.04):
    return h * step(x, a, w) * (1 - step(x, b, w))


def T(x):
    """The fraction that reaches the ground at log10(lambda/m) = x (a sketch)."""
    t = window(x, math.log10(320e-9), math.log10(1.0e-6), 0.85)
    for c0, half, h in ((1.6e-6, 0.03, 0.7), (2.2e-6, 0.03, 0.7), (3.8e-6, 0.04, 0.55)):
        t += window(x, math.log10(c0) - half, math.log10(c0) + half, h, 0.01)
    t += window(x, math.log10(8e-6), math.log10(13e-6), 0.65, 0.015)
    t += window(x, math.log10(1e-2), math.log10(20.0), 0.95, 0.06)
    return min(t, 1.0)


assert T(math.log10(100e-9)) < 0.01 and T(math.log10(550e-9)) > 0.8
assert T(math.log10(1e-4)) < 0.01 and T(math.log10(1.0)) > 0.9 and T(math.log10(1000.0)) < 0.01

BANDS = [("gamma", -12.5, -11), ("X-rays", -11, -8), ("UV", -8, math.log10(400e-9)),
         ("infrared", math.log10(700e-9), -3), ("microwaves", -3, math.log10(0.3)), ("radio", math.log10(0.3), 3)]
TICKS = [(-12, "1\\,\\mathrm{pm}"), (-9, "1\\,\\mathrm{nm}"), (-6, "1\\,\\mu\\mathrm{m}"), (-3, "1\\,\\mathrm{mm}"),
         (0, "1\\,\\mathrm{m}"), (3, "1\\,\\mathrm{km}")]

ALT = ("A graph of the fraction of light from space that reaches the ground, from 0 to 1, against the wavelength on a "
       "log scale from 1 picometre to 1 kilometre. The band names gamma, X-rays, UV, infrared, microwaves and radio "
       "run along the top, with visible light marked as a thin strip between UV and infrared. The curve is zero up to "
       "300 nanometres, then rises to a high window over the visible to about 1 micrometre, has a few narrow spikes "
       "in the infrared, is zero again from tens of micrometres to 1 centimetre, rises to a broad radio window from 1 "
       "centimetre to 20 metres, and falls to zero again beyond it. Labels under the zero parts name what blocks "
       "the light: ozone, oxygen and nitrogen; water vapour and carbon dioxide; the ionosphere.")


@figure("e1-13-windows", size=(FULL, 2.3), aspect="auto", alt=ALT)
def windows(c):
    c.view(-0.6, 7.2, -1.15, 2.55)
    fr = ph.Frame(c, (X0, X1), (0, 1), box=(0, 0, 6.6, 1.6))
    fr.axes("\\lambda", "", "", "", xticks=[t for t, _ in TICKS], yticks=(0, 0.5, 1),
            xticklabels=[s for _, s in TICKS], grid=False)
    xs = np.linspace(X0, X1, 1200)
    pts = fr.pts(xs, [T(x) for x in xs])
    c.region([fr(X0, 0)] + list(pts) + [fr(X1, 0)], color="series1", k=0.8)
    c.path(pts, color="series1", width=style.CURVE)
    for name, a, b in BANDS:
        c.segment(fr(a, 1.12), fr(b, 1.12), color="muted", width=style.CONSTR)
        c.tick(fr(a, 1.12), (0, 1), length=3, color="muted")
        c.text(fr((a + b) / 2, 1.12), name, pos="above", size="small")
    va, vb = math.log10(400e-9), math.log10(700e-9)
    c.region([fr(va, 1.06), fr(vb, 1.06), fr(vb, 1.18), fr(va, 1.18)], color="ink", k=0.4)
    c.text(fr(va - 0.15, 0.8), "visible", pos="left", size="small")
    for x, words in ((-9.75, "ozone, oxygen, nitrogen"), (-3.3, "water vapour, carbon dioxide"),
                     (2.2, "ionosphere")):
        c.text(fr(x, 0) + np.array([0, -0.45]), words, pos="below", size="small")

"""M2, Chapter 12, fig:itf-harbour. The example of the text: a swell of period T = 10 s on water h = 10 m deep has the
wavelength lambda = 92.4 m from omega^2 = g k tanh(k h) (Chapter 10, without the surface tension). It arrives
straight on at a harbour mouth a = 200 m wide in a straight breakwater. The model: each point of the mouth is a source
(Huygens), the water is 10 m deep everywhere, the walls and the shore do not reflect (huygens() in _m2_12e). The
picture is the wave at one time, seen from above, to scale: outside, the straight crests of the swell; inside, the
crests (where the wave is above its mean level) shaded by the amplitude compared with the largest amplitude at the same
distance from the mouth: dark above 0.5, light from 0.15 to 0.5. The dashed rays are the first zeros far away,
sin(theta) = lambda/a = 0.462, theta = 27.5 deg; the far pattern holds beyond about a^2/lambda = 430 m."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

from _m2_12e import bands, huygens, rel_to_ring, water_wavelength

ALT = ("A top view of a harbour, to scale, with a scale bar of 200 metres. A straight breakwater crosses the picture "
       "with a mouth 200 metres wide in the middle. Below it, in the open sea, straight crests of the swell arrive "
       "head on. Above it, inside the harbour, the crests spread out from the mouth as arcs. The arcs are dark in a "
       "fan straight ahead, fade toward the sides, and break near two dashed lines that leave the mouth at 27.5 "
       "degrees on each side of the straight-ahead line.")

T, HD, A = 10.0, 10.0, 200.0
LAM = water_wavelength(T, HD)
assert abs(LAM - 92.37) < 0.01
TH = math.degrees(math.asin(LAM / A))
assert abs(TH - 27.51) < 0.01
X, Y, Y0 = 760.0, 900.0, -280.0


@figure("m2-12-harbour", size=(FULL, 3.1), alt=ALT)
def harbour(c):
    k = 2 * math.pi / LAM
    n = 40
    top = rel_to_ring(A, LAM, math.hypot(X, Y) + 5, n=n)

    def val(xs, y):
        psi = huygens(xs, np.full_like(xs, y), A, LAM, n)
        rel = np.abs(psi) / np.sqrt(top(np.hypot(xs, y)))
        return np.where(psi.real > 0, rel, -1.0)
    bands(c, val, -X, X, 4.0, Y, [0.15, 0.5], [tint("accent", 0.8), tint("accent", 0.45)], rows=180, cols=401)
    # the swell outside: crests where cos(k y) > 0, the same phase as the sources in the mouth at y = 0
    bands(c, lambda xs, y: np.full_like(xs, math.cos(k * y)), -X, X, Y0, -4.0, [0.0],
          [tint("accent", 0.45)], rows=60, cols=3)
    for x0, x1 in ((-X, -A / 2), (A / 2, X)):
        c.path([(x0, -14), (x1, -14), (x1, 14), (x0, 14)], color="ink", width=style.VECTOR, closed=True, fill="light")
    for s in (1, -1):
        t = math.radians(s * TH)
        c.path([(0, 0), (Y * math.tan(t), Y)], color="ink", width=style.CTRL, dash="dashed")
    c.label((Y * math.tan(math.radians(TH)), Y), "27.5^\\circ", pos="above", gap=2)
    c.path([(0, 0), (0, Y)], color="muted", width=style.CONSTR)
    c.text((-X, Y0), "open sea", pos="above right", gap=3)
    c.text((-X + 10, Y), "harbour", pos="below right", gap=4)
    c.text((-X + 10, 14), "breakwater", pos="above right", gap=3)
    c.path([(X - 230, Y0 + 40), (X - 30, Y0 + 40)], color="ink", width=style.VECTOR)
    for x in (X - 230, X - 30):
        c.tick((x, Y0 + 40), (0, 1), length=4)
    c.label((X - 130, Y0 + 40), "200\\ \\mathrm{m}", pos="above", gap=3)

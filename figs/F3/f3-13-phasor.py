"""F3, Chapter 13, fig:sod-phasor. The complex amplitude as a turning arrow, and its shadow on the real axis.

The oscillator of ex:sod-steady: omega0 = 20 1/s, gamma = 2 1/s, drive frequency 16 1/s. Both arrows are divided by
F0/m. (a) The complex plane at the moment omega t = 50 degrees: the drive arrow e^{i omega t} of length 1 (muted)
and the response arrow k x~ e^{i omega t} / F0 = omega0^2 x~ e^{i omega t} / (F0/m) of length 2.538 (accent), at
50 - 23.962 = 26.04 degrees, with the lag phi marked between them. (b) The real parts against the time from 0 to
0.8 s: cos(16 t) (muted) and 2.538 cos(16 t - phi) (accent), with dots at the peaks near 0.39 s, at 2 pi/16 =
0.3927 s and (2 pi + phi)/16 = 0.4188 s.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0, G, W = 20.0, 2.0, 16.0
_z = W0 ** 2 / complex(W0 ** 2 - W ** 2, 2 * G * W)
R, PHI = abs(_z), -math.atan2(_z.imag, _z.real)
TH = math.radians(50.0)
T1, T2 = 2 * math.pi / W, (2 * math.pi + PHI) / W

assert (round(R, 3), round(math.degrees(PHI), 3)) == (2.538, 23.962)
assert round((T2 - T1) * 1e3, 1) == 26.1 and (round(T1, 4), round(T2, 4)) == (0.3927, 0.4188)

ALT = ("(a) The complex plane with the real axis across and the imaginary axis up. Two arrows start at the origin: "
       "a short grey arrow of length 1 at 50 degrees above the real axis, and a longer coloured arrow of length "
       "about 2.5 at about 26 degrees, behind it. An arc between them is marked phi. (b) Two cosines against the "
       "time from 0 to 0.8 seconds: a grey one between plus and minus 1 and a coloured one between plus and minus "
       "2.5, which reaches each peak a little later than the grey one. Dots mark one peak of each near 0.4 seconds.")


@figure("f3-13-phasor", size=(FULL, 2.3), panels=2, ratios=(1, 1.3), alt=ALT)
def phasor(a, b):
    f = ph.Frame(a, (-1.0, 3.0), (-0.6, 2.2))
    f.axes("\\mathrm{Re}", "\\mathrm{Im}", xticks=[1, 2], yticks=[1, 2], xat=0, yat=0, grid=False)
    o = f(0, 0)
    a.arrow(o, f(math.cos(TH), math.sin(TH)), color="muted", label="1", pos="left")
    a.arrow(o, f(R * math.cos(TH - PHI), R * math.sin(TH - PHI)), color="accent", label="2.54", pos="above")
    a.arc(o, 0.55, math.degrees(TH - PHI), math.degrees(TH), color="ink", width=style.CTRL)
    a.label(f(0.62 * math.cos(TH - PHI / 2), 0.62 * math.sin(TH - PHI / 2)), "\\varphi", pos="right")
    a.caption = "the turning arrows"

    g = ph.Frame(b, (0, 0.8), (-3, 3), box=(0, 0, 3.0, 1.6))
    g.axes("t", "", "s", "", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[-2, -1, 0, 1, 2], grid=False)
    b.segment(g(0, 0), g(0.8, 0), color="muted", width=style.CONSTR)
    g.curve(lambda t: math.cos(W * t), 0, 0.8, color="muted", n=400)
    g.curve(lambda t: R * math.cos(W * t - PHI), 0, 0.8, color="accent", n=400)
    g.point(T1, 1.0, color="muted")
    g.point(T2, R, color="accent")
    b.caption = "the shadows on the real axis"

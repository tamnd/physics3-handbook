"""E3, Chapter 8, fig:coh-interferogram. A SIMULATED example of Fourier transform spectroscopy, not measured data.

The spectrum: two Gaussian bands, s(sigma) = sum of A exp(-4 ln 2 (sigma - sigma0)^2 / w^2), with
sigma0 = 1000 cm^-1, w = 40 cm^-1 (full width at half height), A = 1, and sigma0 = 1700 cm^-1, w = 20 cm^-1, A = 0.6.

The interferogram, the part that changes with x (eq:coh-interferogram without the mean), up to the factor 2 I_1:
    F(x) = integral of s(sigma) cos(2 pi sigma x) d sigma
         = sum of A w sqrt(pi / (4 ln 2)) exp(-(pi w x)^2 / (4 ln 2)) cos(2 pi sigma0 x)
(the closed form is checked against a numerical integral, asserted), sampled every 0.6328 um of path (the fringes of
a helium-neon laser) from x = -0.1 to 0.1 cm: 3161 samples. Gaussian noise of 0.5 percent of the peak F(0) is added
(numpy default_rng, seed 8).

(a) F / F(0) against x, the samples joined by a line, shown from -0.03 to 0.03 cm (the middle of the scan) so that
the burst at x = 0 and the wiggles on both sides can be seen; beyond about 0.03 cm the wiggles are smaller than the
noise.

(b) The spectrum computed back from the samples by the cosine transform eq:coh-inverse, as a sum,
    s(sigma) = 2 dx sum over k of F(x_k) cos(2 pi sigma x_k)     (dx = 0.6328 um, all samples from -0.1 to 0.1 cm),
from 600 to 2200 cm^-1 in steps of 0.5 cm^-1: a solid line over the true spectrum (shaded). Both are in units of the
peak of the true spectrum (1 at 1000 cm^-1), and the recovered peak is within 2 percent of 1 (asserted). The recovered
peaks lie within 2 cm^-1 of 1000 and 1700 cm^-1 (asserted). A dashed line is the same sum over the middle of the scan
only, |x| <= 0.01 cm: the scan is 10 times shorter, so the bands come out broader and lower (the 1700 cm^-1 band
about 3 times wider at half height than the true one, asserted).
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

LN2 = math.log(2)
BANDS = [(1000.0, 40.0, 1.0), (1700.0, 20.0, 0.6)]          # sigma0 (cm^-1), FWHM (cm^-1), height
DX = 0.6328e-4                                              # cm
XMAX = 0.1                                                  # cm
NK = int(round(XMAX / DX))
XK = DX * np.arange(-NK, NK + 1)
SEED = 8


def spectrum(sig):
    sig = np.asarray(sig, float)
    return sum(a * np.exp(-4 * LN2 * (sig - s0) ** 2 / w ** 2) for s0, w, a in BANDS)


def interferogram(x):
    x = np.asarray(x, float)
    return sum(a * w * math.sqrt(math.pi / (4 * LN2)) * np.exp(-(math.pi * w * x) ** 2 / (4 * LN2))
               * np.cos(2 * math.pi * s0 * x) for s0, w, a in BANDS)


F0 = float(interferogram(0.0))
FK = interferogram(XK) + np.random.default_rng(SEED).normal(0.0, 0.005 * F0, XK.size)


def recover(sig, xlim=XMAX):
    """The cosine transform of the noisy samples with |x| <= xlim, at the wavenumbers sig."""
    m = np.abs(XK) <= xlim + 1e-12
    return 2 * DX * np.cos(2 * math.pi * np.outer(sig, XK[m])) @ FK[m]


SIG = np.arange(600.0, 2200.01, 0.5)
TRUE = spectrum(SIG)
REC = recover(SIG)
SHORT = recover(SIG, 0.01)


def peak_near(s, s0):
    m = np.abs(SIG - s0) < 60
    return float(SIG[m][np.argmax(s[m])])


def fwhm_near(s, s0):
    m = np.abs(SIG - s0) < 150
    sub, sg = s[m], SIG[m]
    top = sub.max()
    above = sg[sub >= top / 2]
    return float(above.max() - above.min())


# ---------------------------------------------------------------------------------------------- checks
assert XK.size == 3161 and abs(XK[-1] - XMAX) < DX
_sg = np.arange(0.0, 3000.0, 0.05)
for _x in (0.0, 0.001, 0.0123):
    _num = float(np.sum(spectrum(_sg) * np.cos(2 * math.pi * _sg * _x)) * 0.05)
    assert abs(_num - float(interferogram(_x))) < 1e-6 * F0, _x
assert round(F0, 2) == 55.35
assert abs(peak_near(REC, 1000.0) - 1000.0) <= 2 and abs(peak_near(REC, 1700.0) - 1700.0) <= 2
assert abs(float(REC.max()) - 1.0) < 0.02
assert fwhm_near(SHORT, 1700.0) > 3 * 20.0 * 0.9 and fwhm_near(REC, 1700.0) < 1.2 * 20.0
assert float(SHORT.max()) < 0.9 * float(REC.max())

ALT = ("Two graphs of a simulated example, not measured data. (a) An interferogram against the path difference x "
       "from minus 0.03 to 0.03 centimetre: a strong burst of fast fringes at x = 0, between minus 1 and 1, with "
       "smaller wiggles on both sides that die away, and a little noise. (b) The spectrum against the wavenumber "
       "from 600 to 2200 per centimetre. The true spectrum is shaded: a band at 1000 per centimetre of height 1 "
       "and a narrower band at 1700 of height 0.6. The spectrum computed from the full scan, a solid line, lies "
       "on top of it. A dashed line from a scan 10 times shorter shows the same two bands broader and lower.")


@figure("e3-08-interferogram", size=(W(1.0), 3.3), panels=2, cols=1, share=False, alt=ALT)
def interferogram_fig(a, b):
    # ------------------------------------------------------------------------------------- (a) the interferogram
    xa = 0.03
    f = ph.Frame(a, (-xa, xa), (-1.05, 1.05), box=(0, 0, 5.4, 1.5))
    f.axes(r"x\;(\mathrm{cm})", r"F/F(0)", xticks=[-0.03, -0.02, -0.01, 0, 0.01, 0.02, 0.03],
           yticks=[-1, -0.5, 0, 0.5, 1], grid=False, xat=-1.05)
    a.segment(f(-xa, 0), f(xa, 0), color="muted", width=style.CONSTR)
    m = np.abs(XK) <= xa + 1e-12
    f.curve((XK[m], FK[m] / F0), color="accent", width=0.5)
    a.text(f(xa, 1.0), "simulated", pos="left", gap=0, color="muted")
    a.caption = "the interferogram"
    # ------------------------------------------------------------------------------------- (b) the spectrum
    g = ph.Frame(b, (600, 2200), (-0.15, 1.1), box=(0, 0, 5.4, 1.4))
    g.axes(r"\sigma\;(\mathrm{cm}^{-1})", r"s", xticks=[600, 1000, 1400, 1800, 2200], yticks=[0, 0.5, 1],
           grid=False, xat=-0.15)
    b.segment(g(600, 0), g(2200, 0), color="muted", width=style.CONSTR)
    b.region(list(g.pts(SIG, TRUE)) + [g(2200, 0), g(600, 0)], color="accent", k=0.7)
    g.curve((SIG, SHORT), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((SIG, REC), color="accent", width=style.CURVE)
    for i, (txt, kw) in enumerate([("true spectrum", None), (r"scan to $0.1$ cm", dict(color="accent")),
                                   (r"scan to $0.01$ cm", dict(color="ink", dash="dashed"))]):
        y = 1.0 - 0.2 * i
        p, q = g(1880, y), g(1990, y)
        if kw is None:
            b.region([p + (0, -0.05), q + (0, -0.05), q + (0, 0.05), p + (0, 0.05)], color="accent", k=0.7)
        else:
            b.segment(p, q, width=style.CURVE if kw.get("dash") is None else style.VECTOR, **kw)
        b.text(q, txt, pos="right", gap=3)
    b.caption = "the spectrum computed back"

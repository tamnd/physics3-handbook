"""Q1, Chapter 8, fig:bhr-lab-spectra. The two simulated spectra of the sample record of lab:bhr-sun-and-flame, as the
model camera of Chapter 1 sees them. The sensor row runs from 1000 px to 3000 px in steps of 0.25 px, each pixel at
the model wavelength lab_lambda of _q1_01. (a) Sunlight from white paper: the Kitt Peak flux atlas of Kurucz (2005,
data/A1/solar-spectrum/extract/atlas.csv) times a black body at 5772 K and the camera response of _q1_01, per pixel,
blurred by a Gaussian of FWHM 6 px. (b) A candle flame with salt: a black body at 1700 K (the soot) times the camera
response, and the D lines at their NIST wavelengths (data/Q1/nist-flame-lines) with intensities 2 to 1, blurred the
same way; the height of the D peak against the soot is a choice of the sketch. Both rows are drawn against the model
wavelength and scaled to 1 at their highest point. The program checks the peak of the sunlit row, the depths of the
four dips at the resolution of the model (Section 8, Doubts) and the single peak of the flame.
"""

import csv
import math
import os

import numpy as np
from _q1_01 import camera_response, lab_lambda, lab_pixel, planck_lambda, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels against the wavelength from 420 to 680 nm. Panel a: the brightness of the sunlit paper, a broad hump"
       " that rises steeply from the left, is highest near 480 nm, falls slowly to 600 nm and steeply above 640 nm. "
       "Four shallow dips are marked: H beta at 486 nm, Mg b at 517 nm, Na D at 589 nm and H alpha at 656 nm. Panel b:"
       " the brightness of the candle flame with salt, a low curve that rises towards the red and falls above 640 nm, "
       "with one tall narrow peak at 589 nm labelled Na D.")

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "A1", "solar-spectrum", "extract")
with open(os.path.join(SRC, "atlas.csv")) as f:
    ATLAS = np.array([(float(r["wl_air_nm"]), float(r["residual_flux"]))
                      for r in csv.DictReader(ln for ln in f if not ln.startswith("#"))])
PX = np.arange(1000, 3000, 0.25)
LAM = np.array([lab_lambda(x) for x in PX])
DL = np.gradient(LAM, PX)
SIG = 6.0 / (2 * math.sqrt(2 * math.log(2))) / 0.25
KER = np.exp(-0.5 * (np.arange(-60, 61) / SIG) ** 2)
KER /= KER.sum()


def blur(y: np.ndarray) -> np.ndarray:
    return np.convolve(y, KER, mode="same")


CONT = np.array([planck_lambda(lam * 1e-9, 5772.0) * camera_response(lam) for lam in LAM]) * DL
SUN = blur(np.interp(LAM, ATLAS[:, 0], ATLAS[:, 1], left=1, right=1) * CONT)
RATIO = SUN / blur(CONT)
SUN = SUN / SUN.max()
NA = {r["obs_wl_air_nm"]: float(r["obs_wl_air_nm"]) for r in rows("nist-flame-lines", "flame-lines")}
D2, D1 = NA["588.995095"], NA["589.592424"]
SOOT = np.array([planck_lambda(lam * 1e-9, 1700.0) * camera_response(lam) for lam in LAM]) * DL
LINES = np.zeros_like(PX)
for lam, w in ((D2, 2.0), (D1, 1.0)):
    LINES[np.argmin(np.abs(PX - lab_pixel(lam)))] += w
FLAME = blur(SOOT / SOOT.max() * 0.25 + LINES / blur(LINES).max())
FLAME = FLAME / FLAME.max()
DIPS = [(r"\mathrm{H}\beta", 486.135), (r"\mathrm{Mg\,b}", 517.0), (r"\mathrm{Na\,D}", 589.2),
        (r"\mathrm{H}\alpha", 656.279)]


def at(lam: float, y: np.ndarray, width: float = 1.0) -> tuple[float, float]:
    """The lowest point of y within width nm of lam, as (wavelength, value)."""
    m = np.abs(LAM - lam) < width
    i = np.argmin(np.where(m, y, np.inf))
    return float(LAM[i]), float(y[i])


VIEW = (LAM > 420) & (LAM < 680)
assert 470 < LAM[VIEW][np.argmax(SUN[VIEW])] < 490
assert [f"{at(lam, RATIO)[1]:.2f}" for _, lam in DIPS] == ["0.72", "0.75", "0.86", "0.72"]
assert abs(LAM[np.argmax(FLAME)] - 589.2) < 0.5
assert 620 < LAM[VIEW][np.argmax(SOOT[VIEW])] < 645


def panel(c, y, top):
    g = ph.Frame(c, (420, 680), (0, 1.1), box=(0, 0, 4.4, 2.4))
    g.axes(r"\lambda", "", "nm", "", xticks=[450, 500, 550, 600, 650], yticks=[0, 0.5, 1], grid=False,
           over=(0.3, 0.3))
    c.curve([g(lam, v) for lam, v in zip(LAM[VIEW], y[VIEW])], color="ink", width=style.CURVE)
    c.text(g(420, 1.1) + (0, 0.3), top, pos="right", gap=4, size="footnotesize")
    return g


@figure("q1-08-lab-spectra", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def lab_spectra(a, b):
    g = panel(a, SUN, "brightness")
    for name, lam in DIPS:
        x, v = at(lam, SUN)
        if lam > 650:                                   # above the dip, right of the curve
            a.segment(g(x, v + 0.04), g(x, v + 0.3), color="accent", width=style.CTRL)
            a.label(g(x, v + 0.3), name, pos="right", size="footnotesize", gap=1.5, color="accent")
            continue
        drop = 0.34 if lam == 517.0 else 0.16          # Mg b lower, so that it clears H beta
        a.segment(g(x, v - 0.04), g(x, v - drop), color="accent", width=style.CTRL)
        a.label(g(x, v - drop), name, pos="below", size="footnotesize", gap=1.5, color="accent")
    a.caption = "sunlit paper"
    h = panel(b, FLAME, "brightness")
    b.label(h(LAM[np.argmax(FLAME)], 1.0), r"\mathrm{Na\,D}", pos="right", size="footnotesize", gap=3)
    b.caption = "candle with salt"

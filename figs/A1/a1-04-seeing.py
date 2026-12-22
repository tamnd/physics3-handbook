"""A1, Chapter 4, fig:tel-seeing. A computed model of the image of a star through the air: (a) with no air, (b) one
short exposure, (c) the sum of 100 short exposures, (d) one short exposure with adaptive optics.

The model: a telescope of diameter D = 10 r0, where r0 is the Fried parameter of the air (Fried 1966). The phase of
the light over the opening is a random screen with the Kolmogorov spectrum, power as f^(-11/3), made by the fast
Fourier transform on a grid of 512 by 512 points with the opening 96 points across, and scaled so that the mean
square difference of the phase between points r0 apart is 6.88 rad^2, the definition of r0. The image is the square
of the Fourier transform of the light over the opening. The adaptive optics of (d) removes from each screen the
Fourier components longer than two actuator spacings, with one actuator for each r0 across the opening (10 across);
what is left is the fine structure the mirror cannot follow. The screens come from a fixed seed.

Each panel is scaled to its own brightest point and filled at 0.01, 0.05, 0.15, 0.3, 0.5 and 0.8 of it, darker for more
light; the panels run to 16 lambda/D from the middle. The program checks the model: the width at half the peak of
the long exposure is between 0.7 and 1.2 lambda/r0 (about lambda/r0, as the text says), and the peak of the image
with adaptive optics is between 0.5 and 0.9 of the peak with no air, against less than 0.03 for the long exposure.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

N, DPIX, R0 = 512, 96, 9.6                     # grid, opening and r0 in grid points
PIX = DPIX / N                                 # one point of the image in units of lambda/D
WIN = 16.0                                     # half width of the panels, lambda/D
LEVELS = (0.01, 0.05, 0.15, 0.3, 0.5, 0.8)

rng = np.random.default_rng(20261222)
fx = np.fft.fftfreq(N)
FX, FY = np.meshgrid(fx, fx)
F = np.hypot(FX, FY)
F[0, 0] = 1.0
AMP = F ** (-11 / 6)
AMP[0, 0] = 0.0
LOW = F < 1 / (2 * R0)                         # the components the mirror follows: longer than two spacings of r0
yy, xx = np.mgrid[0:N, 0:N] - N / 2
OPEN = (np.hypot(xx, yy) <= DPIX / 2).astype(float)


def screens(m):
    out = []
    for _ in range(m):
        c = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) * AMP
        out.append(c)
    return out


def phase(c):
    return np.real(np.fft.ifft2(c)) * N


CS = screens(101)
lag = int(round(R0))
d2 = np.mean([np.mean((phase(c) - np.roll(phase(c), lag, axis=1)) ** 2) for c in CS[:20]])
SCALE = math.sqrt(6.88 / d2 * (lag / R0) ** (5 / 3))  # the structure function grows as r^(5/3)


def image(ph_):
    e = OPEN * np.exp(1j * ph_)
    return np.fft.fftshift(np.abs(np.fft.fft2(e)) ** 2)


PERFECT = image(np.zeros((N, N)))
SHORT = image(SCALE * phase(CS[0]))
LONG = sum(image(SCALE * phase(c)) for c in CS[1:]) / 100
AO = image(SCALE * phase(np.where(LOW, 0, CS[0])))
P0 = PERFECT.max()


def fwhm(img):
    r = np.hypot(xx, yy).ravel()
    v = img.ravel()
    bins = np.arange(0, N / 2)
    prof = np.array([v[(r >= b) & (r < b + 1)].mean() for b in bins])
    half = prof[0] / 2
    j = np.argmax(prof < half)
    return 2 * j * PIX                          # in lambda/D


W_LONG = fwhm(LONG) / (DPIX / R0)              # in lambda/r0
STREHL_AO, PEAK_LONG = AO.max() / P0, LONG.max() / P0
assert 0.7 < W_LONG < 1.2, W_LONG
assert 0.5 < STREHL_AO < 0.9 and PEAK_LONG < 0.03, (STREHL_AO, PEAK_LONG)

ALT = ("A computed model, four square panels of the image of one star, each scaled to its own brightest point and "
       "drawn in ink on white. a, with no air: a tiny round spot in the middle with a faint ring. b, one short exposure through the "
       "air: a cloud of small speckles spread over about ten times the width of the spot. c, a hundred short "
       "exposures added: one smooth blur as wide as the cloud. d, one short exposure with adaptive optics: a "
       "sharp spot almost as small as in a, with a few faint specks around it.")


def panel(c, img, caption):
    top = img.max()
    n0 = N // 2

    def f(x, y):
        if max(abs(x), abs(y)) > WIN - 0.05:      # zero on the edge of the panel, so that each contour closes inside it
            return 0.0
        i, j = x / PIX + n0, y / PIX + n0
        i0, j0 = int(i), int(j)
        a, b = i - i0, j - j0
        v = (img[j0, i0] * (1 - a) * (1 - b) + img[j0, i0 + 1] * a * (1 - b) + img[j0 + 1, i0] * (1 - a) * b
             + img[j0 + 1, i0 + 1] * a * b)
        return v / top

    c.path([(-WIN, -WIN), (WIN, -WIN), (WIN, WIN), (-WIN, WIN)], color="muted", width=style.CONSTR, closed=True)
    for j, lev in enumerate(LEVELS):
        for poly in ph.contour(f, (-WIN, WIN, -WIN, WIN), lev, n=150):
            if len(poly) > 3:
                c.path(poly, color=None, closed=True, fill=tint("ink", 0.88 - 0.15 * j))
    c.caption = caption


@figure("a1-04-seeing", size=(5.2, 1.75), panels=4, alt=ALT)
def seeing(a, b, c, d):
    panel(a, PERFECT, "no air")
    panel(b, SHORT, "short exposure")
    panel(c, LONG, "100 exposures")
    panel(d, AO, "adaptive optics")
    a.path([(-WIN + 2, -WIN + 2.5), (-WIN + 12, -WIN + 2.5)], color="accent", width=1.0)
    a.label((-WIN + 7, -WIN + 2.5), r"10\,\lambda/D", pos="above", gap=1.5)

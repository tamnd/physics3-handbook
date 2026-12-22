"""A1, Chapter 5, fig:spc-lab-lamps. SIMULATED spectra of lab:spc-dvd-spectroscope as the model phone sees them, not
measurements, each against the wavelength from 400 to 700 nm and scaled to its own maximum: (a) a low-pressure
sodium lamp (the D lines of the NIST ASD, data/A1/nist-lines) and a model of a high-pressure sodium lamp, whose light
lies in a blue and a stronger red wing of the self-reversed D lines (Nijdam and others 2022, section 2.2.1); (b) a white LED (the model of Q1); (c) the blue sky, from the Kitt Peak atlas of the Sun
(data/A1/solar-spectrum, Kurucz 2005) times a blackbody at T_SUN = 5772 K and lambda^-4, smoothed to the 1 nm width of a
line of the phone. Each curve is multiplied by the camera response of the model. A strip of the colours of the
wavelengths runs along the bottom axis.

The program checks the wavelengths of the lines and dips that the labels, the caption and the alt text name.
"""

import numpy as np

import _a1_05 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L0, L1 = 400.0, 700.0
WL = np.arange(L0, L1 + 0.01, 0.05)
NA_LO = k.sodium_low(WL) * k.camera_response(WL)
NA_HI = k.sodium_high(WL) * k.camera_response(WL)
LED = k.led(WL) * k.camera_response(WL)
_, SKY = k.sky(WL)
NA_LO, NA_HI, LED = NA_LO / NA_LO.max(), NA_HI / NA_HI.max(), LED / LED.max()
SKY = SKY / SKY.max()


def local_min(y, lo, hi):
    m = (WL > lo) & (WL < hi)
    return float(WL[m][np.argmin(y[m])])


def local_max(y, lo, hi):
    m = (WL > lo) & (WL < hi)
    return float(WL[m][np.argmax(y[m])])


DIPS = {"F": local_min(SKY, 484, 488), "b": local_min(SKY, 515, 520), "D": local_min(SKY, 587, 591),
        "C": local_min(SKY, 654, 658)}
assert [round(v) for v in DIPS.values()] == [486, 517, 589, 656]
WINGS = (local_max(NA_HI, 575, 589), local_max(NA_HI, 589, 605))
assert round(WINGS[0]) == 584 and round(WINGS[1]) == 596
assert float(np.interp(WINGS[1], WL, NA_HI)) > float(np.interp(WINGS[0], WL, NA_HI))
assert round(local_max(NA_LO, 585, 593)) == 589 and round(local_max(LED, 430, 480)) == 452
assert round(local_max(SKY, 400, 700)) == 451

ALT = ("Three simulated spectra, not measurements, each against the wavelength from 400 to 700 nm with a colour strip "
       "from violet to red along the bottom. Top: a low-pressure sodium lamp gives one narrow line at 589 nm; a "
       "high-pressure sodium lamp, dashed, gives a broad hump from about 570 to 610 nm with a dip in the middle "
       "at 589 nm between two peaks near 584 and 596 nm, the red one higher, and small lines near 569 and 616 nm. Middle: a white LED "
       "gives a narrow blue peak at 452 nm and a broad yellow band. Bottom: the blue sky gives a continuous "
       "spectrum, highest near 450 nm and falling to the red, with dark dips marked F at 486, b at 517, D at 589 "
       "and C at 656 nm.")


def panel(c, y0, label):
    g = ph.Frame(c, (L0, L1), (0, 1.12), box=(0, y0, 10.0, y0 + 1.7))
    g.axes("", "", "", "", xticks=[400, 450, 500, 550, 600, 650, 700],
           xticklabels=["", "", "", "", "", "", ""], yticks=[], grid=False)
    c.text(g(L0, 1.12) + (0.15, 0.0), label, pos="right")
    return g


@figure("a1-05-lab-lamps", size=(FULL, 3.6), aspect="auto", alt=ALT)
def lamps(c):
    ga = panel(c, 4.8, "(a) sodium street lamps")
    ga.curve((WL, NA_LO), color="ink", width=style.CTRL)
    ga.curve((WL, NA_HI * 0.9), color="ink", width=style.CTRL, dash="dashed")
    c.text(ga(589.3, 1.0), "low pressure", pos="left", gap=6)
    c.text(ga(612, 0.45), "high pressure (model)", pos="right", gap=6)

    gb = panel(c, 2.55, "(b) white LED")
    gb.curve((WL, LED), color="ink", width=style.CTRL)

    gc = panel(c, 0.3, "(c) blue sky")
    gc.curve((WL, SKY), color="ink", width=style.CTRL)
    for name, w in DIPS.items():
        y = float(np.interp(w, WL, SKY))
        sgn = 1 if name in ("C", "D") else -1   # the dips C and D sit low: their marks go above the curve
        c.segment(gc(w, y + sgn * 0.04), gc(w, y + sgn * 0.17), color="accent", width=0.6)
        c.label(gc(w, y + sgn * 0.17), r"\mathrm{" + name + "}", pos="above" if sgn > 0 else "below",
                color="accent", gap=1.5)
    # the strip of colours and the wavelength axis
    for w in np.arange(L0, L1, 2.0):
        c.polygon([gc(w, 0) + (0, -0.32), gc(w + 2, 0) + (0, -0.32), gc(w + 2, 0) + (0, -0.08),
                   gc(w, 0) + (0, -0.08)], fill=k.lab_colour(w + 1), color=None)
    for w in (400, 450, 500, 550, 600, 650, 700):
        c.label(gc(w, 0) + (0, -0.32), str(w), pos="below", size="footnotesize", gap=2.6)
    c.label(gc(L1, 0) + (0.25, -0.2), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)

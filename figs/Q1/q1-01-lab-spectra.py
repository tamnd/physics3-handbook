"""Q1, Chapter 1, fig:cri-lab-spectra. SIMULATED spectra of a white LED and of a filament bulb at 2800 K as a
model of a phone camera sees them (led_spectrum, planck_lambda and camera_response of _q1_01), each scaled to its
maximum, not measurements. The region beyond the last mercury line of the calibration, 579.07 nm, is shaded.

The program checks the numbers of the alt text and of the sample record: the LED peak at 452 nm, its band near
560 nm, the bulb from about 423 nm (a tenth of its maximum) to about 677 nm, with its maximum near 628 nm.
"""

from _q1_01 import camera_response, led_spectrum, planck_lambda

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T_BULB = 2800.0
LS = [380 + 0.1 * k for k in range(3401)]


def led(lam):
    return led_spectrum(lam) * camera_response(lam)


def bulb(lam):
    return planck_lambda(lam * 1e-9, T_BULB) * camera_response(lam)


LED_MAX = max(led(x) for x in LS)
BULB_MAX = max(bulb(x) for x in LS)
assert abs(max(LS, key=led) - 452.3) < 0.2
assert abs(max((x for x in LS if x > 500), key=led) - 560) < 1
ABOVE = [x for x in LS if bulb(x) > 0.1 * BULB_MAX]
assert round(ABOVE[0]) == 423 and round(ABOVE[-1]) == 677 and round(max(LS, key=bulb)) == 628

ALT = ("Two curves of relative brightness against the wavelength from 400 to 700 nm. The white LED curve has a "
       "narrow tall peak at 452 nm and a broad lower hump with its top near 560 nm. The filament bulb curve rises "
       "from near zero at about 420 nm to a broad maximum near 628 nm and falls steeply near 680 nm. The region "
       "beyond 579 nm is shaded as outside the calibration.")


@figure("q1-01-lab-spectra", size=(WIDE, 2.3), alt=ALT)
def spectra(c):
    g = ph.Frame(c, (400, 700), (0, 1.25), box=(0, 0, 6.4, 2.8))
    c.region([g(579.07, 0), g(700, 0), g(700, 1.25), g(579.07, 1.25)], color="muted")
    g.axes(r"\lambda", "", "nm", "", xticks=[400, 450, 500, 550, 600, 650, 700], yticks=[0, 0.5, 1])
    g.curve(lambda x: led(x) / LED_MAX, 400, 700, color="accent", n=1500)
    g.curve(lambda x: bulb(x) / BULB_MAX, 400, 700, color="ink", n=1500)
    c.text(g(458, 1.0), "white LED", pos="right", color="accent")
    c.text(g(560, 0.82), "filament bulb", pos="left", color="ink")
    c.text(g(640, 1.25), "outside the calibration", pos="below", size="footnotesize", color="muted")

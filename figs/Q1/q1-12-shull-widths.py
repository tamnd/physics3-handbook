"""Q1, Chapter 12, fig:wpk-shull-widths. The calculated spread of neutrons with lambda = 0.443 nm behind a single
slit, eq:wpk-slit-pattern and eq:wpk-slit-width, with one second of arc = 4.848e-6 rad. (a) The pattern
(sin u/u)^2, u = pi a theta/lambda, against theta in seconds of arc for a = 4.1 um (accent) and 21 um (ink). (b) The
full width at half height 0.886 lambda/a in seconds of arc against a from 3 to 25 um, with dots at 4.1 and 21 um.
The program checks the zeros at +-22.3 arcsec for 4.1 um, the widths 19.7 and 3.9 arcsec and the factor 0.886.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: the intensity, from 0 to 1, against the angle in seconds of arc, from minus 40 to 40. A "
       "narrow tall peak labelled 21 micrometres has a full width of about 4 seconds of arc. A wide peak labelled 4.1 "
       "micrometres has a full width of about 20 seconds of arc, with zeros at about plus and minus 22 and small side "
       "peaks beyond them. Graph b: the full width at half height in seconds of arc, from 0 to 30, against the slit "
       "width in micrometres, from 0 to 25. A curve falls from about 27 at 3 micrometres to about 3.2 at 25. Two dots "
       "on it mark 4.1 and 21 micrometres.")

LAM, SEC = 0.443e-9, 4.848e-6
SLITS = (4.1, 21.0)


def pattern(th, a_um):
    u = math.pi * a_um * 1e-6 * th * SEC / LAM
    return 1.0 if u == 0 else (math.sin(u) / u) ** 2


def fwhm(a_um):
    return 0.886 * LAM / (a_um * 1e-6) / SEC


lo, hi = 1.0, 2.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if (math.sin(mid) / mid) ** 2 > 0.5 else (lo, mid)
assert round(2 * lo / math.pi, 3) == 0.886
assert round(LAM / 4.1e-6 / SEC, 1) == 22.3 and round(fwhm(4.1), 1) == 19.7 and round(fwhm(21), 1) == 3.9
assert round(fwhm(3), 0) == 27 and round(fwhm(25), 1) == 3.2

BOX = (0, 0, 2.2, 1.8)


@figure("q1-12-shull-widths", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def shull_widths(a, b):
    g = ph.Frame(a, (-40, 40), (0, 1.1), box=BOX)
    g.axes(r"\theta\ ({}^{\prime\prime})", r"I/I_0", xticks=(-40, -20, 0, 20, 40), yticks=(0, 0.5, 1), grid=False,
           yat=-40)
    g.curve(lambda t: pattern(t, 4.1), -40, 40, color="accent", width=style.CURVE, n=800)
    g.curve(lambda t: pattern(t, 21.0), -40, 40, color="ink", width=style.VECTOR, n=1600)
    a.label(g(-13.5, pattern(-13.5, 4.1)), r"4.1\ \mu\mathrm{m}", pos="left", size="footnotesize", gap=4)
    a.path([g(1.8, pattern(1.8, 21.0)), g(20, 0.75)], color="ink", width=style.CONSTR)
    a.label(g(20, 0.75), r"21\ \mu\mathrm{m}", pos="right", size="footnotesize", gap=2)
    a.caption = "the patterns"
    h = ph.Frame(b, (0, 25), (0, 30), box=BOX)
    h.axes(r"a\ (\mu\mathrm{m})", r"\Delta\theta\ ({}^{\prime\prime})", xticks=(0, 5, 10, 15, 20, 25),
           yticks=(0, 10, 20, 30), grid=False)
    h.curve(fwhm, 3, 25, color="accent", width=style.CURVE, n=300)
    for s in SLITS:
        b.point(h(s, fwhm(s)), color="ink", r=2.0)
    b.label(h(4.1, fwhm(4.1)), r"4.1\ \mu\mathrm{m}", pos="right", size="footnotesize", gap=4)
    b.label(h(21, fwhm(21)), r"21\ \mu\mathrm{m}", pos="above", size="footnotesize", gap=4)
    b.caption = "the width against the slit"

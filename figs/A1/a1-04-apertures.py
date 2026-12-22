"""A1, Chapter 4, fig:tel-apertures. The apertures from the eye to the ELT as circles to scale, with the gain in
magnitudes of each over the dark-adapted eye.

The diameters: the eye 7 mm (the value taken in the text), binoculars 10 x 50 with 50 mm objectives, a telescope of
20 cm, Hubble 2.4 m (NASA), JWST 6.5 m (STScI), one Keck telescope 10 m (W. M. Keck Observatory) and the ELT 39 m
(ESO). JWST, Keck and the ELT have mirrors of hexagonal segments; each is drawn as a circle of its stated diameter.
The gain over the eye is 5 log10(D/7 mm), @eq:tel-gain. The program checks the printed gains: 4.3, 7.3, 12.7, 14.8,
15.8 and 18.7 magnitudes. Panel (a) has a scale bar of 5 cm, panel (b) one of 10 m.
"""

from phb.figlib import FULL, figure, tint

import _a1_04 as k

GAINS = {name: k.gain(d, k.PUPIL) for name, d in k.APERTURES}
assert [round(GAINS[n], 1) for n in ("10x50", "20 cm", "Hubble", "JWST", "Keck", "ELT")] == \
    [4.3, 7.3, 12.7, 14.8, 15.8, 18.7]
NAMES = {"eye": "eye", "10x50": r"10\times 50", "20 cm": "20 cm", "Hubble": "Hubble", "JWST": "JWST",
         "Keck": "Keck", "ELT": "ELT"}

ALT = ("Two panels of circles drawn to scale. Panel a, with a scale bar of 5 centimetres: the pupil of the eye, "
       "7 millimetres, a dot; one objective of 10 by 50 binoculars, 50 millimetres, gain 4.3 magnitudes; a "
       "telescope of 20 centimetres, gain 7.3. Panel b, with a scale bar of 10 metres: Hubble, 2.4 metres, gain "
       "12.7; JWST, 6.5 metres, gain 14.8; one Keck telescope, 10 metres, gain 15.8; the ELT, 39 metres, gain 18.7. "
       "The gains are over the eye.")


def row(c, names, unit, bar, bar_text, gap, drop):
    x = 0.0
    ds = dict(k.APERTURES)
    top = max(ds[n] for n in names) / unit / 2
    for n in names:
        r = ds[n] / unit / 2
        x += r
        c.circle((x, 0), r, color="ink", width=0.5, fill=tint("accent", 0.75))
        if n == "10x50":
            c.label((x, -top), NAMES[n], pos="below", gap=3)
        else:
            c.text((x, -top), NAMES[n], pos="below", gap=3)
        if n != "eye":
            c.text((x, top), f"{GAINS[n]:.1f}", pos="above", gap=3)
        x += r + gap
    y = -top - drop
    c.path([(0, y), (bar / unit, y)], color="ink", width=1.0)
    c.text((bar / unit / 2, y), bar_text, pos="below", gap=1.5)


@figure("a1-04-apertures", size=(FULL, 2.5), panels=2, ratios=(1, 2.0), share=False, alt=ALT)
def apertures(a, b):
    row(a, ("eye", "10x50", "20 cm"), 0.01, 0.05, "5 cm", 7.0, 6.0)
    a.caption = "the eye and small instruments"
    row(b, ("Hubble", "JWST", "Keck", "ELT"), 1.0, 10.0, "10 m", 7.0, 8.0)
    b.caption = "large telescopes"

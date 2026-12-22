"""F1, Chapter 2, fig:oom-sound-stars. Two scales that are logarithms. (a) The sound levels of everyday sources in
decibels, as ranges, with the intensity I = 10^-12 W/m^2 x 10^(L/10) on a second axis and the level of 85 dB above
which long exposure harms hearing [@nidcd2025]. (b) The magnitudes of the Sun, the full Moon, Sirius, Vega and Polaris,
with brighter up, and the faintest stars that the eye sees on a dark night, near magnitude 6 [@williams2024sun;
@williams2024; @hoffleit1991].
"""

from phb.figlib import FULL, figure, style

from _f1_01 import pow10

SOURCES = [("conversation", 60, 70), ("movie theater", 74, 104), ("motorcycle", 80, 110),
           ("headphones, concert", 94, 110), ("siren", 110, 129), ("fireworks", 140, 160)]
STARS = [("Sun", -26.74), ("full Moon", -12.74), ("Sirius", -1.46), ("Vega", 0.03), ("Polaris", 2.02)]
SX, ROWH, MY = 0.018, 0.2, 0.068          # inches for each dB, for each row and for each magnitude

ALT = ("Two panels. Panel a: a horizontal axis of the sound level from 0 to 160 dB, with numbers every 20 dB, and a "
       "second axis on top of the intensity in watts per square metre, from 10 to the minus 12 at 0 dB to 10 to the "
       "4 at 160 dB. Six bars, one row each, show the ranges of the sources: conversation 60 to 70, movie theater 74 "
       "to 104, motorcycle 80 to 110, headphones and concerts 94 to 110, siren 110 to 129 and fireworks 140 to 160. "
       "A dashed vertical line at 85 dB is marked harm with long exposure. Panel b: a vertical axis of the magnitude, "
       "with minus 25 near the top and 5 at the bottom, numbers every 5, and an arrow at the top marked brighter. Dots "
       "mark the Sun at minus 26.7, the full Moon at minus 12.7, Sirius at minus 1.5, Vega at 0 and Polaris at 2. A "
       "dashed line at 6 is marked limit of the eye.")


@figure("f1-02-sound-stars", size=(FULL, 2.9), panels=2, share=False, ratios=(1.75, 1), alt=ALT)
def sound_stars(a, b):
    n = len(SOURCES)
    top = n * ROWH + 0.1
    a.path([(-0.03, 0), (160 * SX + 0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, top), (160 * SX, top)], color="ink", width=style.AXIS)
    for L in range(0, 161, 20):
        a.tick((L * SX, 0), (0, 1), length=5)
        a.label((L * SX, 0), str(L), pos="below", gap=3)
        if L % 40 == 0:
            a.tick((L * SX, top), (0, -1), length=5)
            a.label((L * SX, top), pow10(L // 10 - 12), pos="above", gap=3)
    a.text((160 * SX, -0.27), "level (dB)", pos="below left")
    a.text((80 * SX, top + 0.33), "intensity (W/m²)", pos="above")
    for i, (name, lo, hi) in enumerate(SOURCES):
        y = (n - i - 0.5) * ROWH
        a.region([(lo * SX, y - 0.055), (hi * SX, y - 0.055), (hi * SX, y + 0.055), (lo * SX, y + 0.055)],
                 color="accent", k=0.55)
        if name not in ("headphones, concert", "siren"):
            a.text((lo * SX - 0.04, y), name, pos="left")
        else:                                 # these names, to the left, would cross the line at 85 dB
            a.text((hi * SX + 0.04, y), name, pos="right")
    a.path([(85 * SX, 0), (85 * SX, top)], color="ink", width=0.7, dash="dashed")
    a.text((85 * SX + 0.03, n * ROWH - 0.02), "harm with long exposure", pos="below right")
    a.caption = "sound levels"

    def y(m):
        return -m * MY

    b.path([(0, y(7)), (0, y(-28) + 0.12)], color="ink", width=style.AXIS, arrow="->")
    b.text((0, y(-28) + 0.14), "brighter", pos="above")
    for m in range(-25, 6, 5):
        b.tick((0, y(m)), (1, 0), length=5)
        b.label((0, y(m)), str(m) if m >= 0 else f"-{-m}", pos="left", gap=3)
    shift = {"Sirius": 0.4 * MY, "Polaris": -0.2 * MY}    # Sirius and Vega differ by 1.5 magnitudes
    for name, m in STARS:
        b.point((0.15, y(m)), color="accent" if name == "Sun" else "ink", r=2.0)
        b.text((0.22, y(m) + shift.get(name, 0.0)), name, pos="right")
    b.path([(0.04, y(6)), (0.3, y(6))], color="muted", width=0.7, dash="dashed")
    b.text((0.33, y(6)), "limit of the eye", pos="right")
    b.caption = "magnitudes of stars"

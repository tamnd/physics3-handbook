"""F7, Chapter 1, fig:rdp-regulus-chain, Section 2 (Ptolemy measures Regulus). Ptolemy's chain from the Sun to
Regulus on 9 Pharmouthi of the second year of Antoninus, 23 February 139, at Alexandria (Halma 1816, volume 2, page
12). The Sun by Ptolemy's tables: Pisces 3 1/20 degrees, 333.05 degrees. At 5 1/2 hours after noon the Moon was
92 1/8 degrees east of the Sun, so at Gemini 5 1/6 degrees, 65.17 degrees. Half an hour later the Moon had moved
1/4 degree east and its parallax had changed by 1/12 degree to the west, so it was at Gemini 5 1/3, 65.33 degrees,
and Regulus was 57 1/6 degrees east of it: Leo 2 1/2, 122.5 degrees. The longitudes past 360 are drawn unwrapped."""

from phb.figlib import figure

SUN = 330 + 3 + 1 / 20
MOON = 60 + 5 + 1 / 6
MOON2 = 60 + 5 + 1 / 3
REG = MOON2 + 57 + 1 / 6
assert round(SUN, 2) == 333.05 and abs(SUN + 92 + 1 / 8 - 360 - MOON) < 0.01 and abs(MOON + 0.25 - 1 / 12 - MOON2) < 0.01
assert abs(REG - 122.5) < 1e-9
TICKS = [360, 390, 420, 450]

ALT = ("A horizontal line of ecliptic longitude, which grows to the right, with ticks at 0, 30, 60 and 90 degrees."
       " A hollow mark on the left is labelled Sun, 333.05 degrees. A curved arrow from the Sun to a "
       "hollow mark labelled Moon, 65.17 degrees, is labelled 92 and one eighth degrees at 5 and a half hours. Under "
       "the Moon a note reads then 65.33 degrees, plus one quarter degree, minus one twelfth degree. A curved arrow "
       "from the Moon to a hollow mark labelled Regulus, 122.5 degrees, is labelled 57 and one sixth degrees at 6 "
       "hours.")


def bow(c, x0, x1, h, words):
    import math
    pts = [(x0 + (x1 - x0) * (1 - math.cos(t)) / 2, 0.08 + h * math.sin(t))
           for t in [math.pi * k / 40 for k in range(41)]]
    c.path(pts, color="ink", width=0.7, arrow="->")
    c.text(((x0 + x1) / 2, 0.08 + h), words, pos="above", gap=1.5)


@figure("f7-01-regulus-chain", size=(5.3, 2.0), aspect="auto", alt=ALT)
def regulus_chain(c):
    c.view(322, 492, -1.05, 1.0)
    c.arrow((324, 0), (491, 0), color="ink", width=0.6)
    for x in TICKS:
        c.segment((x, -0.05), (x, 0.05), color="ink", width=0.5)
        c.text((x, -0.05), f"{x % 360}°", pos="below", gap=1.0, color="muted")
    bow(c, SUN, MOON + 360, 0.55, r"$92\tfrac{1}{8}^\circ$ at $5\tfrac{1}{2}$ h")
    bow(c, MOON2 + 360, REG + 360, 0.38, r"$57\tfrac{1}{6}^\circ$ at 6 h")
    c.point((SUN, 0), hollow=True, r=3.0)
    c.point((MOON + 360, 0), hollow=True, r=2.4)
    c.point((REG + 360, 0), hollow=True, r=2.4)
    for x, words in ((SUN, "Sun, 333.05°"), (MOON + 360, "Moon, 65.17°"), (REG + 360, "Regulus, 122.5°")):
        c.segment((x, -0.04), (x, -0.36), color="muted", width=0.4)
        c.text((x, -0.36), words, pos="below", gap=1.5)
    c.text((MOON + 360, -0.66), r"then 65.33°: $+\tfrac{1}{4}^\circ$, $-\tfrac{1}{12}^\circ$", pos="below", gap=1.5)

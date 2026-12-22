"""Q1, Chapter 1, fig:cri-clouds. Kelvin's two clouds of 1900 and where they led."""

import math

from phb.figlib import FULL, figure, style

ALT = ("Three boxes in a row at the top for mechanics, electromagnetism and heat. Below them two clouds. The "
       "first cloud, the ether and the experiment of Michelson and Morley, has an arrow to a box for relativity,"
       " 1905. The second cloud, equipartition, has an arrow to a box for quantum physics, 1900 to 1927. Beside "
       "the second cloud four smaller boxes name the other failures of this chapter: heat radiation, the "
       "stability of atoms, line spectra, and light that frees electrons.")


def box(c, x, y, w, h, words, color="ink"):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color=color, width=style.CTRL)
    c.text((x, y), words, size="footnotesize", color=color)


def cloud(c, x, y, w, h, words):
    pts = []
    for k in range(181):
        t = 2 * math.pi * k / 180
        r = 1 + 0.08 * abs(math.sin(5 * t))
        pts.append((x + 0.5 * w * r * math.cos(t), y + 0.5 * h * r * math.sin(t)))
    c.polygon(pts, fill="#E5E7EB", color="muted", width=style.CTRL)
    c.text((x, y), words, size="footnotesize")


@figure("q1-01-clouds", size=(FULL, 2.6), alt=ALT)
def clouds(c):
    for x, words in ((0.9, "Mechanics"), (2.9, "Electromagnetism"), (4.9, "Heat")):
        box(c, x, 2.4, 1.6, 0.38, words)
    cloud(c, 1.2, 1.3, 2.0, 0.6, "Ether: Michelson, Morley")
    cloud(c, 4.2, 1.3, 2.0, 0.6, "Equipartition")
    box(c, 1.2, 0.1, 1.9, 0.38, "Relativity, 1905", color="accent")
    box(c, 4.2, 0.1, 2.9, 0.38, "Quantum physics, 1900 to 1927", color="accent")
    c.arrow((1.2, 0.98), (1.2, 0.31), color="accent")
    c.arrow((4.2, 0.98), (4.2, 0.31), color="accent")
    for i, words in enumerate(("heat radiation", "stability of atoms", "line spectra", "light frees electrons")):
        box(c, 6.45, 1.95 - 0.42 * i, 2.0, 0.32, words, color="muted")
        c.segment((5.2, 1.3), (5.45, 1.95 - 0.42 * i), color="light", width=style.CTRL)

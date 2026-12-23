"""A1, Chapter 11, fig:hub-exr-local (exr:hub-scale-model). The distances of seven galaxies from the Sun on a
logarithmic scale, from McConnachie (2012, mcconnachie2012, data/A1/local-group): the Large and Small Magellanic
Clouds, NGC 6822, Andromeda, Triangulum, NGC 3109 and NGC 300. The program checks the distances in kpc that the
labels give.
"""

import math

from phb.figlib import figure, style

from _a1_11 import galaxy

LIST = [("LMC", "LMC"), ("SMC", "SMC"), ("NGC 6822", "NGC 6822"), ("Andromeda", "Andromeda"),
        ("Triangulum", "Triangulum"), ("NGC 3109", "NGC 3109"), ("NGC 300", "NGC 300")]
D = {short: galaxy(name)["d_kpc"] for name, short in LIST}
assert [D[s] for _, s in LIST] == [51, 64, 459, 783, 809, 1300, 2080]

ALT = ("A horizontal line with a logarithmic scale of distance from 10 to 3000 kiloparsecs, with ticks at 10, "
       "100 and 1000. Seven dots sit on it, each with its name and its distance in kiloparsecs: the Large "
       "Magellanic Cloud at 51 and the Small at 64 close together on the left; NGC 6822 at 459; Andromeda at 783 "
       "and Triangulum at 809 nearly on top of each other; NGC 3109 at 1300 and NGC 300 at 2080 on the right. "
       "Thin lines lead from the crowded dots up to their names.")

# where each name goes: the height of its leader line, and the side of the text
PLACE = {"LMC": (0.0, "below"), "SMC": (0.0, "above"), "NGC 6822": (0.0, "below"), "Andromeda": (0.3, "left"),
         "Triangulum": (0.65, "left"), "NGC 3109": (0.65, "right"), "NGC 300": (0.3, "right")}


@figure("a1-11-exr-local", size=(5.3, 1.6), aspect="auto", alt=ALT)
def scale(c):
    def x(d: float) -> float:
        return 1.6 * (math.log10(d) - 1.0)
    c.view(-0.1, 4.6, -0.45, 0.85)
    c.path([(x(10), 0), (x(3000) + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    c.text((x(3000) + 0.15, 0), "kpc", pos="right", gap=2, size="footnotesize")
    for d in (10, 100, 1000):
        c.tick((x(d), 0), (0, 1))
        c.text((x(d), 0), f"{d}", pos="below", gap=3, size="footnotesize")
    for _, s in LIST:
        p = (x(D[s]), 0)
        h, side = PLACE[s]
        if h:
            c.path([p, (p[0], h)], color="muted", width=style.CTRL)
        c.point(p, color="series1", r=1.8)
        c.text((p[0], h), f"{s}, {D[s]:.0f}", pos=side, gap=2 if h else 4, size="footnotesize")

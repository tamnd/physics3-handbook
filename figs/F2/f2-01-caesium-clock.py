"""F2, Chapter 1, fig:msr-caesium-clock. A caesium beam clock as a schematic.

The beam runs from left to right through five parts: the oven, a state selector, the microwave cavity, a second
state selector and the detector. Below the beam, the oscillator feeds the cavity; the detector signal goes back to
the oscillator and tunes it; a divider turns the oscillator into the ticks of the clock. The second is 9 192 631 770
periods of the radiation (asserted as the frequency the figure prints).
"""

from phb.figlib import FULL, figure, style, tint

F_CS = 9_192_631_770
assert f"{F_CS:,}".replace(",", " ") == "9 192 631 770"

YB = 1.2                       # the beam
PARTS = [("oven", 0.0, 0.55, "above"), ("state selector", 1.15, 0.45, "below"),
         ("microwave cavity", 2.35, 0.8, "above"),
         ("state selector", 3.55, 0.45, "below"), ("detector", 4.6, 0.45, "above")]
H = 0.5                        # the height of a part
YO = 0.0                       # the row of the oscillator

ALT = ("A row of five boxes along a beam of atoms, drawn as an arrow from left to right: an oven, a state selector, a "
       "microwave cavity, a second state selector and a detector. Below, a box for the quartz oscillator sends "
       "microwaves of 9 192 631 770 Hz up into the cavity, and an arrow from the detector back down to the "
       "oscillator is labelled tune. A second arrow from the oscillator goes to a divider, which gives the clock "
       "ticks, one per second.")


@figure("f2-01-caesium-clock", size=(FULL, 2.3), alt=ALT)
def caesium_clock(c):
    xs = {}
    for k, (name, x, w, pos) in enumerate(PARTS):
        fill = tint("accent", 0.85) if name == "microwave cavity" else tint("muted", 0.9)
        c.rounded_rect(x, YB - H / 2, x + w, YB + H / 2, 0.05, color="ink", width=style.VECTOR, fill=fill)
        y = YB + H / 2 + 0.03 if pos == "above" else YB - H / 2 - 0.03
        c.text((x + w / 2, y), name, pos=pos)
        xs[k] = (x, x + w)
    for k in range(len(PARTS) - 1):
        c.arrow((xs[k][1], YB), (xs[k + 1][0], YB), color="accent", width=style.CURVE)
    c.text(((xs[0][1] + xs[1][0]) / 2, YB + 0.06), "atoms", pos="above", color="accent")
    # the electronics below
    ox0, ox1 = 1.6, 3.1
    c.rounded_rect(ox0, YO - 0.2, ox1, YO + 0.2, 0.05, color="ink", width=style.VECTOR)
    c.text(((ox0 + ox1) / 2, YO), "quartz oscillator")
    xc = (xs[2][0] + xs[2][1]) / 2
    c.arrow((xc, YO + 0.2), (xc, YB - H / 2), color="ink", width=style.VECTOR)
    c.label((xc + 0.04, (YO + YB - H / 2) / 2 + 0.05), r"9\,192\,631\,770\ \mathrm{Hz}", pos="right", gap=1.0)
    xd = (xs[4][0] + xs[4][1]) / 2
    c.path([(xd, YB - H / 2), (xd, YO), (ox1, YO)], color="ink", width=style.VECTOR, arrow="->")
    c.text((xd + 0.05, (YO + YB - H / 2) / 2 - 0.05), "tune", pos="right")
    dx0, dx1 = 0.0, 0.8
    c.path([(ox0, YO), (dx1, YO)], color="ink", width=style.VECTOR, arrow="->")
    c.rounded_rect(dx0, YO - 0.2, dx1, YO + 0.2, 0.05, color="ink", width=style.VECTOR)
    c.text(((dx0 + dx1) / 2, YO), "divider")
    c.arrow(((dx0 + dx1) / 2, YO - 0.2), ((dx0 + dx1) / 2, YO - 0.5), color="ink", width=style.VECTOR)
    c.text(((dx0 + dx1) / 2 + 0.05, YO - 0.42), "ticks: one per second", pos="right")

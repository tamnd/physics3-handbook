"""T1, Chapter 12, fig:phs-lab-setup. The kit of lab:phs-syringe-boil, not to scale.

(a) The syringe of 60 mL stands tip up in a clamp on a stand, with hot water on its plunger and the gas space above
it. Its tip joins a short tube that goes into the bottle with the BMP280 of lab:gas-syringe-count, whose cable runs
to the Arduino. A jar of hot water on the table holds the DS18B20 probe, whose cable runs to the Arduino too. (b)
Two states of the syringe: just joined, with only water in it and the air in the bottle and the tube; and pulled,
with the plunger lower, the trapped air spread over the larger space and bubbles in the water. The numbers of the
lab: 10 mL of water, a hidden volume of 31.5 mL and a room at 100.80 kPa put the first bubbles in water at 85 °C at
33.37 mL on the scale: asserted with ps_wagner of _t1_12.
"""

from _t1_12 import WATER, ps_wagner

from phb.figlib import FULL, figure, style, tint

VS = 10 + 31.5 * (100.80e3 / ps_wagner(358.15) - 1)
assert round(VS, 2) == 33.37
AIR = tint("series1", 0.93)
PLASTIC = tint("muted", 0.88)
SEAL = "ink"

ALT = ("Two drawings, not to scale. (a) A syringe stands tip up in a clamp on a stand. A layer of hot water sits on "
       "its plunger, with a few bubbles in it, and a gas space above. A short tube runs from the tip up and over "
       "into the lid of a small bottle. Inside the bottle a pressure sensor board hangs from its cable, which "
       "leaves through the lid to an Arduino board. On the right a jar of hot water stands on the table with a "
       "probe in it, whose cable runs up to the Arduino. (b) The syringe twice. Joined: the plunger is high and "
       "the syringe holds only water up to its tip. Pulled: the plunger is low, an arrow marks the pull, the "
       "water sits on the plunger with bubbles in it, and a large space of air lies above it.")


def syringe(c, x, yb, yt, seal, water, bubbles=False, w=0.3, rod=1.3):
    """A syringe standing tip up: the open end at yb, the tip at yt, the face of the seal at `seal`, and `water`
    of water on it. Gives back the top of the nozzle."""
    h = w / 2
    c.polygon([(x - h, seal), (x + h, seal), (x + h, yt), (x - h, yt)], fill=AIR, color=AIR, width=style.CTRL)
    c.polygon([(x - h, seal), (x + h, seal), (x + h, seal + water), (x - h, seal + water)], fill=WATER,
              color=WATER, width=style.CTRL)
    if bubbles:
        for dx, dy, r in ((-0.07, 0.35, 0.025), (0.05, 0.6, 0.03), (0.0, 0.85, 0.02), (0.08, 0.25, 0.02)):
            c.circle((x + dx, seal + dy * water), r, fill="white", color="ink", width=style.CONSTR)
    c.polygon([(x - 0.05, seal - 0.07 - rod), (x + 0.05, seal - 0.07 - rod), (x + 0.05, seal - 0.07),
               (x - 0.05, seal - 0.07)], fill=PLASTIC, color="ink", width=style.CTRL)
    c.path([(x - 0.14, seal - 0.07 - rod), (x + 0.14, seal - 0.07 - rod)], color="ink", width=style.VECTOR)
    c.polygon([(x - h, seal - 0.07), (x + h, seal - 0.07), (x + h, seal), (x - h, seal)], fill=SEAL,
              color=SEAL, width=style.CTRL)
    top = yt + 0.18
    c.path([(x - h, yb), (x - h, yt), (x - 0.04, yt + 0.07), (x - 0.04, top)], color="ink", width=style.VECTOR)
    c.path([(x + h, yb), (x + h, yt), (x + 0.04, yt + 0.07), (x + 0.04, top)], color="ink", width=style.VECTOR)
    c.path([(x - h - 0.1, yb), (x + h + 0.1, yb)], color="ink", width=style.VECTOR)
    for k in range(1, 7):
        y = yt - k * (yt - yb) / 7
        c.path([(x - h, y), (x - h + 0.07, y)], color="ink", width=style.CONSTR)
    return (x, top)


def tube(c, pts):
    c.path(pts, color="ink", width=6.0)
    c.path(pts, color=AIR, width=3.8)


@figure("t1-12-lab-setup", size=(FULL, 2.6), panels=2, ratios=(1.55, 1.0), share=False, alt=ALT)
def lab_setup(a, b):
    a.path([(-0.3, 0.0), (3.4, 0.0)], color="ink", width=style.VECTOR)
    a.polygon([(-0.15, 0.0), (0.45, 0.0), (0.45, 0.07), (-0.15, 0.07)], fill=PLASTIC, color="ink",
              width=style.CTRL)
    a.path([(0.1, 0.07), (0.1, 2.7)], color="ink", width=1.6)
    a.path([(0.1, 1.9), (0.85, 1.9)], color="ink", width=1.6)
    a.polygon([(0.78, 1.82), (0.86, 1.82), (0.86, 1.98), (0.78, 1.98)], fill=PLASTIC, color="ink",
              width=style.CTRL)
    top = syringe(a, 1.0, 0.85, 2.25, 1.2, 0.3, bubbles=True)
    tube(a, [top, (1.0, 2.7), (1.7, 2.7), (1.7, 2.3)])
    a.rounded_rect(1.52, 1.55, 2.38, 2.25, 0.06, fill=AIR, color="ink", width=style.VECTOR)
    a.polygon([(1.49, 2.25), (2.41, 2.25), (2.41, 2.33), (1.49, 2.33)], fill=tint("muted", 0.5), color="ink",
              width=style.CTRL)
    a.path([(1.95, 2.25), (1.95, 2.05)], color="ink", width=style.CTRL)
    a.polygon([(1.85, 1.88), (2.05, 1.88), (2.05, 2.05), (1.85, 2.05)], fill="white", color="ink",
              width=style.VECTOR)
    a.text((1.95, 1.88), "BMP280", pos="below", gap=2, size="footnotesize")
    a.path([(1.95, 2.33), (1.95, 2.6), (2.6, 2.6)], color="ink", width=style.CTRL)
    a.rounded_rect(2.6, 2.4, 3.3, 2.8, 0.05, fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    a.text((2.95, 2.6), "Arduino")
    a.polygon([(2.4, 0.0), (3.1, 0.0), (3.1, 0.7), (2.4, 0.7)], fill=WATER, color=WATER, width=style.CTRL)
    a.path([(2.4, 0.9), (2.4, 0.0), (3.1, 0.0), (3.1, 0.9)], color="ink", width=style.VECTOR)
    a.path([(2.75, 0.25), (2.75, 1.3), (3.0, 1.3), (3.0, 2.4)], color="ink", width=style.CTRL)
    a.polygon([(2.72, 0.15), (2.78, 0.15), (2.78, 0.45), (2.72, 0.45)], fill=tint("muted", 0.45), color="ink",
              width=style.CTRL)
    a.text((1.15, 1.35), "hot water", pos="right", gap=3)
    a.text((2.72, 1.12), "probe", pos="left", gap=3)
    a.text((0.78, 1.6), "syringe", pos="left", gap=3)
    a.caption = "the kit"
    t1 = syringe(b, 0.5, 0.3, 2.0, 1.63, 0.3)
    t2 = syringe(b, 1.7, 0.3, 2.0, 0.6, 0.3, bubbles=True)
    for t in (t1, t2):
        tube(b, [t, (t[0], 2.4)])
    b.arrow((2.05, 0.4), (2.05, -0.4), color="series5", width=1.2)
    b.text((2.05, 0.0), "pull", pos="right", gap=3)
    b.text((0.5, 0.26), "joined", pos="below", gap=3)
    b.text((1.7, -0.77), "pulled", pos="below", gap=3)
    b.text((1.88, 0.75), "bubbles", pos="right", gap=3)
    b.text((1.88, 1.5), "air", pos="right", gap=3)
    b.caption = "the pull"

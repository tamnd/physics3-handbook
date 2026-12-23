"""T1, Chapter 7: the drawings that several figures of the chapter share.

The energy diagrams follow those of Chapter 6. reservoir() draws a reservoir as a long rounded box, hot in a tint of
series5 and cold in a tint of series1. machine() draws an engine or a fridge as a white circle with its upright name.
flow() draws a broad arrow of energy with band() of _t1_06, as wide as its energy: S units of width for each joule.
The arrows of heat take the colour of the reservoir they leave or reach, and the arrows of work are grey. The
figures use the series colours and never the accent, since the library allows one or the other.

rig() draws the kit of lab:sdl-peltier in cross-section, not to scale: a bowl of water with a heat sink standing in
it, the Peltier module on the top face of the sink, and a steel cup of water on the module.
"""

from _t1_06 import METAL, band, rect

from phb.figlib import style, tint

HOTR, COLDR, MIDR = tint("series5", 0.7), tint("series1", 0.7), tint("muted", 0.8)
FILL = {"hot": tint("series5", 0.45), "cold": tint("series1", 0.45), "work": tint("muted", 0.55)}
S = 0.005          # the width of an arrow for each joule
RM = 0.3           # the radius of a machine


def reservoir(c, x0, x1, y0, y1, fill=HOTR, name=None, temp=None, dash=None):
    """A reservoir from x0 to x1 and y0 to y1, with its name at the left end and its temperature at the right."""
    if dash:
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=style.CTRL, dash=dash)
    else:
        c.rounded_rect(x0, y0, x1, y1, 0.05, fill=fill, color="ink", width=style.VECTOR)
    ym = 0.5 * (y0 + y1)
    if name:
        c.text((x0 + 0.1, ym), name, pos="right", gap=0)
    if temp:
        c.label((x1 - 0.1, ym), temp, pos="left", gap=0)


def machine(c, x, y, name="", r=RM, dash=None):
    """An engine or a fridge: a white circle of radius r at (x, y) with its upright name."""
    if dash:
        c.circle((x, y), r, color="ink", width=style.CTRL, dash=dash)
    else:
        c.circle((x, y), r, color="ink", width=style.CURVE, fill="white")
    if name:
        c.label((x, y), r"\mathrm{" + name + "}", pos="center")


def joule(v):
    """The label of an energy in joules."""
    return f"{v:g}" + r"\,\mathrm{J}"


def flow(c, p, q, e, kind, text=None, side=None, head=1.6, length=0.14, s=S):
    """A broad arrow from p to q, along x or along y, for the energy e in joules. kind is hot, cold or work. The label
    (by default e in joules) goes to the left of a vertical arrow or above a horizontal one, or to side."""
    w = s * e
    band(c, p, q, w, FILL[kind], head=head, length=length)
    if text is False:
        return
    text = text or joule(e)
    (x0, y0), (x1, y1) = p, q
    if abs(x1 - x0) > abs(y1 - y0):
        side = side or "above"
        y = y0 + (w / 2 if side == "above" else -w / 2)
        c.label((0.5 * (x0 + x1 - (x1 - x0) * 0.15), y), text, pos=side, gap=2)
    else:
        side = side or "left"
        x = x0 + (-w / 2 if side == "left" else w / 2)
        c.label((x, 0.5 * (y0 + y1)), text, pos=side, gap=2)


WATER = tint("series1", 0.85)       # water at the temperature of the room


def rig(c, cup=WATER, bowl=WATER):
    """The kit of lab:sdl-peltier. The bowl stands on y = -0.9 and the cup reaches y = 1.0. Gives back the points
    that the wires and the labels need."""
    # the bowl and its water, with the fins of the heat sink standing in it
    c.polygon([(-0.9, -0.9), (0.9, -0.9), (1.09, -0.14), (-1.09, -0.14)], fill=bowl, color=None)
    for k in range(7):
        x = -0.36 + 0.12 * k
        rect(c, x - 0.025, -0.9, x + 0.025, 0.05, METAL, width=style.CTRL)
    c.path([(-1.125, 0.0), (-0.9, -0.9), (0.9, -0.9), (1.125, 0.0)], color="ink", width=style.CURVE)
    rect(c, -0.45, 0.05, 0.45, 0.15, METAL)                          # the base plate of the sink
    rect(c, -0.3, 0.15, 0.3, 0.22, "white")                          # the module
    # the steel cup and its water
    c.polygon([(-0.38, 0.22), (0.38, 0.22), (0.38, 0.86), (-0.38, 0.86)], fill=cup, color=None)
    c.path([(-0.38, 1.0), (-0.38, 0.22), (0.38, 0.22), (0.38, 1.0)], color="ink", width=style.CURVE)
    return {"plus": (0.3, 0.2), "minus": (0.3, 0.17), "module": (-0.3, 0.185), "sink": (-0.45, 0.1),
            "cup": (-0.15, 0.6), "bowl": (-0.75, -0.5), "rim": (0.38, 1.0)}

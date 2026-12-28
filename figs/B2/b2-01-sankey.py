"""B2, Chapter 1, fig:enu-sankey, Section 4 (flows). The Sankey diagram of Vietnam in 2023, to scale, in TWh, from the
balance of the UNSD (data/B2/vietnam-balance, physical energy content) through FLOW of _b2_01.py. Sources at the left;
the power stations and the electricity of water, wind and sun in one node of generation; the fuels used directly in a
second node; the grid; the sectors of final use and the non-energy use at the right. The rejected energy turns up out
of the generation (316.6) and the grid (25.6), and down out of the fuels used directly (19.5, a net of other
conversions and statistical differences), as in fig:enu-chain. Each node conserves energy."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import COLOR, FLOW  # noqa: E402

from phb.figlib import figure  # noqa: E402

K = 1 / 400                       # drawing units for one TWh
GAP = 0.16
XA, XB, XC, XD, NW = 0.0, 1.55, 3.4, 4.9, 0.07
R = 0.1                           # the inner radius of a band that turns
TOP, BOT = 4.25, -0.45            # where the turning bands end
S, D = FLOW["supply"], FLOW["direct"]
GEN_IN = FLOW["plants_fuel"] + FLOW["hws"]
GEN_EL = FLOW["plants_out"] + FLOW["hws"]
GRID = GEN_EL + FLOW["imports"]
SE, SF = FLOW["sector_elec"], FLOW["sector_fuel"]
SEC = ("industry", "households", "other", "transport")
TOT = {k: SE[k] + SF[k] for k in SEC}
assert round(GEN_IN, 1) == 590.7 and round(GEN_EL, 1) == 274.1 and round(GRID, 1) == 277.6
assert [round(TOT[k], 1) for k in SEC] == [444.5, 123.5, 80.5, 178.2] and round(FLOW["non_energy"], 1) == 31.0
assert abs(GRID - FLOW["own_loss"] - sum(SE.values())) < 1e-6
NAMES = {"coal": "coal", "oil": "oil", "gas": "gas", "biomass": "biomass"}

ALT = ("A Sankey diagram of Vietnam in 2023 in terawatt-hours, with bands as wide as the flows. At the left the "
       "sources: water, wind, sun 119.5, coal 589.0, gas 75.3, biomass 108.2 and oil 323.7. Bands of every fuel "
       "run to a node of generation, 590.7, and to a node of fuels used directly, 625.1. Out of generation a grey "
       "band of 316.6 turns up as rejected, and a band of 274.1 runs to the grid, 277.6, which also takes imports "
       "of 3.5 from above. Out of the grid a grey band of 25.6 turns up as rejected, and bands run to industry, "
       "households and other uses. Out of the fuels used directly, grey bands run to the five uses at the right, "
       "and a grey band of 19.5 turns down as other conversions, net. At the right: industry 444.5, households "
       "123.5, other uses 80.5, transport 178.2 and non-energy use 31.0. At the top right: rejected 361.7 = "
       "316.6 + 25.6 + 19.5. At the top left: Vietnam 2023, TW h.")


def ribbon(c, x0, y0, x1, y1, v, color, k=0.45):
    """A band of v TWh from the top y0 at x0 to the top y1 at x1, with a smooth S between them."""
    w = v * K
    t = np.linspace(0, 1, 32)
    s = 3 * t ** 2 - 2 * t ** 3
    xs = x0 + (x1 - x0) * t
    top = list(zip(xs, y0 + (y1 - y0) * s))
    bot = list(zip(xs[::-1], (y0 - w + (y1 - y0) * s)[::-1]))
    c.region(top + bot, color=color, k=k, edge=color, width=0.25)


def turn(c, x, y, v, up):
    """A grey band of v TWh that leaves a node at x with its top at y and turns up to TOP or down to BOT."""
    w = v * K
    a = np.linspace(-math.pi / 2, 0, 20) if up else np.linspace(math.pi / 2, 0, 20)
    cy = y + R if up else y - w - R
    outer = [(x + (R + w) * math.cos(t), cy + (R + w) * math.sin(t)) for t in a]
    inner = [(x + R * math.cos(t), cy + R * math.sin(t)) for t in a[::-1]]
    end = TOP if up else BOT
    c.region(outer + [(x + R + w, end), (x + R, end)] + inner, color="muted", k=0.7, edge="muted", width=0.25)
    return x + R + w / 2


def node(c, x, y, v):
    c.region([(x, y - v * K), (x + NW, y - v * K), (x + NW, y), (x, y)], color="ink", k=0.0)


class Ports:
    """The next free y of the side of a node, from its top down."""
    def __init__(self, y):
        self.y = y

    def take(self, v):
        y, self.y = self.y, self.y - v * K
        return y


@figure("b2-01-sankey", size=(5.3, 3.0), aspect="equal", alt=ALT)
def sankey(c):
    order = ("hws", "coal", "gas", "biomass", "oil")
    val = {"hws": FLOW["hws"], **S}
    yg = 3.5
    ya, y = {}, yg
    for s in order:
        ya[s] = y
        node(c, XA - NW, y, val[s])
        y -= val[s] * K + GAP
    yb = yg - GEN_IN * K - 0.35
    node(c, XB, yg, GEN_IN)
    node(c, XB, yb, sum(D.values()))
    gin, din = Ports(yg), Ports(yb)
    out = {s: Ports(ya[s]) for s in order}
    ribbon(c, XA, out["hws"].take(FLOW["hws"]), XB, gin.take(FLOW["hws"]), FLOW["hws"], COLOR["electricity"])
    for s in ("coal", "gas", "biomass", "oil"):
        v = FLOW["plants_in"][s]
        ribbon(c, XA, out[s].take(v), XB, gin.take(v), v, COLOR[s])
    for s in ("coal", "gas", "biomass", "oil"):
        ribbon(c, XA, out[s].take(D[s]), XB, din.take(D[s]), D[s], COLOR[s])
    # the grid, level with the electricity that leaves generation
    yc = yg - FLOW["plants_rej"] * K
    node(c, XC, yc, GRID)
    yd, y = {}, yc + 0.04
    for s in SEC + ("non_energy",):
        yd[s] = y
        y -= (TOT[s] if s in TOT else FLOW["non_energy"]) * K + GAP
    for s in SEC:
        node(c, XD, yd[s], TOT[s])
    node(c, XD, yd["non_energy"], FLOW["non_energy"])
    gout, dout, cin, cout = Ports(yg), Ports(yb), Ports(yc), Ports(yc)
    sin = {s: Ports(yd[s]) for s in SEC + ("non_energy",)}
    xg = turn(c, XB + NW, gout.take(FLOW["plants_rej"]), FLOW["plants_rej"], True)
    ribbon(c, XB + NW, gout.take(GEN_EL), XC, cin.take(GEN_EL), GEN_EL, COLOR["electricity"])
    c.region([(XC + NW / 2 - 0.006, TOP), (XC + NW / 2 + 0.006, TOP), (XC + NW / 2 + 0.006, yc),
              (XC + NW / 2 - 0.006, yc)], color=COLOR["electricity"], k=0.0)
    xc = turn(c, XC + NW, cout.take(FLOW["own_loss"]), FLOW["own_loss"], True)
    for s in SEC:
        if SE[s] > 0:
            ribbon(c, XC + NW, cout.take(SE[s]), XD, sin[s].take(SE[s]), SE[s], COLOR["electricity"])
    for s in SEC:
        ribbon(c, XB + NW, dout.take(SF[s]), XD, sin[s].take(SF[s]), SF[s], "ink", 0.6)
    v = FLOW["non_energy"]
    ribbon(c, XB + NW, dout.take(v), XD, sin["non_energy"].take(v), v, "ink", 0.6)
    xd = turn(c, XB + NW, dout.take(FLOW["other_conv"]), FLOW["other_conv"], False)
    # labels
    words = {"hws": "water, wind, sun", "coal": "coal", "gas": "gas", "biomass": "biomass", "oil": "oil"}
    for s in order:
        c.text((XA - NW - 0.05, ya[s] - val[s] * K / 2), f"{words[s]} {val[s]:.1f}", pos="left")
    right = {"industry": TOT["industry"], "households": TOT["households"], "other": TOT["other"],
             "transport": TOT["transport"], "non_energy": FLOW["non_energy"]}
    names = {"industry": "industry", "households": "households", "other": "other uses", "transport": "transport",
             "non_energy": "non-energy use"}
    for s, v in right.items():
        c.text((XD + NW + 0.05, yd[s] - v * K / 2), f"{names[s]} {v:.1f}", pos="right")
    c.text((XB + NW, yg + 0.03), f"generation {GEN_IN:.1f}", pos="above left")
    c.text((XB, BOT - 0.02), f"fuels used directly {sum(D.values()):.1f}", pos="below left")
    c.text((XC + NW + R + 0.15, yc + 0.03), f"grid {GRID:.1f}", pos="above right")
    c.text((XC + NW / 2 - 0.04, TOP + 0.02), f"imports {FLOW['imports']:.1f}", pos="above right")
    c.text((xg, TOP + 0.02), f"rejected {FLOW['plants_rej']:.1f}", pos="above")
    c.text((xc + 0.06, TOP - 0.2), f"rejected {FLOW['own_loss']:.1f}", pos="right")
    c.text((xd + 0.1, BOT - 0.02), f"other conversions, net {FLOW['other_conv']:.1f}", pos="below right")
    c.text(((XB + XC) / 2 + 0.25, yc - GEN_EL * K / 2), f"{GEN_EL:.1f}", pos="center")
    c.text((XA - 1.75, TOP + 0.05), "Vietnam 2023, TW h", pos="right")
    c.text((XC + 0.35, 3.6), f"rejected {FLOW['rejected']:.1f} = {FLOW['plants_rej']:.1f} + "
           f"{FLOW['own_loss']:.1f} + {FLOW['other_conv']:.1f}", pos="right")

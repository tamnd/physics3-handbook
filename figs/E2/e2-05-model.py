"""E2, Chapter 5, fig:opa-model. (a) The symbol of an op-amp with its two supply pins, 5.0 V and the ground.
(b) Its model: two inputs that take no current, and an output that is a source of A_0 (v+ - v-), held between the
supplies, 0.025 V to 4.975 V for the MCP6002 on 5.0 V [microchip2020mcp6002].
"""

from _e2_01 import ground, terminal
from _e2_05 import PART, V_HI, V_LO, opamp

from phb.figlib import figure
from phb.figlib import physics as ph

assert abs(V_LO - 0.025) < 1e-9 and abs(V_HI - 4.975) < 1e-9

ALT = ("Two drawings. The first is the symbol of an op-amp: a triangle that points right. Two inputs come in on the "
       "left, v minus at the top, marked with a minus sign, and v plus below, marked with a plus sign. The output, v "
       "out, leaves at the tip. A pin at the top of the triangle goes to plus 5.0 volts, and a pin at the bottom goes "
       "to the ground. The second drawing is the model, inside a dashed box. The two inputs end inside the box "
       "without touching anything, and the words no current stand beside them. A diamond, a source marked A zero "
       "times v plus minus v minus, stands between the ground and the output terminal.")


@figure("e2-05-model", size=(4.7, 1.9), panels=2, ratios=(1.0, 1.25), alt=ALT)
def model(a, b):
    p = opamp(a, (0.3, 0.8), supply=True)
    terminal(a, (-0.1, p["-"][1]), r"v_-", pos="left")
    terminal(a, (-0.1, p["+"][1]), r"v_+", pos="left")
    ph.wire(a, [(-0.1, p["-"][1]), p["-"]])
    ph.wire(a, [(-0.1, p["+"][1]), p["+"]])
    ph.wire(a, [p["out"], (1.4, 0.8)])
    terminal(a, (1.4, 0.8), r"v_\mathrm{out}", pos="right")
    a.point(p["top"], None, hollow=True, r=2.0)
    a.label(p["top"], r"+5.0\ \mathrm{V}", pos="right", size="footnotesize")
    ground(a, p["bot"])
    a.caption = "the symbol"
    # the model: inputs that end in the air, and a controlled source to the ground
    b.path([(0.15, -0.15), (2.1, -0.15), (2.1, 1.72), (0.15, 1.72)], color="muted", width=0.6, dash="dashed", closed=True)
    for y, name in ((1.35, r"v_-"), (1.0, r"v_+")):
        terminal(b, (0.0, y), name, pos="left")
        ph.wire(b, [(0.0, y), (0.45, y)])
    b.text((0.3, 1.53), "no current", pos="right", size="footnotesize", color="mutedtext")
    x, y, d = 1.5, 0.6, 0.2
    b.path([(x, y + d), (x + d, y), (x, y - d), (x - d, y)], color="ink", width=PART, closed=True)
    b.label((x, y + 0.08), "+", pos="center", size="footnotesize")
    b.label((x, y - 0.09), "-", pos="center", size="footnotesize")
    ph.wire(b, [(x, y + d), (x, 1.2), (2.3, 1.2)])
    terminal(b, (2.3, 1.2), r"v_\mathrm{out}", pos="right")
    ph.wire(b, [(x, y - d), (x, 0.25)])
    ground(b, (x, 0.25))
    b.label((x - d - 0.02, y), r"A_0(v_+ - v_-)", pos="left", size="footnotesize")
    b.caption = "the model"

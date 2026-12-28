"""E2, Chapter 5, fig:opa-ranges. The ranges of the voltages of the MCP6002 [microchip2020mcp6002] and the OPA2134
[ti2024opa2134] at 25 degC with a load of 10 kohm, measured from the lower supply.

MCP6002: inputs from 0.3 V below the lower supply to 0.3 V above the upper one; the output to within 25 mV of each;
the supply from 1.8 V to 6.0 V, so it may not run on 9 V.
OPA2134: inputs from 2.5 V above the lower supply to 3.5 V below the upper one; the output from 0.5 V above the
lower supply to 1.2 V below the upper one; the supply from 5 V to 36 V.

(a) On 5 V: MCP6002 inputs -0.3..5.3 V, output 0.025..4.975 V; OPA2134 inputs 2.5..1.5 V, which is empty.
(b) On 9 V: OPA2134 inputs 2.5..5.5 V, output 0.5..7.8 V, and the reference 4.5 V inside both.
"""

from phb.figlib import FILL, FULL, figure, style, tint

MCP_IN, MCP_OUT = (-0.3, 0.3), (0.025, -0.025)          # offsets from the lower and the upper supply (V)
OPA_IN, OPA_OUT = (2.5, -3.5), (0.5, -1.2)
assert 5.0 + OPA_IN[1] < OPA_IN[0]                       # no input range on 5 V
assert (OPA_IN[0], 9.0 + OPA_IN[1]) == (2.5, 5.5) and (OPA_OUT[0], 9.0 + OPA_OUT[1]) == (0.5, 7.8)

ALT = ("Two panels of vertical bars between two horizontal lines, the lower supply at 0 volts and the upper supply. "
       "(a) On 5 volts. For the MCP6002 a light bar, the inputs, runs from a little below 0 to a little above 5 "
       "volts, and a dark bar, the output, from 0.025 to 4.975 volts. For the OPA2134 there is no light bar, and a "
       "note says that its inputs have no range. (b) On 9 volts. The MCP6002 is marked as not allowed, since its "
       "supply may not pass 6 volts. For the OPA2134 the light bar runs from 2.5 to 5.5 volts and the dark bar from "
       "0.5 to 7.8 volts; a dashed line at 4.5 volts, the reference, crosses both.")

SCALE, W = 0.17, 0.22                                     # inches per volt; the width of a bar (in)


def bar(c, x, lo, hi, dark):
    y0, y1 = lo * SCALE, hi * SCALE
    box = [(x, y0), (x + W, y0), (x + W, y1), (x, y1)]
    c.path(box, color="ink", width=0.6, closed=True, fill=tint("accent", 0.2 if dark else 0.75), layer=FILL)


def panel(c, vdd):
    top = vdd * SCALE
    for y, name in ((0.0, "0"), (top, rf"{vdd:g}\ \mathrm{{V}}")):
        c.path([(-0.1, y), (2.2, y)], color="ink", width=style.CTRL)
        c.label((-0.1, y), name, pos="left", size="footnotesize", gap=3)
    for x0, name in ((0.25, r"\mathrm{MCP6002}"), (1.3, r"\mathrm{OPA2134}")):
        c.label((x0 + W, -0.3 * SCALE - 0.02), name, pos="below", size="footnotesize", gap=3)
    if vdd <= 6.0:
        bar(c, 0.25, MCP_IN[0], vdd + MCP_IN[1], False)
        bar(c, 0.25 + W, MCP_OUT[0], vdd + MCP_OUT[1], True)
    else:
        c.label((0.25 + W, top / 2), r"\mathrm{not\ on}\ 9\ \mathrm{V}", pos="center", size="footnotesize")
    lo, hi = OPA_IN[0], vdd + OPA_IN[1]
    if hi > lo:
        bar(c, 1.3, lo, hi, False)
    else:
        c.label((1.3 + W, top / 2), r"\mathrm{no\ input\ range}", pos="center", size="footnotesize")
    if hi > lo:
        bar(c, 1.3 + W, OPA_OUT[0], vdd + OPA_OUT[1], True)
        c.path([(1.15, vdd / 2 * SCALE), (1.95, vdd / 2 * SCALE)], color="ink", width=style.CTRL, dash="dashed")
        c.label((1.95, vdd / 2 * SCALE), r"V_\mathrm{ref}", pos="right", size="footnotesize", gap=2)


@figure("e2-05-ranges", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def ranges(a, b):
    panel(a, 5.0)
    a.caption = "on 5 V"
    panel(b, 9.0)
    b.caption = "on 9 V"

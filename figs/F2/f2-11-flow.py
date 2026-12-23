"""F2, Chapter 11, fig:mcp-flow. The steps of the Monte Carlo method of JCGM 101 (sec:mcp-method).

Seven boxes from the top down, joined by arrows, and one arrow back from the last box to the fourth for a result that
is not yet stable (the adaptive procedure). Nothing here is computed.
"""

from phb.figlib import figure, style, tint

STEPS = (
    r"\text{model } Y = f(X_1, \dots, X_N)",
    r"\text{a distribution for each input } X_i",
    r"\text{the number of trials } M",
    r"M \text{ draws of every input}",
    r"M \text{ values of } Y \text{ from the model}",
    r"\text{the values sorted}",
    r"\tilde{y},\ u(\tilde{y}) \text{ and a coverage interval}",
)
W, H, GAP = 3.2, 0.3, 0.16
X0 = 0.0
assert len(STEPS) == 7

ALT = ("A flow diagram of seven boxes, one under the other, joined by downward arrows. From the top: model Y = f(X1, "
       "..., XN); a distribution for each input Xi; the number of trials M; M draws of every input; M values of Y from"
       " the model; the values sorted; y tilde, u(y tilde) and a coverage interval. On the right, an arrow labelled "
       "not stable leaves the last box and goes up to the fourth box.")


def top(i):
    return -(H + GAP) * i


@figure("f2-11-flow", size=(4.8, 3.0), alt=ALT)
def flow(c):
    for i, text in enumerate(STEPS):
        y = top(i)
        c.rounded_rect(X0, y - H, X0 + W, y, 0.06, color="accent", width=style.VECTOR, fill=tint("accent", 0.85))
        c.label((X0 + W / 2, y - H / 2), text, pos="center")
        if i:
            c.arrow((X0 + W / 2, top(i - 1) - H), (X0 + W / 2, y), color="ink", width=style.VECTOR)
    xr = X0 + W + 0.25
    y6, y3 = top(6) - H / 2, top(3) - H / 2
    c.segment((X0 + W, y6), (xr, y6), color="ink", width=style.VECTOR)
    c.segment((xr, y6), (xr, y3), color="ink", width=style.VECTOR)
    c.arrow((xr, y3), (X0 + W, y3), color="ink", width=style.VECTOR)
    c.label((xr, (y6 + y3) / 2), r"\text{not stable}", pos="right", gap=3)

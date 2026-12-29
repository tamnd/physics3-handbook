"""E2, Chapter 8: the shared numbers and tools of the figures of Digital logic.

The circuit parts and the plots (Frame) come from the physics kit, phb.figlib.physics, and the ground and the terminal
from the module of Chapter 1. This module adds what neither has: the symbols of the logic gates, with any rotation;
the box of a D flip-flop and of other blocks; plain MOSFET symbols for a CMOS inverter; the logic levels of the 74HC
family from its data sheets [ti2021sn74hc04]; a model of the CMOS inverter, two square-law MOSFETs of equal
strength; and the tools that draw a logic waveform and compute the outputs of a flip-flop and of a counter, so that
every figure draws what the text says.
"""

from __future__ import annotations

import math

PART = 0.9                                   # the width (pt) of wires and parts, as in the physics kit
WAVE = 1.0                                   # the width (pt) of a logic waveform

# ---------------------------------------------------------------------------------------------- the 74HC levels
# The 74HC04 at V_CC = 4.5 V and 25 degC [ti2021sn74hc04]: the input limits, and the output limits with a load of
# 20 uA and of 4 mA (V)
V_CC45 = 4.5
V_IH45, V_IL45 = 3.15, 1.35
V_OH45, V_OL45 = 4.4, 0.1
V_OH45_4MA, V_OL45_4MA = 3.98, 0.26
# At 5.0 V, the text: input limits 0.7 and 0.3 of the supply, a light output within 0.1 V of each supply
V_CC = 5.0
V_IH, V_IL = 0.7 * V_CC, 0.3 * V_CC
V_OH, V_OL = V_CC - 0.1, 0.1
assert abs((V_OH45 - V_IH45) - 1.25) < 1e-9 and abs((V_IL45 - V_OL45) - 1.25) < 1e-9
assert abs((V_OH - V_IH) - 1.4) < 1e-9 and abs((V_IL - V_OL) - 1.4) < 1e-9
assert abs((V_OH45_4MA - V_IH45) - 0.83) < 1e-9 and abs((V_IL45 - V_OL45_4MA) - 1.09) < 1e-9

# ---------------------------------------------------------------------------------------------- the CMOS model
# Two MOSFETs of equal strength with thresholds of 0.7 V on 5.0 V. Each passes k/2 (v_GS - V_T)^2 (1 + LAM v_DS)
# when saturated and k ((v_GS - V_T) v_DS - v_DS^2/2) (1 + LAM v_DS) below; k drops out of the transfer curve, and
# the small LAM keeps the steep part at half the supply from being vertical.
VT_MOS, LAM = 0.7, 0.02


def drain_current(vgs: float, vds: float) -> float:
    """The drain current of the model MOSFET (in units of k V^2) at vgs and vds (V), both taken positive."""
    vov = vgs - VT_MOS
    if vov <= 0 or vds <= 0:
        return 0.0
    if vds < vov:
        return (vov * vds - vds * vds / 2) * (1 + LAM * vds)
    return vov * vov / 2 * (1 + LAM * vds)


def inverter(vin: float, vdd: float = V_CC) -> float:
    """The output (V) of the model CMOS inverter at the input vin: the vout where the current of the n-channel
    MOSFET from the output to the ground equals that of the p-channel one from the supply, by bisection."""
    lo, hi = 0.0, vdd
    for _ in range(80):
        m = (lo + hi) / 2
        if drain_current(vin, m) > drain_current(vdd - vin, vdd - m):
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


assert inverter(1.5) > 4.85 and inverter(3.5) < 0.15 and abs(inverter(2.5) - 2.5) < 1e-6
assert inverter(0.0) > 4.999 and inverter(5.0) < 0.001 and inverter(2.3) > 4.0 and inverter(2.7) < 1.0

# ---------------------------------------------------------------------------------------------- the 74HC74 and the counters
# The 74HC74 at 4.5 V and 25 degC [ti2021sn74hc74]: the set-up time, the shortest clock pulse and the delay from the
# clock to the output, typical and largest (ns); the delay of a 74HC00 gate, the text rounds to 18 ns (ns)
T_SU, T_W, T_PD_TYP, T_PD_MAX = 20.0, 16.0, 20.0, 35.0
T_GATE = 18.0
assert abs(1e3 / (T_PD_MAX + 3 * T_GATE + T_SU) - 9.17) < 0.01


def toggles_on(changes, rising: bool = True, delay: float = 0.0, start: int = 0):
    """The output of a stage that divides by two, as a list of (t, level) from the start: it toggles `delay` after
    each rising edge (or falling edge, if not rising) of the input `changes`, a list of (t, level)."""
    out, q, prev = [(-math.inf, start)], start, changes[0][1]
    for t, v in changes[1:]:
        if v != prev and (v == 1) == rising:
            q = 1 - q
            out.append((t + delay, q))
        prev = v
    return out


def pulse_train(times, width: float):
    """A train of pulses that rise at `times` and last `width`, as a list of (t, level) from a low start."""
    out = [(-math.inf, 0)]
    for t in times:
        out += [(t, 1), (t + width, 0)]
    return out


def ripple(pulses, stages: int = 4, delay: float = 0.0):
    """The outputs Q_0 .. Q_{stages-1} of a ripple counter: Q_0 toggles on each rising edge of the pulses, and each
    later stage, clocked by the inverted output of the one before, toggles when that output falls."""
    qs = [toggles_on(pulses, True, delay)]
    for _ in range(1, stages):
        qs.append(toggles_on(qs[-1], False, delay))
    return qs


def level_at(changes, t: float) -> int:
    """The level of the waveform `changes`, a list of (t, level), at the time t (the last change at or before t)."""
    v = changes[0][1]
    for tc, vc in changes:
        if tc <= t:
            v = vc
    return v


def count_at(qs, t: float) -> int:
    """The binary number Q_{n-1} .. Q_0 that the outputs qs show at the time t."""
    return sum(level_at(q, t) << k for k, q in enumerate(qs))


_P = pulse_train([float(k) for k in range(1, 17)], 0.5)
_Q = ripple(_P)
assert [count_at(_Q, k + 0.25) for k in range(0, 17)] == [k % 16 for k in range(0, 17)]
_Q = ripple(pulse_train([0.0], 50.0), delay=20.0)
assert [count_at(_Q, t) for t in (-1, 10, 30, 50, 70, 90)] == [0, 0, 1, 1, 1, 1]
_Q = ripple(pulse_train([-800.0 + 100 * k for k in range(7)] + [0.0], 50.0), delay=T_PD_TYP)
assert [count_at(_Q, t) for t in (-10, 10, 30, 50, 70, 90)] == [7, 7, 6, 4, 0, 8]


# ---------------------------------------------------------------------------------------------- drawing tools
def _place(at, rot: float):
    """The map from the local coordinates of a symbol (pointing along +x) to the drawing: a turn by rot degrees
    and a shift to `at`."""
    x0, y0 = float(at[0]), float(at[1])
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda x, y: (x0 + cr * x - sr * y, y0 + sr * x + cr * y)


def _quad(p0, p1, p2, n: int = 16):
    """n + 1 points on the quadratic Bezier curve from p0 to p2 with the control point p1."""
    out = []
    for k in range(n + 1):
        t = k / n
        a, b, d = (1 - t) ** 2, 2 * t * (1 - t), t * t
        out.append((a * p0[0] + b * p1[0] + d * p2[0], a * p0[1] + b * p1[1] + d * p2[1]))
    return out


def gate(c, kind: str, at, s: float = 0.5, rot: float = 0.0, inputs: int = 2, lead: float | None = None,
         color: str = "ink"):
    """The symbol of a logic gate (NOT, AND, OR, NAND, NOR, XOR, XNOR or BUF) of height s whose back is centred on
    `at`, pointing along +x turned by rot degrees. The inputs come in at a quarter of the height above and below the
    middle (one input at the middle), the output leaves at the front. Gives back the ends of the leads: "A" (the
    upper input, or the only one), "B" (the lower), "Y" (the output), and "back", the middle of the back."""
    P = _place(at, rot)
    lead = 0.3 * s if lead is None else lead
    h = s
    kind = kind.upper()
    bub = kind in ("NOT", "NAND", "NOR", "XNOR")
    rb = 0.075 * s
    b = 0.16 * s                             # how far the curved back of an OR reaches into the body

    def back_x(y: float) -> float:
        if kind in ("OR", "NOR", "XOR", "XNOR"):
            return b * (1 - (2 * y / h) ** 2)
        return 0.0

    if kind in ("NOT", "BUF"):
        h = 0.8 * s
        w = 0.8 * s
        body = [(0, h / 2), (w, 0), (0, -h / 2)]
        inputs = 1
    elif kind in ("AND", "NAND"):
        w = 1.0 * s
        r = h / 2
        body = [(0, h / 2), (w - r, h / 2)]
        body += [(w - r + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(90, -91, -6)]
        body += [(0, -h / 2)]
    else:
        w = 1.1 * s
        body = _quad((0, h / 2), (0.55 * w, h / 2), (w, 0))
        body += _quad((w, 0), (0.55 * w, -h / 2), (0, -h / 2))[1:]
        body += _quad((0, -h / 2), (2 * b, 0), (0, h / 2))[1:-1]
    c.path([P(*p) for p in body], color=color, width=PART, closed=True)
    shift = 0.0
    if kind in ("XOR", "XNOR"):
        shift = -0.13 * s
        c.path([P(*p) for p in _quad((shift, -h / 2), (shift + 2 * b, 0), (shift, h / 2))], color=color,
               width=PART)
    x_out = w
    if bub:
        c.circle(P(w + rb, 0), rb, color=color, width=PART)
        x_out = w + 2 * rb
    y_end = x_out + lead
    c.path([P(x_out, 0), P(y_end, 0)], color=color, width=PART)
    ys = [0.0] if inputs == 1 else [h / 4, -h / 4]
    ends = []
    for y in ys:
        xb = back_x(y) + shift if shift else back_x(y)
        x_in = -lead + (shift if shift else 0.0)
        c.path([P(x_in, y), P(xb, y)], color=color, width=PART)
        ends.append(P(x_in, y))
    out = {"A": ends[0], "Y": P(y_end, 0), "back": P(0, 0)}
    if len(ends) > 1:
        out["B"] = ends[1]
    return out


def block(c, x0: float, y0: float, x1: float, y1: float, color: str = "ink"):
    """A plain rectangle for a block of logic."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=PART, closed=True)


def dff(c, at, w: float = 0.7, h: float = 0.9, lead: float = 0.2, names: bool = True, color: str = "ink",
        size: str = "footnotesize"):
    """The box of a D flip-flop with its lower left corner at `at`: the input D and the clock (a small triangle) on
    the left, Q and its inverse on the right. Gives back the ends of the leads {"D", "C", "Q", "Qb"} and the corners
    {"top", "bot"} (the middles of the top and the bottom)."""
    x0, y0 = float(at[0]), float(at[1])
    x1, y1 = x0 + w, y0 + h
    block(c, x0, y0, x1, y1, color)
    yh, yl = y0 + 0.72 * h, y0 + 0.28 * h
    leads = {"D": (x0 - lead, yh), "C": (x0 - lead, yl), "Q": (x1 + lead, yh), "Qb": (x1 + lead, yl)}
    c.path([leads["D"], (x0, yh)], color=color, width=PART)
    c.path([leads["C"], (x0, yl)], color=color, width=PART)
    c.path([(x1, yh), leads["Q"]], color=color, width=PART)
    c.path([(x1, yl), leads["Qb"]], color=color, width=PART)
    k = 0.09 * h
    c.path([(x0, yl + k), (x0 + 1.3 * k, yl), (x0, yl - k)], color=color, width=PART)
    if names:
        c.label((x0 + 0.04, yh), "D", pos="right", size=size, color=color)
        c.label((x1 - 0.04, yh), "Q", pos="left", size=size, color=color)
        c.label((x1 - 0.04, yl), r"\overline{Q}", pos="left", size=size, color=color)
    leads["top"] = ((x0 + x1) / 2, y1)
    leads["bot"] = ((x0 + x1) / 2, y0)
    return leads


def fet(c, at, s: float = 0.5, p: bool = False, color: str = "ink"):
    """A plain MOSFET of the enhancement kind with its gate plate at `at` (no circle and no body diode): the gate lead
    comes in from the left; for an n-channel part the drain leaves at the top and the source at the bottom, and the
    arrow of the body points in; for a p-channel part the source is at the top and the arrow points out. The body is
    joined to the source. Gives back the points of the leads {"G", "D", "S"}."""
    x, y = float(at[0]), float(at[1])
    h = s / 2
    c.path([(x, y - 0.3 * s), (x, y + 0.3 * s)], color=color, width=1.2)
    g = (x - 0.45 * s, y)
    c.path([g, (x, y)], color=color, width=PART)
    xc = x + 0.1 * s
    for a0, a1 in ((0.2, 0.36), (-0.08, 0.08), (-0.36, -0.2)):
        c.path([(xc, y + a0 * s), (xc, y + a1 * s)], color=color, width=1.6)
    xd = x + 0.45 * s
    top = (xd, y + h + 0.12 * s)
    bot = (xd, y - h - 0.12 * s)
    c.path([(xc, y + 0.28 * s), (xd, y + 0.28 * s), top], color=color, width=PART)
    c.path([(xc, y - 0.28 * s), (xd, y - 0.28 * s), bot], color=color, width=PART)
    ys = 0.28 * s if p else -0.28 * s           # the body goes to the source
    c.path([(xd, y), (xd, y + ys)], color=color, width=PART)
    if p:
        c.path([(xc + 0.02 * s, y), (xd, y)], color=color, width=PART, arrow="->")
        return {"G": g, "S": top, "D": bot}
    c.path([(xd, y), (xc + 0.02 * s, y)], color=color, width=PART, arrow="->")
    return {"G": g, "D": top, "S": bot}


def wave(c, changes, tx, y: float, h: float, t0: float, t1: float, color: str = "ink", width: float = WAVE,
         name: str | None = None, size: str = "footnotesize"):
    """A logic waveform from t0 to t1: `changes` is a list of (t, level) with level 0 or 1 (or any number between,
    for a level in the middle), tx maps a time to x, and the levels 0 and 1 sit at y and y + h. The name goes on
    the left."""
    v = level_at(changes, t0)
    pts = [(tx(t0), y + v * h)]
    for t, nv in changes:
        if t0 < t < t1 and nv != v:
            pts += [(tx(t), y + v * h), (tx(t), y + nv * h)]
            v = nv
    pts.append((tx(t1), y + v * h))
    c.path(pts, color=color, width=width)
    if name:
        c.label((tx(t0) - 0.06, y + h / 2), name, pos="left", size=size, color=color)


def time_axis(c, tx, y: float, t0: float, t1: float, ticks, name: str, names=None, size: str = "footnotesize"):
    """A time axis at the height y from t0 to t1 with an arrow, ticks at `ticks` with their numbers (or `names`), and
    the name of the quantity with its unit at the right end."""
    c.path([(tx(t0), y), (tx(t1) + 0.12, y)], color="ink", width=0.5, arrow="->")
    names = names or [f"{t:g}" for t in ticks]
    for t, n in zip(ticks, names):
        c.tick((tx(t), y), length=2.5)
        if n:
            c.label((tx(t), y), n, pos="below", size=size)
    c.label((tx(t1) + 0.14, y), name, pos="right", size=size)


def edge_line(c, x: float, y0: float, y1: float):
    """A dotted vertical line from y0 to y1 that marks an edge of the clock."""
    c.path([(x, y0), (x, y1)], color="muted", width=0.5, dash="dotted")


def divider(c, at, w: float = 0.55, h: float = 0.8, size: str = "footnotesize"):
    """A D flip-flop that divides by two: the box of dff with its lower left corner at `at`, and its inverted output
    taken over the top of the box back to its input D. Gives back the leads of dff and "tap", the point on the line
    of the inverted output where the loop leaves it (a junction if that line goes on)."""
    p = dff(c, at, w=w, h=h, lead=0.15, size=size)
    x0, y0 = float(at[0]), float(at[1])
    xt, yt = x0 + w + 0.3, y0 + h + 0.15
    c.path([p["Qb"], (xt, p["Qb"][1]), (xt, yt), (x0 - 0.35, yt), (x0 - 0.35, p["D"][1]), p["D"]], color="ink",
           width=PART)
    p["tap"] = (xt, p["Qb"][1])
    return p

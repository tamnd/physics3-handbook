"""E2, Chapter 7, fig:nse-amp-rs. The noise at the input of an amplifier against the source resistance R_s, on log
scales from 10 ohm to 10 Gohm, at 293.15 K and 1 kHz: the voltage noise e_n (flat), the current noise i_n R_s (slope
1), the Johnson noise sqrt(4 k_B T R_s) of the source (slope one half, dashed) and the root of their sum,
eq:nse-amp-total (thick). (a) The OPA2134, e_n = 8 nV/sqrt Hz and i_n = 3 fA/sqrt Hz: the Johnson noise is the largest
from 3.95 kohm to 1.80 Gohm. (b) The NE5534A, 3.5 nV/sqrt Hz and 0.4 pA/sqrt Hz: from 757 ohm to 101 kohm.
"""

import math

from _e2_02 import log_ticks
from _e2_07 import T_ROOM, johnson
from _e2_07lab import NE, OPA, amp_total

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Y0, Y1 = -1.0, 5.0                           # log10 of nV/sqrt Hz: 0.1 nV to 100 uV
NAMES = {1: r"10\ \Omega", 4: r"10\ \mathrm{k}\Omega", 7: r"10\ \mathrm{M}\Omega", 10: r"10\ \mathrm{G}\Omega"}
assert abs(math.sqrt(amp_total(OPA, 1e4)) - 15.0e-9) < 0.1e-9 and abs(math.sqrt(amp_total(NE, 1e4)) - 13.8e-9) < 0.1e-9


def lg_nv(s: float) -> float:
    return math.log10(math.sqrt(s) / 1e-9)


def span(fn) -> tuple[float, float]:
    """The range of log10 R_s within 1..10 where the root of fn (rising or flat in R_s) stays inside Y0..Y1."""
    def cut(level, a, b):
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if lg_nv(fn(10 ** m)) < level else (a, m)
        return (a + b) / 2
    lo = 1.0 if lg_nv(fn(10.0)) >= Y0 else cut(Y0, 1.0, 10.0)
    hi = 10.0 if lg_nv(fn(1e10)) <= Y1 else cut(Y1, 1.0, 10.0)
    return lo, hi


def panel(c, chip, words: str, jx: float, jpos: str):
    en, i_n = chip
    f = ph.Frame(c, (1, 10), (Y0, Y1), box=(0, 0, 2.2, 1.7))
    f.axes(r"R_\mathrm{s}", r"\sqrt{S_V}", "", r"nV/\sqrt{Hz}", xticks=[], yticks=[-1, 1, 3, 5],
           yticklabels=["0.1", "10", "1000", "100000"], grid=False)
    log_ticks(c, f, 1, 10, Y0, NAMES)
    parts = [
        (lambda r: en ** 2, "ink", None),
        (lambda r: (i_n * r) ** 2, "ink", None),
        (lambda r: johnson(r, T_ROOM), "ink", "dashed"),
    ]
    for fn, col, dash in parts:
        f.curve(lambda lg, fn=fn: lg_nv(fn(10 ** lg)), *span(fn), n=60, color=col, width=style.CTRL, dash=dash)
    tot = lambda r: amp_total(chip, r)         # noqa: E731
    f.curve(lambda lg: lg_nv(tot(10 ** lg)), *span(tot), n=300, color="accent", width=style.CURVE)
    c.label(f(1.1, lg_nv(en ** 2)), r"e_\mathrm{n}", pos="above right", size="footnotesize")
    xi = math.log10(10 ** (Y0 + 0.5) * 1e-9 / i_n)
    c.label(f(xi, Y0 + 0.5), r"i_\mathrm{n}R_\mathrm{s}", pos="right", size="footnotesize")
    c.label(f(jx, lg_nv(johnson(10 ** jx))), r"\sqrt{4k_\mathrm{B}TR_\mathrm{s}}", pos=jpos,
            size="footnotesize")
    c.text(f(1.1, Y1 - 0.3), words, pos="right", size="footnotesize")
    return f


ALT = ("Two graphs of noise density against source resistance, both on logarithmic scales, the resistance from 10 "
       "ohms to 10 gigaohms. Each shows a flat line for the voltage noise of the amplifier, a steep rising line for "
       "its current noise times the resistance, a dashed line of half the slope for the Johnson noise of the "
       "source, and a thick curve for the total. For the OPA2134 the thick curve follows the flat line at 8 "
       "nanovolts per root hertz up to a few kilohms, then the dashed line up to about a gigohm. For the NE5534A it "
       "follows the flat line at 3.5 up to under a kilohm, the dashed line only to about 100 kilohms, and then the "
       "steep line.")


@figure("e2-07-amp-rs", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def amp_rs(a, b):
    panel(a, OPA, "OPA2134", 2.1, "below right")
    a.caption = "a field-effect input"
    panel(b, NE, "NE5534A", 8.5, "below")
    b.caption = "a bipolar input"

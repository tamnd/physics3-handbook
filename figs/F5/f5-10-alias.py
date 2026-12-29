"""F5, Chapter 10, fig:fft-alias. Aliasing, as Example_alias of sampling_test.go and eq:fft-alias.

(a) sin(2 pi 7 t) over 1 s (black), its samples at t = j/8 for j = 0 to 8 (dots), and sin(2 pi (-1) t), the alias
through the same samples (accent, dashed). (b) The frequency shown, |f - m fs| with m the whole number nearest f/fs,
against f from 0 to 20 Hz at fs = 8 Hz; dotted lines at the Nyquist frequency 4 Hz and at fs; the case f = 7 Hz
(hollow dot) shows at 1 Hz.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FS = 8.0
TS = [i / 800 for i in range(801)]
for j in range(9):
    assert abs(math.sin(2 * math.pi * 7 * j / 8) + math.sin(2 * math.pi * j / 8)) < 1e-12


def alias(f):
    return abs(f - math.floor(f / FS + 0.5) * FS)


FREQ = [i / 20 for i in range(401)]
assert alias(7) == 1 and alias(30000 / 48000 * FS) == 18000 / 48000 * FS

ALT = ("Two plots side by side. Left, a fast black sine of seven cycles over one second, from -1 to 1, and a slow "
       "dashed accent curve of one cycle that starts at 0, falls to -1 at a quarter second and rises to 1 at three "
       "quarters. Nine dots, one every eighth of a second, lie on both curves. Right, the frequency shown, from 0 to "
       "4.5 Hz, against the frequency of the sine from 0 to 20 Hz: a zigzag that rises along the diagonal to 4 at "
       "4 Hz, falls to 0 at 8 Hz, rises to 4 at 12 Hz, and so on. Dotted vertical lines mark 4 and 8 Hz. A hollow "
       "dot at 7 Hz sits at the height 1.")


@figure("f5-10-alias", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def alias_fig(a, b):
    g = ph.Frame(a, (0, 1.05), (-1.35, 1.35), box=(0, 0, 2.3, 1.8))
    g.axes("t", "x", "s", "", xticks=[0, 0.25, 0.5, 0.75, 1], xticklabels=["0", "", "0.5", "", "1"],
           yticks=[-1, 0, 1], grid=False, xat=-1.35)
    g.curve(([0, 1.05], [0, 0]), color="muted", width=style.CONSTR)
    g.curve((TS, [math.sin(2 * math.pi * 7 * t) for t in TS]), color="ink", width=style.CTRL)
    g.curve((TS, [-math.sin(2 * math.pi * t) for t in TS]), color="accent", width=style.CURVE, dash="dashed")
    for j in range(9):
        g.point(j / 8, math.sin(2 * math.pi * 7 * j / 8), r=2.0)
    a.caption = "7 Hz and its alias, $f_\\mathrm{s} = 8$ Hz"
    h = ph.Frame(b, (0, 20.5), (0, 5.4), box=(0, 0, 2.3, 1.8))
    h.axes("f", "f_\\mathrm{alias}", "Hz", "Hz", xticks=[0, 4, 8, 12, 16, 20], yticks=[0, 1, 2, 3, 4], grid=False)
    for v in (4, 8):
        h.curve(([v, v], [0, 4.3]), color="muted", width=style.CONSTR, dash="dotted")
    h.curve((FREQ, [alias(f) for f in FREQ]), color="accent", width=style.CURVE)
    h.point(7, 1, r=2.2, hollow=True)
    b.label(h(4, 4.3), "f_\\mathrm{s}/2", pos="above")
    b.label(h(8, 4.3), "f_\\mathrm{s}", pos="above")
    b.caption = "the frequency shown"

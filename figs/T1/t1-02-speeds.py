"""T1, Chapter 2, fig:gas-speeds. The root-mean-square speed of the molecules of gases.

v_rms = sqrt(3 R T / M). (a) Bars for six gases at 300 K, with the molar masses in g/mol: H2 2.016, He 4.003,
N2 28.014, O2 31.999, Ar 39.948, CO2 44.010; asserted 1927, 1367, 517, 484, 433 and 412 m/s. (b) v_rms of helium and
nitrogen against T from 0 to 1000 K, curves that grow as sqrt(T); a dotted line marks 300 K.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R = 8.314462618
GASES = [(r"\mathrm{H_2}", 2.016), (r"\mathrm{He}", 4.003), (r"\mathrm{N_2}", 28.014), (r"\mathrm{O_2}", 31.999),
         (r"\mathrm{Ar}", 39.948), (r"\mathrm{CO_2}", 44.010)]


def vrms(t, m):
    return math.sqrt(3 * R * t / (m / 1000))


V300 = [round(vrms(300, m)) for _, m in GASES]
assert V300 == [1927, 1367, 517, 484, 433, 412]
assert round(vrms(1000, 4.003)) == 2496 and round(vrms(1000, 28.014)) == 944

ALT = ("Two graphs. (a) A bar chart of the root-mean-square speed of the molecules at 300 kelvins, in metres per "
       "second from 0 to 2000: hydrogen 1927, helium 1367, nitrogen 517, oxygen 484, argon 433 and carbon dioxide "
       "412. (b) The root-mean-square speed in metres per second, from 0 to 2500, against the temperature in kelvins, "
       "from 0 to 1000, for helium and nitrogen: two curves that rise steeply from zero and then more slowly, as "
       "the square root of the temperature, to 2496 for helium and 944 for nitrogen. A dotted line marks 300 "
       "kelvins.")


@figure("t1-02-speeds", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def speeds(a, b):
    f = ph.Frame(a, (0, 6.3), (0, 2400), box=(0, 0, 2.2, 1.8))
    f.axes("", r"v_\mathrm{rms}", "", "m/s", xticks=[], yticks=[0, 500, 1000, 1500, 2000], over=(0.0, 0.15),
           grid=False)
    for i, ((name, _), v) in enumerate(zip(GASES, V300)):
        x = i + 0.7
        a.polygon([f(x - 0.3, 0), f(x + 0.3, 0), f(x + 0.3, v), f(x - 0.3, v)], fill=tint("accent", 0.55),
                  color="ink", width=style.CTRL)
        a.label(f(x, 0), name, pos="below", gap=3)
        a.label(f(x, v), str(v), pos="above", gap=2)
    a.caption = "at 300 K"

    g = ph.Frame(b, (0, 1000), (0, 2500), box=(0, 0, 2.2, 1.8))
    g.axes("T", r"v_\mathrm{rms}", "K", "m/s", xticks=[0, 250, 500, 750, 1000],
           yticks=[0, 500, 1000, 1500, 2000, 2500], over=0.15)
    b.path([g(300, 0), g(300, 2500)], color="muted", width=style.CONSTR, dash="dotted")
    for (name, m), col in ((GASES[1], "accent"), (GASES[2], tint("accent", 0.45))):
        g.curve(lambda t, m=m: vrms(t, m), 0, 1000, color=col, width=style.VECTOR)
        b.label(g(1000, vrms(1000, m)), name, pos="right", gap=3)
    b.caption = "against temperature"

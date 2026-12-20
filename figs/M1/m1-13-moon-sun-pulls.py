"""M1, Chapter 13, fig:moon-sun-pulls. The numbers of ex:moon-sun-tides on linear scales. (a) The pull per unit mass
GM/d^2 of the Moon and of the Sun at the centre of the Earth: the Sun pulls about 180 times harder. (b) The tidal
acceleration 2GMR/d^3 of each at the surface of the Earth, on the line to the body: the Moon gives 2.18 times more."""

from phb.figlib import FULL, figure, style, tint

from _m1_13 import AU, D_MOON, GM_MOON, GM_SUN, TID_MOON, TID_SUN, Frame

ALT = ("Two bar charts, each with a bar for the Moon and a bar for the Sun. Left: the pull at the centre of the "
       "Earth, in units of ten to the minus 3 metres per second squared. The Sun gives 5.93 and the Moon 0.033, a "
       "bar too thin to see. Right: the tidal acceleration at the surface, in units of ten to the minus 7 metres "
       "per second squared. The Moon gives 11.0 and the Sun 5.06, about half as much.")

PULL_MOON, PULL_SUN = GM_MOON / D_MOON ** 2, GM_SUN / AU ** 2
assert abs(PULL_MOON - 3.32e-5) < 0.005e-5 and abs(PULL_SUN - 5.93e-3) < 0.005e-3
assert abs(PULL_SUN / PULL_MOON - 180) < 2                    # "180 times harder"
assert abs(TID_MOON - 1.10e-6) < 0.005e-6 and abs(TID_SUN - 5.06e-7) < 0.005e-7
assert abs(TID_MOON / TID_SUN - 2.18) < 0.005

ROWS = [("Moon", "accent"), ("Sun", "muted")]


def bars(c, values, xr, xticks, xlabel, fmts):
    f = Frame(c, xr, (0, 2), (0.0, 0.0, 3.0, 1.2))
    f.axes(xlabel="", xticks=xticks, grid=False)
    c.label(f((xr[0] + xr[1]) / 2, 0), xlabel, pos="below", gap=14)
    for i, ((name, col), v, fmt) in enumerate(zip(ROWS, values, fmts)):
        y = 1.5 - i
        a, b = f(0, y - 0.28), f(v, y + 0.28)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], color=col, width=style.VECTOR, closed=True,
               fill=tint(col, 0.6 if col == "accent" else 0.8))
        c.label(f(v, y), fmt.format(v), pos="right", gap=3)
        c.text(f(0, y), name, pos="left", gap=4)


@figure("m1-13-moon-sun-pulls", size=(FULL, 1.7), panels=2, share=False, alt=ALT)
def pulls(a, b):
    bars(a, [1e3 * PULL_MOON, 1e3 * PULL_SUN], (0, 7), [0, 2, 4, 6],
         "GM/d^2\\,(10^{-3}\\,\\mathrm{m/s^2})", ["{:.3f}", "{:.2f}"])
    a.caption = "the pull at the centre"
    bars(b, [1e7 * TID_MOON, 1e7 * TID_SUN], (0, 13), [0, 4, 8, 12],
         "2GMR/d^3\\,(10^{-7}\\,\\mathrm{m/s^2})", ["{:.1f}", "{:.2f}"])
    b.caption = "the tidal acceleration at the surface"

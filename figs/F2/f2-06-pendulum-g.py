"""F2, Chapter 6, fig:prp-pendulum-g. The budget of g in ex:prp-pendulum (_f2_06).

(a) The two contributions |c_L| u(L) = 0.0245 m/s^2 and |c_T| u(T) = 0.0219 m/s^2 as horizontal bars, with the
combined standard uncertainty u_c(g) = 0.0329 m/s^2 as a bar below them. (b) The same three numbers as the sides of a
right triangle, the contributions as the legs and u_c(g) as the hypotenuse, with the square on each side; the
squares on the legs are 55.7 and 44.3 percent of the square on the hypotenuse. The asserts check the printed
numbers.
"""

from _f2_06 import SHARE_L, UC_G, UL_G, UT_G

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

LAB_L, LAB_T, LAB_C = f"{UL_G:.4f}", f"{UT_G:.4f}", f"{UC_G:.4f}"
PCT_L, PCT_T = f"{100 * SHARE_L:.1f}", f"{100 * (1 - SHARE_L):.1f}"
assert (LAB_L, LAB_T, LAB_C) == ("0.0245", "0.0219", "0.0329") and (PCT_L, PCT_T) == ("55.7", "44.3")
assert abs(UL_G ** 2 + UT_G ** 2 - UC_G ** 2) < 1e-15

ALT = ("Two panels. (a) Three horizontal bars on an axis of u in metres per second squared from 0 to 0.03: length, "
       "0.0245; period, 0.0219; and below them, longer and shaded differently, u_c(g), 0.0329. (b) A right "
       "triangle with a horizontal leg labelled 0.0245 and a vertical leg labelled 0.0219, and a square on each "
       "side. The square below the horizontal leg is labelled length, 55.7 percent; the square beside the vertical "
       "leg is labelled period, 44.3 percent; the square on the hypotenuse is labelled u_c(g) = 0.0329, 100 "
       "percent.")

K = 100.0          # drawing units per m/s^2 in (b)


@figure("f2-06-pendulum-g", size=(FULL, 2.6), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def pendulum_g(a, b):
    f = ph.Frame(a, (0, 0.035), (0, 3.2), box=(0, 0, 1.9, 1.8))
    f.axes("", "", "", "", xticks=(0, 0.01, 0.02, 0.03), yticks=[], grid=False, over=0.12)
    a.label(f(0.0175, 0) + (0, -0.32), r"u\;(\mathrm{m/s^2})", pos="below", gap=0)
    rows = ((2.7, UL_G, r"\text{length}", LAB_L, "muted"), (1.8, UT_G, r"\text{period}", LAB_T, "muted"),
            (0.6, UC_G, r"u_\mathrm{c}(g)", LAB_C, "accent"))
    for y, v, name, lab, col in rows:
        a.polygon([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], color=col, width=style.CTRL,
                  fill=tint(col, 0.55))
        a.label(f(0, y), name, pos="left", gap=4)
        a.label(f(v, y), lab, pos="right", gap=3)
    a.caption = "the contributions as bars"

    p, q = K * UL_G, K * UT_G
    o, r, s = (0.0, 0.0), (p, 0.0), (p, q)
    b.polygon([o, r, (p, -p), (0, -p)], color="muted", width=style.CTRL, fill=tint("muted", 0.8))
    b.polygon([r, (p + q, 0), (p + q, q), s], color="muted", width=style.CTRL, fill=tint("muted", 0.8))
    b.polygon([o, s, (p - q, p + q), (-q, p)], color="accent", width=style.CTRL, fill=tint("accent", 0.85))
    b.segment(o, r, color="ink", width=style.CURVE)
    b.segment(r, s, color="ink", width=style.CURVE)
    b.segment(o, s, color="accent", width=style.CURVE)
    b.right_angle(r, o, s)
    b.label((p / 2, 0), LAB_L, pos="below", gap=2)        # just under its leg, above the word in the square
    b.label((p, 0.3 * q), LAB_T, pos="left", gap=3)      # low in the triangle, clear of the hypotenuse
    b.label((p / 2, -p / 2 + 0.25), r"\text{length}", pos="center", gap=0)
    b.label((p / 2, -p / 2 - 0.3), rf"{PCT_L}\%", pos="center", gap=0)
    b.label((p + q / 2, q / 2 + 0.25), r"\text{period}", pos="center", gap=0)
    b.label((p + q / 2, q / 2 - 0.3), rf"{PCT_T}\%", pos="center", gap=0)
    m = ((p - q) / 2, (p + q) / 2)
    b.label((m[0], m[1] + 0.3), rf"u_\mathrm{{c}}(g) = {LAB_C}", pos="center", gap=0)
    b.label((m[0], m[1] - 0.3), r"100\%", pos="center", gap=0)
    b.caption = "the contributions as legs"

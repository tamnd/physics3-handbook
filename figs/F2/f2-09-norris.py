"""F2, Chapter 9, fig:lsq-norris. The NIST data set Norris and the digits the fit reproduces (sec:lsq-millikan).

Real data, data/F2/nist-strd-norris read by _f2_09. (a) The 36 points NO_X, NO_Y and the line NO_FIT, the unweighted
fit of this chapter. (b) The residuals NO_FIT.res against NO_X, with a dashed zero line; their spread grows with x
(NO_RES_LO below x = 20, NO_RES_HI above x = 700). (c) A bar for each of the five certified values, the intercept A,
the slope B, u(A), u(B) and s (NIST calls them B0, B1, u(B0), u(B1)), of its log relative error NO_LRE, the number of significant digits the
fit reproduces, and a dashed line at 15, the digits that NIST prints. The asserts check the numbers of the caption.
"""

from _f2_09 import NO_FIT, NO_LRE, NO_N, NO_RES_HI, NO_RES_LO, NO_X, NO_Y

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert NO_N == 36 == len(NO_X) == len(NO_Y)
assert (f"{min(NO_FIT.res):.2f}", f"{max(NO_FIT.res):.2f}") == ("-2.35", "1.79")
KEYS = ["B0", "B1", "u_B0", "u_B1", "s"]
NAMES = ["A", "B", "u(A)", "u(B)", "s"]
assert [f"{v:+.2f}" for v in (min(NO_RES_LO), max(NO_RES_LO), min(NO_RES_HI), max(NO_RES_HI))] == [
    "-0.66", "+0.56", "-2.35", "+1.79"]
assert list(NO_LRE) == KEYS
assert (f"{min(NO_LRE.values()):.1f}", f"{max(NO_LRE.values()):.1f}") == ("13.3", "14.4")
assert [f"{NO_LRE[k]:.1f}" for k in KEYS] == ["13.3", "14.4", "13.9", "14.0", "14.0"]
assert 0 <= min(NO_X) and max(NO_X) < 1000 and 0 <= min(NO_Y) and max(NO_Y) < 1000

ALT = ("Three panels. (a) A plot of y from 0 to 1000 against x from 0 to 1000: 36 dots spread along a straight "
       "line from near the origin to near (1000, 1000), every dot on the line. (b) The residuals d, from -3 to 3, "
       "against x from 0 to 1000, with a dashed line at 0: 36 dots between -2.35 and +1.79 that spread wider "
       "as x grows, from -0.66 to +0.56 below x = 20 and from -2.35 to +1.79 above x = 700. (c) Five bars, "
       "labelled A, B, u(A), u(B) and s, on a scale of digits from 0 to 16, with "
       "heights 13.3, 14.4, 13.9, 14.0 and 14.0, and a dashed level line at 15, labelled NIST.")


def data(c):
    f = ph.Frame(c, (0, 1000), (0, 1000), box=(0, 0, 1.6, 1.9))
    f.axes("x", "y", "", "", xticks=(0, 500, 1000), yticks=(0, 500, 1000), grid=False, over=0.12)
    f.curve(NO_FIT.at, 0, 1000, color="accent", width=style.VECTOR)
    for x, y in zip(NO_X, NO_Y):
        f.point(x, y, color="ink", r=1.4)


def residuals(c):
    f = ph.Frame(c, (0, 1000), (-3, 3), box=(0, 0, 1.6, 1.9))
    f.axes("x", "d", "", "", xticks=(0, 500, 1000), yticks=(-3, -2, -1, 0, 1, 2, 3), grid=False, over=0.12)
    c.segment(f(0, 0), f(1000, 0), color="muted", width=style.CTRL, dash="dashed")
    for x, d in zip(NO_X, NO_FIT.res):
        f.point(x, d, color="accent", r=1.4)


def digits(c):
    f = ph.Frame(c, (0, 5), (0, 16), box=(0, 0, 2.0, 1.9))
    f.axes("", r"\text{digits}", "", "", xticks=(), yticks=(0, 5, 10, 15), grid=False, over=(0.0, 0.12))
    for k, (key, name) in enumerate(zip(KEYS, NAMES)):
        v = NO_LRE[key]
        c.polygon([f(k + 0.2, 0), f(k + 0.8, 0), f(k + 0.8, v), f(k + 0.2, v)], color="accent", width=style.CTRL,
                  fill=tint("accent", 0.6))
        c.label(f(k + 0.5, 0), name, pos="below", gap=3 if k % 2 == 0 else 15)   # staggered, clear of each other
    c.segment(f(0, 15), f(5, 15), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(5, 15), r"\text{NIST}", pos="right", gap=3)


@figure("f2-09-norris", size=(5.3, 2.3), panels=3, share=False, ratios=(1, 1, 1.25), alt=ALT)
def norris(a, b, c):
    data(a)
    residuals(b)
    digits(c)

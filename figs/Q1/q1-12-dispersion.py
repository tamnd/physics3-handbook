"""Q1, Chapter 12, fig:wpk-dispersion. The angular frequency against the wave number, in arbitrary units, with a
marked point at k0 = 1. (a) Light, omega = c k (c = 1): the chord from the origin and the tangent at k0 are one line,
so v_p = v_g = c. (b) A free electron, omega = hbar k^2/2m with hbar/m = 1, so omega = k^2/2: the tangent at k0
is omega = k - 1/2 with the slope v_g = hbar k0/m = 1 = v, and the chord from the origin is omega = k/2 with half that
slope, v_p = v/2, eq:wpk-free. The program checks both slopes.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs of the angular frequency against the wave number, each with a marked point at the wave number k0. "
       "Graph a, labelled light: a straight line through the origin; the tangent at the point and the line from the "
       "origin to it are the same line, labelled v p equals v g equals c. Graph b, labelled electron: a parabola that "
       "starts flat at the origin; a dashed tangent at the point, labelled v g equals v, is steeper than a dotted "
       "line from the origin to the point, labelled v p equals v over 2.")

K0 = 1.0


def light(k):
    return k


def electron(k):
    return k * k / 2


def tangent(k):
    return electron(K0) + K0 * (k - K0)


def chord(k):
    return electron(K0) / K0 * k


H = 1e-6
assert abs((electron(K0 + H) - electron(K0 - H)) / (2 * H) - 1.0) < 1e-9
assert abs(chord(1.0) - 0.5) < 1e-12 and abs(tangent(K0) - electron(K0)) < 1e-12

BOX = (0, 0, 2.2, 1.7)


@figure("q1-12-dispersion", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def dispersion(a, b):
    g = ph.Frame(a, (0, 2), (0, 2), box=BOX)
    g.axes("k", r"\omega", None, None, xticks=(K0,), xticklabels=["k_0"], yticks=(), grid=False)
    g.curve(light, 0, 1.9, color="ink", width=style.CURVE)
    g.point(K0, light(K0), color="accent", r=2.2)
    a.label(g(1.9, light(1.9)), r"v_\mathrm{p} = v_\mathrm{g} = c", pos="right", size="footnotesize", gap=4)
    a.text(g(0.35, 1.75), "light", pos="center", size="footnotesize")
    a.caption = r"light, $\omega = ck$"
    h = ph.Frame(b, (0, 2), (0, 2), box=BOX)
    h.axes("k", r"\omega", None, None, xticks=(K0,), xticklabels=["k_0"], yticks=(), grid=False)
    h.curve(electron, 0, 1.98, color="ink", width=style.CURVE)
    h.curve(tangent, 0.5, 1.9, color="accent", width=style.VECTOR, dash="dashed")
    h.curve(chord, 0, 1.9, color="muted", width=style.VECTOR, dash="dotted")
    h.point(K0, electron(K0), color="accent", r=2.2)
    b.label(h(1.9, tangent(1.9)), r"v_\mathrm{g} = v", pos="right", size="footnotesize", gap=4)
    b.label(h(1.9, chord(1.9)), r"v_\mathrm{p} = v/2", pos="right", size="footnotesize", gap=4)
    b.text(h(0.35, 1.75), "electron", pos="center", size="footnotesize")
    b.caption = r"electron, $\omega = \hbar k^2/2m$"

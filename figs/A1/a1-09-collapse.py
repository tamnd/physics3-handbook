"""A1, Chapter 9, fig:die-collapse. The collapse of the iron core of a massive star and the explosion, in four
panels, not to scale. Every number is from woosley2005 (the review of Woosley and Janka, Nature Physics 1, 147):

(a) the iron core: "a core of about 1.5 solar masses of iron-group elements", "starting from the size of the Earth";
    "electrons supply most of the pressure that holds the star up".
(b) the collapse: above 1e10 g/cm^3 electrons are captured ("squeezed into iron-group nuclei"), so the core loses
    its support, and "soon the iron core is falling nearly freely at about a quarter of the speed of light"; the
    neutrinos of the captures escape.
(c) the bounce: the core shrinks to "a hot, dense, neutron-rich sphere about 30 km in radius"; the nuclear force
    halts the inner core "when the density is nearly twice that of the atomic nucleus", and the rebound "generates
    a shock wave as the core's outer half continues to crash down".
(d) the explosion: the shock stalls, and the neutrinos of the proto-neutron star heat the gas behind it and drive
    it out; what is left settles to "a gigantic neutron-rich nucleus of 10-km radius", a neutron star of "about 1.4
    solar masses".

The sizes of the panels are not to scale: the core of (a) has a radius of thousands of kilometres, the sphere of
(c) 30 km. The program draws only a diagram.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Four sketches, not to scale, of the end of a massive star. (a) Iron core: a grey ball of about 1.5 solar "
       "masses, as big as the Earth, held up by its electrons. (b) Collapse: arrows point inward; electrons and "
       "protons make neutrons and neutrinos, the neutrinos fly out, and the core falls at about a quarter of the "
       "speed of light. (c) Bounce: a small dark ball 30 km in radius, at twice the density of a nucleus, with a "
       "shock ring moving out. (d) Explosion: a dot, the neutron star of 1.4 solar masses and 10 km radius; "
       "neutrinos from it push a large shock ring outward.")

ROWS = (0.62, 0.0, -0.62)


def ring(r: float, n: int = 120):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]


def rays(c, r0: float, r1: float, n: int, color: str, width: float, dash: str = "solid", phase: float = 0.0):
    for k in range(n):
        a = 2 * math.pi * k / n + phase
        c.path([(r0 * math.cos(a), r0 * math.sin(a)), (r1 * math.cos(a), r1 * math.sin(a))], color=color,
               width=width, dash=dash, arrow="->")


def rows(c, items):
    for y, (words, math_) in zip(ROWS, items):
        if math_:
            c.label((1.75, y), words, pos="right", gap=0)
        else:
            c.text((1.75, y), words, pos="right", gap=0)


@figure("a1-09-collapse", size=(FULL, 3.3), panels=4, cols=2, alt=ALT)
def collapse(a, b, cc, d):
    for c in (a, b, cc, d):
        c.view(-1.55, 1.55, -1.55, 1.55)
    # (a) the iron core, held up by its electrons
    a.polygon(ring(1.0), fill="muted!35", color="ink", width=style.CTRL)
    a.text((0, 0), "iron", pos="center")
    rows(a, [(r"about $1.5\,M_\odot$", False), ("as big as the Earth", False), ("held up by electrons", False)])
    a.text((1.75, -1.24), "not to scale", pos="right", gap=0, color="muted")
    a.caption = "iron core"
    # (b) the collapse: electron capture, neutrinos out, free fall
    b.polygon(ring(0.6), fill="muted!55", color="ink", width=style.CTRL)
    rays(b, 1.35, 0.68, 8, "accent", style.CURVE)
    rays(b, 0.3, 1.45, 8, "muted", style.CTRL, dash="dashed", phase=math.pi / 8)
    rows(b, [(r"e^- + p \to n + \nu_e", True), (r"falls in at $c/4$", False),
             ("neutrinos escape", False)])
    b.caption = "collapse"
    # (c) the bounce at twice nuclear density, and the shock
    cc.polygon(ring(0.28), fill="ink!80", color="ink", width=style.CTRL)
    cc.path(ring(0.8), color="accent", width=1.6 * style.CURVE)
    rays(cc, 0.88, 1.3, 8, "accent", style.CURVE)
    cc.text((0.62, 0.95), "shock", pos="above right", gap=1, color="accent")
    rows(cc, [("30 km in radius", False), ("twice nuclear density", False), ("bounces back", False)])
    cc.caption = "bounce"
    # (d) the neutrinos drive the shock out; a neutron star is left
    d.point((0, 0), color="ink", r=2.2)
    rays(d, 0.15, 0.95, 8, "muted", style.CTRL, dash="dashed", phase=math.pi / 8)
    d.path(ring(1.1), color="accent", width=1.6 * style.CURVE)
    rays(d, 1.15, 1.5, 8, "accent", style.CURVE)
    rows(d, [("neutron star", False), (r"$1.4\,M_\odot$, radius 10 km", False), ("neutrinos push the shock", False)])
    d.caption = "explosion"

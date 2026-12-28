"""R1, Chapter 7, fig:fvc-decay. The decay of a neutral kaon into two charged pions, on axes of p_x c and E in MeV,
on one scale in both panels.

(a) The frame of the kaon: the pions fly apart with p c = +-205.97 MeV and E = 248.81 MeV each. Their four-momenta,
drawn head to tail, add up to that of the kaon at rest, (0, 497.61).
(b) A frame in which the kaon moves at 0.6c (gamma = 1.25): the arrows become (444.07, 465.49) and (-70.86, 156.53),
and they add up to (373.21, 622.01), the kaon at 0.6c (ex:fvc-kaon, eq:fvc-p-energy). The upright axis stands at the
left of each panel, so that the arrow of the kaon at rest in (a) does not lie on it.
"""

import math

from phb.figlib import FULL, figure, style

M_K, M_PI = 497.611, 139.570                  # rest energies in MeV [navas2024]
E_PI = M_K / 2
P_PI = math.sqrt(E_PI ** 2 - M_PI ** 2)
assert abs(E_PI - 248.8055) < 1e-9 and round(P_PI, 2) == 205.97

B_K = 0.6
G_K = 1 / math.sqrt(1 - B_K ** 2)


def lab(p, e):
    """(p c, E) in the frame in which the kaon moves at 0.6c along x."""
    return G_K * (p + B_K * e), G_K * (e + B_K * p)


REST = [(P_PI, E_PI), (-P_PI, E_PI)]
MOVE = [lab(*q) for q in REST]
K_MOVE = lab(0.0, M_K)
assert [round(v, 1) for v in MOVE[0]] == [444.1, 465.5] and [round(v, 1) for v in MOVE[1]] == [-70.9, 156.5]
assert [round(v, 1) for v in K_MOVE] == [373.2, 622.0]
for q in REST + MOVE:
    assert abs(q[1] ** 2 - q[0] ** 2 - M_PI ** 2) < 1e-6
assert abs(MOVE[0][0] + MOVE[1][0] - K_MOVE[0]) < 1e-9 and abs(MOVE[0][1] + MOVE[1][1] - K_MOVE[1]) < 1e-9

SPAN_X, Y0, Y1 = 700.0, -70.0, 700.0
TOP = 640.0

ALT = ("Two graphs side by side, on one scale, with the momentum along x times c across and the energy up, both "
       "in MeV. In the first, the frame of the kaon, one arrow runs from the origin to 206 and 249 for one pion, "
       "and a second arrow runs from its tip to 0 and 498 for the other pion. A coloured arrow for the kaon runs "
       "straight up from the origin to the same point, 0 and 498. In the second, a frame in which the kaon moves at "
       "0.6 c, the arrow of the first pion ends at 444 and 466, the arrow of the second pion leads from there to "
       "373 and 622, and the coloured arrow of the kaon runs from the origin to that point.")


def frame(c, x0, xticks):
    """The axis of p_x c along E = 0 and the axis of E at the left, at x = x0, with their ticks and names."""
    x1 = x0 + SPAN_X - 70.0
    c.view(x0 - 40.0, x0 - 40.0 + SPAN_X, Y0, Y1)
    c.path([(x0, 0.0), (x1, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(x0, 0.0), (x0, TOP)], color="ink", width=style.AXIS, arrow="->")
    for x in xticks:
        c.tick((x, 0.0), (0, 1))
        c.label((x, 0.0), f"{x:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for e in (200, 400, 600):
        c.tick((x0, e), (1, 0))
        c.label((x0, e), f"{e:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.text((x1, 0.0), "$p_x c$ (MeV)", pos="above left", gap=4)
    c.text((x0, TOP), "$E$ (MeV)", pos="right", gap=5)
    c.tick((0.0, 0.0), (0, 1))
    c.label((0.0, 0.0), "0", pos="below", size="footnotesize", gap=2.6, tick=True)


def chain(c, first, second, kaon):
    """The two pions head to tail, and the kaon from the origin to the same tip."""
    tip = (first[0] + second[0], first[1] + second[1])
    c.path([(0.0, 0.0), kaon], color="accent", width=style.CURVE, arrow="->")
    c.path([(0.0, 0.0), first], color="ink", width=style.VECTOR, arrow="->")
    c.path([first, tip], color="ink", width=style.VECTOR, arrow="->")
    c.point((0.0, 0.0), color="ink", r=2.2)
    return tip


@figure("r1-07-decay", size=(FULL, 3.4), panels=2, alt=ALT)
def decay(a, b):
    frame(a, -300.0, (-200, 200))
    frame(b, -120.0, (200, 400))
    chain(a, REST[0], REST[1], (0.0, M_K))
    a.text((0.5 * REST[0][0], 0.5 * REST[0][1]), "$P_{\\pi^+}$", pos="below right", gap=3)
    a.text((0.5 * REST[0][0], REST[0][1] + 0.5 * REST[1][1]), "$P_{\\pi^-}$", pos="above right", gap=3)
    a.text((0.0, 0.5 * M_K), "$P_K$", pos="left", color="accent", gap=4)
    chain(b, MOVE[0], MOVE[1], K_MOVE)
    b.text((0.5 * MOVE[0][0], 0.5 * MOVE[0][1]), "$P_{\\pi^+}$", pos="below right", gap=3)
    b.text((MOVE[0][0] + 0.5 * MOVE[1][0], MOVE[0][1] + 0.5 * MOVE[1][1]), "$P_{\\pi^-}$", pos="right", gap=4)
    b.text((0.5 * K_MOVE[0], 0.5 * K_MOVE[1]), "$P_K$", pos="above left", color="accent", gap=4)
    a.caption = "the frame of the kaon"
    b.caption = "the kaon at $0.6c$"

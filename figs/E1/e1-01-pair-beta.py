"""E1, Chapter 1, fig:chg-pair-beta. Two tests of charge conservation: pair creation and the decay of the neutron.

(a) A gamma ray (no charge, no track) makes an electron (-e) and a positron (+e) near a nucleus. In a magnetic field
into the page the two tracks curve in opposite directions. (b) A neutron (0) decays into a proton (+e), an electron
(-e) and an antineutrino (0). Below each panel, the sum of the charges before and after.
"""

import math

from _e1_01 import NEG, POS

from phb.figlib import FULL, figure, style, tint

PAIR = (0, [-1, +1])            # charges in units of e: before, after
BETA = (0, [+1, -1, 0])
assert PAIR[0] == sum(PAIR[1]) and BETA[0] == sum(BETA[1])

ALT = ("Two panels. In the first, a photon with no track enters from the left and, near a nucleus, turns into two "
       "curved tracks that bend in opposite directions in a magnetic field: an electron with charge minus e and a "
       "positron with charge plus e. In the second, a neutron of charge zero turns into a proton of charge plus e, an "
       "electron of charge minus e and an antineutrino of charge zero. A sum below each panel gives zero before and "
       "zero after.")


def track(c, centre, r, a0, a1, color):
    n = 40
    pts = [(centre[0] + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
            centre[1] + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    c.path(pts, color=color, width=style.CURVE, arrow="->")
    return pts[-1]


@figure("e1-01-pair-beta", size=(FULL, 2.1), panels=2, alt=ALT)
def pair_beta(a, b):
    # (a) pair creation
    wave = [(-2.4 + 2.25 * k / 120, 0.09 * math.sin(2 * math.pi * k / 12)) for k in range(121)]
    a.path(wave, color="muted", width=style.VECTOR, dash="dashed")
    a.label((-1.9, 0.1), "\\gamma", pos="above", color="muted")
    a.text((-1.3, -0.1), "no track", pos="below", size="scriptsize", color="muted")
    a.circle((0, 0), 0.12, color=POS, width=style.CTRL, fill=tint(POS, 0.6))
    a.text((0, -0.15), "nucleus", pos="below", size="scriptsize")
    # F = q v x B with v along +x and B into the page: the positron bends up (+y), the electron down
    pe = track(a, (0, -1.1), 1.1, 90, -5, NEG)
    pp = track(a, (0, 1.1), 1.1, -90, 5, POS)
    a.label(pe, "e^-\\ (-e)", pos="right", color=NEG, size="footnotesize")
    a.label(pp, "e^+\\ (+e)", pos="right", color=POS, size="footnotesize")
    for x, y in ((-2.2, 1.0), (-1.2, 1.0), (2.1, 0.0), (-2.2, -1.0), (-1.2, -1.0)):
        a.circle((x, y), 0.09, color="muted", width=style.CONSTR)
        a.segment((x - 0.06, y - 0.06), (x + 0.06, y + 0.06), color="muted", width=style.CONSTR)
        a.segment((x - 0.06, y + 0.06), (x + 0.06, y - 0.06), color="muted", width=style.CONSTR)
    a.label((-1.7, 1.0), "\\mathbf{B}", pos="center", color="muted", size="footnotesize")
    a.label((0, -1.45), "0 \\;\\to\\; (-e) + (+e) = 0", pos="below", size="footnotesize")
    a.caption = "pair creation"
    # (b) beta decay of the neutron
    n = (-1.6, 0)
    b.circle(n, 0.22, color="muted", width=style.CTRL, fill=tint("muted", 0.8))
    b.label(n, "n", pos="center", size="footnotesize")
    b.label((n[0], -0.25), "0", pos="below", size="footnotesize")
    b.arrow((-1.3, 0), (-0.45, 0), color="ink", width=style.VECTOR)
    o = (-0.2, 0)
    outs = [((1.3, 0.85), "p", "+e", POS, 0.22), ((1.5, -0.1), "e^-", "-e", NEG, 0.13),
            ((1.0, -1.0), "\\bar\\nu", "0", "muted", 0.13)]
    for q, name, ch, col, r in outs:
        d = (q[0] - o[0], q[1] - o[1])
        L = math.hypot(*d)
        b.segment(o, (q[0] - d[0] / L * (r + 0.05), q[1] - d[1] / L * (r + 0.05)), color=col, width=style.CTRL,
                  dash="dashed" if col == "muted" else "solid")
        b.circle(q, r, color=col, width=style.CTRL, fill=tint(col, 0.7))
        b.label((q[0] + r, q[1]), f"{name}\\ ({ch})", pos="right", size="footnotesize", color="ink")
    b.label((0, -1.45), "0 \\;\\to\\; (+e) + (-e) + 0 = 0", pos="below", size="footnotesize")
    b.caption = "decay of a neutron"

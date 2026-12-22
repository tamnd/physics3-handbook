"""F2, Chapter 6, fig:prp-opening. The height of a tree from an angle (ex:prp-tree, _f2_06).

(a) A sketch, not to scale: a person at the distance d from the foot of a tree holds a phone at the eye and tilts it
until its edge points at the top. The angle theta is marked between the level line from the phone and the line of
sight, and H = d tan(theta) runs from the level of the phone up to the top. (b) The standard uncertainty
u(H) = d u(theta)/cos^2(theta) for d = 20 m and u(theta) = 0.5 degree, against theta from 0 to 85 degrees, with the
point at 40 degrees, where H = 16.78 m and u(H) = 0.30 m. A band of +-u(H) about the curve H(theta) would have the same
width along theta, u(theta), at every angle, so the growth of u(H) is drawn as a curve of its own. The asserts check
the printed 16.78 m and 0.30 m, and that u(H) is small below 40 degrees and grows fast beyond 70.
"""

import math

import numpy as np

from _f2_06 import D_TREE, DEG, H_TREE, TH_TREE, U_TH, UC_H, UTH_H

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def uh(th):
    """u(H) from the angle alone, theta in degrees."""
    return D_TREE / math.cos(th * DEG) ** 2 * U_TH


assert f"{H_TREE:.2f}" == "16.78" and f"{UTH_H:.2f}" == "0.30" and f"{UC_H:.2f}" == "0.30"
assert abs(uh(TH_TREE / DEG) - UTH_H) < 1e-12 and f"{D_TREE:g}" == "20" and f"{U_TH / DEG:g}" == "0.5"
assert uh(40) < 0.5 and uh(85) > 10 * uh(70) > 40 * uh(40)
assert uh(60) < 1 and round(uh(85)) == 23 and uh(85) < 25    # the ALT: near zero to 60, about 23 at 85

ALT = ("Two panels. (a) A sketch of a stick person holding a phone at eye level, at the distance d from a tree. A "
       "dashed level line runs from the phone to the trunk, a line of sight runs from the phone up to the top of "
       "the tree, and the angle between them is theta. An arrow labelled H runs beside the tree from the level of "
       "the phone up to the top. (b) A graph of u(H) in metres, from 0 to 25, against theta from 0 to 85 degrees. "
       "The curve stays near zero up to about 60 degrees and then rises steeply to about 23 at 85 degrees. A dot "
       "at 40 degrees is labelled H = 16.78 m and u(H) = 0.30 m.")

TH_S = 36.0        # the angle of the sketch, degrees


@figure("f2-06-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def opening(a, b):
    a.segment((-0.5, 0), (4.5, 0), color="ink", width=style.VECTOR)
    hand = ph.person(a, (0, 0), h=1.8, arm=36)
    eye = np.array([hand[0] + 0.04, hand[1]])
    tree = 3.7
    top = np.array([tree, eye[1] + (tree - eye[0]) * math.tan(math.radians(TH_S))])
    a.polygon([(tree - 0.09, 0), (tree + 0.09, 0), (tree + 0.09, top[1] - 1.0), (tree - 0.09, top[1] - 1.0)],
              color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    a.circle(top - (0, 0.55), 0.55, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    ph_u = np.array([math.cos(math.radians(TH_S)), math.sin(math.radians(TH_S))])
    ph_n = np.array([-ph_u[1], ph_u[0]])
    a.polygon([eye - 0.16 * ph_u - 0.03 * ph_n, eye + 0.16 * ph_u - 0.03 * ph_n, eye + 0.16 * ph_u + 0.03 * ph_n,
               eye - 0.16 * ph_u + 0.03 * ph_n], color="ink", width=style.CTRL, fill="ink")
    a.segment(eye, (tree + 0.75, eye[1]), color="muted", width=style.CTRL, dash="dashed")
    a.segment(eye, top, color="accent", width=style.VECTOR)
    a.angle(eye, (tree, eye[1]), top, label=r"\theta", r=22)
    a.segment(top, top + (0.85, 0), color="muted", width=style.CONSTR)
    a.arrow((tree + 0.7, eye[1]), (tree + 0.7, top[1]), both=True, color="ink", width=style.VECTOR)
    a.label((tree + 0.7, (eye[1] + top[1]) / 2), "H", pos="right", gap=3)
    ph.dimension(a, (eye[0], 0), (tree, 0), "d", offset=-0.3)
    a.caption = "sighting the top"

    f = ph.Frame(b, (0, 85), (0, 25), box=(0, 0, 2.5, 1.9))
    f.axes(r"\theta", "u(H)", r"{}^\circ", "m", xticks=(0, 20, 40, 60, 80), yticks=(0, 10, 20), grid=False,
           over=0.12)
    f.curve(uh, 0, 85, color="accent", width=style.CURVE)
    b.point(f(40, UTH_H), color="ink")
    b.segment(f(40, UTH_H), f(40, 15), color="muted", width=style.CONSTR)
    b.label(f(4, 21), rf"H = {H_TREE:.2f}\ \mathrm{{m}}", pos="right", gap=0)
    b.label(f(4, 17.7), rf"u(H) = {UTH_H:.2f}\ \mathrm{{m}}", pos="right", gap=0)
    b.caption = "the uncertainty of the height"

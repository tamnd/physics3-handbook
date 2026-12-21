"""E1, Chapter 3, fig:gau-div-shell. The thin shell between the spheres of radius r and r + dr, used for the
divergence of a radial field, in a cut through the centre of a uniform ball of radius 1. The field is E_r = r inside
the ball and 1/r^2 outside (rho/eps0 = 3 in these units). Field arrows enter the shell through the inner sphere and
leave through the outer sphere, with lengths in proportion to E_r; the outward normal n of the shell points to the
centre on the inner sphere and away from it on the outer sphere. (a) A shell inside the ball (r = 0.5, r + dr = 0.7):
the flux out of the outer sphere is ((r + dr)/r)^3 = 2.74 times the flux in through the inner sphere, and the net
flux over the volume of the shell is rho/eps0 = 3 (assert). (b) A shell outside the ball (r = 1.25, r + dr = 1.55):
r^2 E_r is the same on both spheres, so the flux in equals the flux out and the divergence is zero (assert)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

RHO = 3.0  # rho/eps0; the field of the uniform ball of radius 1 is then r inside and 1/r^2 outside


def er(r):
    return r * RHO / 3 if r <= 1 else RHO / 3 / r**2


def flux(r):
    return 4 * math.pi * r**2 * er(r)


SHELLS = {"a": (0.5, 0.7), "b": (1.25, 1.55)}
DIV = {k: (flux(r1) - flux(r0)) / (4 * math.pi / 3 * (r1**3 - r0**3)) for k, (r0, r1) in SHELLS.items()}
RATIO = {k: flux(r1) / flux(r0) for k, (r0, r1) in SHELLS.items()}
assert abs(DIV["a"] - RHO) < 1e-12 and abs(DIV["b"]) < 1e-12
assert abs(RATIO["a"] - 2.744) < 1e-3 and abs(RATIO["b"] - 1) < 1e-12
assert abs(RATIO["a"] - (0.7 / 0.5) ** 3) < 1e-12
L = 0.5  # the length of an arrow for E_r = 1
ANGLES = np.radians(22.5 + 45 * np.arange(8))
T = np.linspace(0, 2 * math.pi, 241)

ALT = ("Two cuts through a uniform charged ball, drawn as a tinted disc, each with a thin shell drawn as a darker "
       "ring. Radial arrows end on the inner circle of the ring and start again on its outer circle. (a) The shell "
       "inside the ball: the arrows at the outer circle are longer than those at the inner circle, and the flux out "
       "is 2.74 times the flux in. Two small arrows marked n show the outward normal of the shell: toward the centre "
       "on the inner circle and away from it on the outer circle. (b) The shell outside the ball: the arrows at the "
       "outer circle are shorter, and the flux out equals the flux in.")


def shell(c, r0, r1, ratio):
    c.circle((0, 0), 1.0, color="accent", width=style.VECTOR, fill=tint("accent", 0.85), layer=0)
    ring = np.vstack([np.stack([r1 * np.cos(T), r1 * np.sin(T)], axis=1),
                      np.stack([r0 * np.cos(T[::-1]), r0 * np.sin(T[::-1])], axis=1)])
    c.path(ring, color=None, closed=True, fill=tint("accent", 0.5), layer=0)
    for r in (r0, r1):
        c.circle((0, 0), r, color="ink", width=style.CTRL)
    for t in ANGLES:
        u = np.array([math.cos(t), math.sin(t)])
        c.arrow((r0 - L * er(r0)) * u, r0 * u, color="ink", width=style.VECTOR)
        c.arrow(r1 * u, (r1 + L * er(r1)) * u, color="ink", width=style.VECTOR)
    c.path([(0, 0), (-r0, 0)], color="ink", width=style.GRID)
    c.label((-0.25 * r0, 0), "r", pos="above", gap=2)
    c.label((-(r0 + r1) / 2, 0), r"\mathrm{d}r", pos="center", gap=0, halo=True)
    words = r"$\Phi_\text{out} = \Phi_\text{in}$" if abs(ratio - 1) < 1e-9 else \
        rf"$\Phi_\text{{out}} = {ratio:.2f}\,\Phi_\text{{in}}$"
    c.text((0, -max(1.0, r1 + L * er(r1)) - 0.12), words, pos="below")


@figure("e1-03-div-shell", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def divshell(a, b):
    r0, r1 = SHELLS["a"]
    shell(a, r0, r1, RATIO["a"])
    a.arrow((r0, 0), (r0 - 0.2, 0), color="accent", width=style.VECTOR)
    a.arrow((r1, 0), (r1 + 0.2, 0), color="accent", width=style.VECTOR)
    a.label((r0 - 0.2, 0), r"\hat{\mathbf{n}}", pos="left", color="accent", gap=1.5, halo=True)
    a.label((r1 + 0.2, 0), r"\hat{\mathbf{n}}", pos="above", color="accent", gap=1.5, halo=True)
    a.caption = "a shell inside the ball"

    r0, r1 = SHELLS["b"]
    shell(b, r0, r1, RATIO["b"])
    b.caption = "a shell outside the ball"

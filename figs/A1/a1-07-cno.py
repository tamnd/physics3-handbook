"""A1, Chapter 7, fig:str-cno. The CNO cycle as a loop of six nuclei (bethe1939): C-12 + p -> N-13 + gamma;
N-13 -> C-13 + e+ + nu; C-13 + p -> N-14 + gamma; N-14 + p -> O-15 + gamma; O-15 -> N-15 + e+ + nu;
N-15 + p -> C-12 + He-4.

The program checks the cycle: each capture adds one nucleon and one charge, each decay keeps the nucleons and lowers
the charge by one; after the loop four protons have gone in and one helium-4 nucleus has come out.
"""

import math

from phb.figlib import WIDE, figure, style

# (name, Z, A) around the loop, and the step from each to the next
LOOP = [("C", 6, 12), ("N", 7, 13), ("C", 6, 13), ("N", 7, 14), ("O", 8, 15), ("N", 7, 15)]
STEP = ["p", "decay", "p", "p", "decay", "p alpha"]
z, a = 6, 12
for (name, zz, aa), s in zip(LOOP, STEP):
    assert (z, a) == (zz, aa)
    if s == "p":
        z, a = z + 1, a + 1
    elif s == "decay":
        z = z - 1
    else:
        z, a = z + 1 - 2, a + 1 - 4
assert (z, a) == (6, 12) and STEP.count("p") + STEP.count("p alpha") == 4

RL = 1.35                         # the radius of the loop
RN = 0.32                         # the radius of a nucleus

ALT = ("A loop of six circles. Carbon-12 at the top captures a proton and becomes nitrogen-13, which decays to "
       "carbon-13 with a positron and a neutrino. Carbon-13 captures a proton and becomes nitrogen-14, which captures "
       "another and becomes oxygen-15. Oxygen-15 decays to nitrogen-15, and nitrogen-15 captures a fourth proton and "
       "splits into carbon-12 and a helium-4 nucleus. Gamma rays leave at each of the first three captures.")


def at(k: int, r: float = RL) -> tuple[float, float]:
    ang = math.radians(90 - 60 * k)
    return (r * math.cos(ang), r * math.sin(ang))


@figure("a1-07-cno", size=(WIDE, 3.0), alt=ALT)
def cno(c):
    for k, (name, _, a) in enumerate(LOOP):
        c.circle(at(k), RN, color="ink", width=style.VECTOR, fill="muted!30" if name != "C" else "accent!25")
        c.label(at(k), rf"{{}}^{{{a}}}\mathrm{{{name}}}", pos="center")
    words = {"p": r"+\,p,\ \gamma", "decay": r"\mathrm{e}^+,\ \nu_\mathrm{e}",
             "p alpha": r"+\,p,\ {}^{4}\mathrm{He}"}
    for k, s in enumerate(STEP):
        p, q = at(k), at(k + 1)
        dx, dy = q[0] - p[0], q[1] - p[1]
        n = math.hypot(dx, dy)
        u = (dx / n, dy / n)
        a0 = (p[0] + u[0] * (RN + 0.05), p[1] + u[1] * (RN + 0.05))
        a1 = (q[0] - u[0] * (RN + 0.05), q[1] - u[1] * (RN + 0.05))
        c.arrow(a0, a1, color="accent" if s != "decay" else "ink", width=style.VECTOR)
        mid = at(k + 0.5, RL * math.cos(math.radians(30)) + 0.25)
        ang = 90 - 60 * (k + 0.5)
        c.label(mid, words[s], pos=ang, gap=1.0, color="accent" if s != "decay" else "ink")
    c.text((0, 0.12), "four protons in,", pos="center", color="mutedtext")
    c.text((0, -0.22), "one helium-4 out", pos="center", color="mutedtext")

---
title: Central forces and scattering
---

::: figure fig:orb-opening {fig=m3-05-opening width=1}
(a) The apparatus of Geiger and Marsden, seen from above. Alpha particles from the source hit a thin gold foil. A screen and a microscope turn round the foil, and an observer counts the flashes at the angle $\Theta$. (b) Paths of alpha particles past one gold nucleus, computed for a repulsive force $k/r^2$. Only the particles that come close are turned far.
:::

In 1909 Hans Geiger and Ernest Marsden sent alpha particles at a thin sheet of metal. Most went through and were turned by less than a degree. A few came back, about one in eight thousand from a sheet of platinum [@geiger1909]. Rutherford later said that this was as if a shell fired at tissue paper had come back and hit him [@rutherford1938]. In 1911 he explained it with a small heavy nucleus at the centre of each atom [@rutherford1911]. In 1913 Geiger and Marsden tested his formula with a foil of gold on a turntable (@fig:orb-opening) [@geiger1913]. They counted the flashes on a screen, one by one, through a microscope, at angles from 5° to 150°.

Rutherford's argument is about orbits. An alpha particle that passes a nucleus feels a force along the line between them, with a size that depends only on their distance. That is a central force, the same kind as the pull of the Sun on a planet, with the opposite sign. The paths in @fig:orb-opening (b) are hyperbolas, as the paths of comets that pass the Sun once and do not come back.

This chapter treats central forces with the methods of Chapters 2 and 4. Two bodies become one body of reduced mass, and the turns about the centre keep its angular momentum. A single effective potential then gives the turning points, the circular orbits and their stability. The equation of the shape of an orbit gives the Kepler ellipse, and it shows that most forces give orbits that do not close. A small extra force turns an ellipse slowly, and the perihelion of Mercury turns in this way, mostly from the pull of the other planets. The second half of the chapter goes back to the gold foil: the angle of a deflection, the cross section, the counts of 1913, and the view from the lab.

The chapter uses the central forces of M1: the two-body problem (@sec:two-bodies), the turning points (@sec:turning-points), the circular orbits (@sec:circular-orbits), the Binet equation (@sec:binet) and the perihelion of Mercury (@sec:mercury). It also uses Lagrange's equations (@eq:lag-euler-lagrange), the cyclic coordinates (@sec:noe-cyclic), and the conservation laws of turns and of time (@sec:noe-rotations, @sec:noe-energy).

## Goals

After this chapter you can:

- reduce the two-body problem to one body of reduced mass in a central force;
- write the Lagrangian of a central force in polar coordinates, with its two conserved quantities and its effective potential;
- get the orbit equation and the Kepler ellipse, and say which forces give closed orbits;
- compute the turn of a nearly circular orbit, and split the advance of Mercury's perihelion into its parts;
- relate the scattering angle to the impact parameter, and compute a classical cross section;
- fit the counts of Geiger and Marsden with the Rutherford cross section.

## Are you ready?

This chapter uses polar coordinates, cyclic coordinates, the orbits of M1 and Kepler's third law. Try the questions. If an answer is wrong, reread @sec:noe-cyclic, @sec:orbit-energy, @sec:turning-points, @sec:binet or @sec:kepler-problem.

::: check chk:orb-ready
1. Write the Lagrangian of a particle of mass $m$ in a plane, in the polar coordinates $r$ and $\phi$, with a potential energy $U(r)$. Which coordinate is cyclic, and what is its momentum?
2. A satellite is at its near point, \qty{7000}{km} from the centre of the Earth, and moves at \qty{8.0}{km/s}. Its far point is \qty{9000}{km} from the centre. Find its speed there, and check the answer with the energy.
3. Find the minimum of $f(r) = \ell^2/(2mr^2) - \kappa/r$ for $r > 0$, where $\ell$, $m$ and $\kappa$ are positive.
4. Solve $u'' + u = c$, where $c$ is a constant and the prime is $d/d\phi$, with $u(0) = u_0$ and $u'(0) = 0$.
5. Mercury goes round the Sun at a mean distance of \qty{0.387}{au}. Find its period in days.
:::

## Predict

::: figure fig:orb-predict {fig=m3-05-predict width=0.55}
A planet on an ellipse round the Sun, inside a ring of matter in the same plane. The near point of the ellipse, the perihelion, is on the right. Does it move round in the direction of the motion, against it, or not at all?
:::

Before you read on, look at @fig:orb-predict. A planet goes round the Sun on an ellipse, and a ring of matter lies round it in the same plane, far outside the orbit. The ring is round, so its pull on the planet points straight out from the Sun and depends only on the distance. Does the perihelion of the planet move forward, in the direction of the motion, move back, or stay where it is? Write down your guess and a reason. @sec:orb-precession answers it.

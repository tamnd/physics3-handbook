---
title: Conductors and sharp points
---

A lightning rod ends in a point, but the dome of a Van de Graaff generator is a smooth ball. Both shapes follow from one fact: a conductor at rest has one potential through all of it. In this section we see why, and what it means for the field at its surface. Then a computed field shows how a sharp point gathers the field round it.

## A conductor at rest has one potential

A conductor holds charges that move freely through it (Chapter 1). Give it a charge, or bring a charge near it, and these charges move until they come to rest. At rest they feel no force, so the field inside the material is zero. By @eq:pot-difference the potential difference between two points of the conductor is the integral of $\mathbf{E}$ along a path between them. Take a path that stays in the material. The field is zero all along it, so the difference is zero. So:

- The whole conductor, its inside and its surface, has one potential.
- Its surface is an equipotential, so the field outside meets the surface at a right angle (@sec:pot-equipotentials).
- An extra charge sits on the surface. Chapter 3 shows with Gauss's law that the field at the surface is $E = \sigma/\varepsilon_0$, where $\sigma$ is the charge per area at that place.

The potential is the same all over the surface, but $\sigma$ and $E$ need not be. Chapter 5 studies the conductor at rest in full. Here we ask how the charge spreads over a surface that is round in some places and sharp in others.

## Two spheres joined by a wire

Take two metal spheres of radii $R_1$ and $R_2$, far apart, and join them by a thin wire. The wire makes them one conductor, so they have one potential $V$. Each sphere is far from the other, so each is like a lone sphere: its potential is $kQ/R$ (@eq:pot-shell) and the field at its surface is $kQ/R^2 = V/R$. So
$$ \frac{Q_1}{Q_2} = \frac{R_1}{R_2} , \qquad \frac{E_1}{E_2} = \frac{\sigma_1}{\sigma_2} = \frac{R_2}{R_1} . $$ {#eq:pot-two-spheres}
The small sphere holds the smaller charge, but its charge sits on a much smaller area. The field at its surface is larger, in the ratio of the radii, @fig:pot-two-spheres.

::: example ex:pot-two-spheres (Two spheres joined by a wire)
Two metal spheres of radii $R_1 = \qty{8.0}{cm}$ and $R_2 = \qty{2.0}{cm}$ are far apart and joined by a thin wire. The pair is charged to $V = \qty{30}{kV}$. Find the charge and the field at the surface of each sphere. Air breaks down at $E_\mathrm{b} = \qty{3e6}{V/m}$. At what voltage does the first spark jump, and from which sphere?

The charges are $Q = VR/k$:
$$ Q_1 = \frac{\qty{3.0e4}{V} \times \qty{0.080}{m}}{\qty{8.99e9}{N m^2/C^2}} = \qty{267}{nC} , \qquad Q_2 = \qty{66.8}{nC} . $$
The fields at the surfaces are $E_1 = V/R_1 = \qty{3.75e5}{V/m}$ and $E_2 = V/R_2 = \qty{1.50e6}{V/m}$, four times larger. As a check, $\sigma_1 = Q_1/(4\pi R_1^2) = \qty{3.32e-6}{C/m^2}$, and $\sigma_1/\varepsilon_0 = \qty{3.75e5}{V/m}$. The small sphere reaches $E_\mathrm{b}$ first, at $V = E_\mathrm{b}R_2 = \qty{60}{kV}$. The large sphere by itself could hold $E_\mathrm{b}R_1 = \qty{240}{kV}$ by @eq:pot-sphere-limit, but joined to the small one it loses its charge through the sparks of the small sphere at a quarter of that.
:::

::: figure fig:pot-two-spheres {fig=e1-04-two-spheres width=0.9}
The spheres of @ex:pot-two-spheres, of radii $\qty{8.0}{cm}$ and $\qty{2.0}{cm}$, joined by a wire at one potential $V$. The arrows show the field at the surface, $E = V/R$. On the small sphere they are four times as long. The wire is drawn short: the spheres are far apart compared with their radii.
:::

## The field at a sharp point

A sharp point is like the small sphere of @ex:pot-two-spheres, joined to the rest of the conductor. Its radius of curvature is small, so the charge per area and the field there are large. The rule is only a guide, because the parts of one body are not far apart. For a body of any shape we must solve for the potential on a grid. The program `sims/E1/laplace` does this by relaxation, a method that a later section of this chapter explains. @fig:pot-sharp-point shows its result for a long conductor with a pointed nose.

The conductor is a circle of radius $R$ with two straight flanks that meet at a tip of $45^\circ$, $2.6R$ from the centre. It is held at the potential $V$ inside a grounded square box of side $12R$, and the grid has the step $0.025R$. The field lines start at equal steps of the flux, so where they crowd, the field is strong. Of the 26 lines, 14 leave the flanks and the tip, which are a small part of the surface. Along an equipotential close to the surface, the field is $1.74\,V/R$ at the tip and $0.49\,V/R$ at the round back, 3.6 times less. On the flat flanks it is weaker than on the back.

The flux of $\mathbf{E}$ through that equipotential is $3.91\,\varepsilon_0V$ for each unit of length of the conductor. By Gauss's law it equals $Q/\varepsilon_0$, and the charge that the grid finds on the conductor is $3.92\,\varepsilon_0V$. This is a check of the whole computation.

The tip value needs care. At a true point, with no radius at all, the field has no upper bound. On the grid the tip is as sharp as the step, so the tip value grows as the step shrinks: it is $1.14\,V/R$ with the step $0.05R$ and $1.74\,V/R$ with the step $0.025R$. The number shows the trend, not a limit. A real tip has a radius of curvature, and that radius sets the field.

::: figure fig:pot-sharp-point {fig=e1-04-sharp-point width=1}
A conductor with a sharp point at the potential $V$, computed by `sims/E1/laplace` on a grid with the step $0.025R$. It is a circle of radius $R$ with two flanks that meet at a $45^\circ$ tip, $2.6R$ from the centre, in a grounded box of side $12R$. (a) The field lines start at equal steps of the flux: 14 of the 26 lines leave the flanks and the tip, and they crowd at the tip. The dashed equipotentials, $0.3V$ to $0.9V$, follow the shape of the conductor near it and become round further out. (b) The size of the field along the equipotential $0.95V$, against the arc length $s$ from the tip. It is $1.74\,V/R$ at the tip and $0.49\,V/R$ at the round back, 3.6 times less, and weaker on the flanks than on the back. The dashed line is the mean, $0.43\,V/R$. The flux through this line, $3.91\,\varepsilon_0V$ per unit length, agrees with the charge on the grid, $3.92\,\varepsilon_0V$.
:::

## Corona, smooth domes and lightning rods

Near a sharp point the field reaches the breakdown field of air at a low voltage. Treat the tip of a needle of radius $\qty{0.1}{mm}$ as a small sphere. By @eq:pot-sphere-limit its field reaches $E_\mathrm{b}$ at $\qty{3e6}{V/m} \times \qty{1e-4}{m} = \qty{300}{V}$, @fig:pot-breakdown-radius. The real onset is higher. Near a small tip an electron needs a field several times $E_\mathrm{b}$ to gain enough energy in the thin layer of strong field, and a needle starts to glow at some kilovolts. That is still far below the $\qty{450}{kV}$ of a school dome. In the strong field near the tip, a free electron gains enough energy between collisions to knock electrons out of molecules of the air. The air near the tip glows faintly and conducts, and the charge leaks off into the air as a steady stream of ions. This glow is a **corona discharge**. The field falls fast away from the tip, so the glow stays in a thin layer round it and does not grow into a spark across the gap. Sailors saw it on the masts of ships in storms and called it St Elmo's fire.

Engineers use both sides of this rule. A Van de Graaff generator needs to hold its charge, so its dome is a large smooth ball. A bump or a speck of dust on the dome raises the field near it above $E_\mathrm{b}$, and the dome leaks its charge there. The same machine sprays charge onto its belt and takes it off again with combs of sharp points, by corona. A lightning rod is a pointed rod on a roof, joined to the ground by a thick wire. A flash that strikes near the building strikes the rod, and the wire carries its current, some tens of kiloamperes [@rakov2003], into the ground and not through the walls. Chapter 5 returns to the lightning rod.

::: figure fig:pot-breakdown-radius {fig=e1-04-breakdown-radius width=0.9}
The largest potential that a round conductor can hold in air, $V_\mathrm{max} = E_\mathrm{b}R$ with $E_\mathrm{b} = \qty{3e6}{V/m}$ (@eq:pot-sphere-limit), against its radius, on log-log axes. Each body is treated as a lone sphere: a needle tip of $\qty{0.1}{mm}$ ($\qty{300}{V}$), a knuckle of $\qty{1}{cm}$ ($\qty{30}{kV}$), a school dome of $\qty{15}{cm}$ ($\qty{450}{kV}$) and a sphere of Van de Graaff's machine of 1933, $\qty{2.29}{m}$ ($\qty{6.9}{MV}$). A real needle tip starts its corona at some kilovolts, because a small tip needs a field above $E_\mathrm{b}$.
:::

::: check chk:pot-conductors
1. A metal ball of radius $\qty{5.0}{cm}$ is at $\qty{2.0}{kV}$. What is the potential at its centre?
2. Two spheres of radii $R$ and $3R$, far apart, are joined by a wire and charged. What is the ratio of their charges, and of the fields at their surfaces?
3. Why does a charged needle lose its charge in air faster than a charged ball of the same potential?
:::

---
title: What the equations contain
---

Rub a balloon on your hair, and charge builds up on it. Nothing could be simpler, yet the old law of Ampère forbids it: with that law no charge could build up anywhere. We added the displacement current because of one capacitor. In this section we show that with it the four equations contain the [conservation of charge]{.idx key="charge conservation" sub="from the equations of Maxwell"} for every current, at every point. Then we see that the four equations are not four free laws, and that without charges they treat $\mathbf{E}$ and $\mathbf{B}$ almost alike.

## The conservation of charge

Chapter 1 stated the conservation of charge as a law of experiment (@law:chg-conservation): the charge inside a closed surface changes only by the charge that crosses the surface. With the charge per volume $\rho$ and the current density $\mathbf{J}$ it reads
$$ \frac{\mathrm{d}}{\mathrm{d}t}\int_V \rho\,\mathrm{d}V = -\oint_S \mathbf{J}\cdot\mathrm{d}\mathbf{A} . $$ {#eq:mxw-charge-integral}
The minus sign is there because a current out of $S$ lowers the charge inside. @fig:mxw-continuity shows it for a small box.

::: figure fig:mxw-continuity {fig=e1-12-continuity width=0.8}
The conservation of charge for a small box. More current leaves through the right face than enters through the left face, so the charge inside falls. The rate of fall of the charge per volume is the divergence of $\mathbf{J}$.
:::

We wrote the equations of Maxwell without this law. Yet it follows from them, and the proof needs only one fact of calculus.

::: derivation der:mxw-div-curl (The divergence of a curl is zero)
For a field $\mathbf{F}$ with continuous second derivatives, @eq:mxw-curl-cartesian gives
$$ \nabla\cdot(\nabla\times\mathbf{F}) = \frac{\partial}{\partial x}\left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z}\right) + \frac{\partial}{\partial y}\left(\frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x}\right) + \frac{\partial}{\partial z}\left(\frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right) . $$
Each mixed derivative appears twice, with opposite signs, and the order of the two derivatives does not matter. So the sum is zero:
$$ \nabla\cdot(\nabla\times\mathbf{F}) = 0 . $$ {#eq:mxw-div-curl}
You can also see this without components. By Stokes' theorem the flux of a curl through a surface is the circulation round its edge. A closed surface has no edge, so the flux is zero.
:::

::: derivation der:mxw-continuity (The continuity equation from the equations of Maxwell)
Take the divergence of both sides of the Ampère-Maxwell law in @eq:mxw-diff-ampere. The left side is the divergence of a curl, which is zero by @eq:mxw-div-curl:
$$ 0 = \mu_0\nabla\cdot\mathbf{J} + \mu_0\varepsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E}) . $$
Gauss's law puts $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$. Divide by $\mu_0$:
$$ \frac{\partial\rho}{\partial t} + \nabla\cdot\mathbf{J} = 0 . $$ {#eq:mxw-continuity}
Integrate over a region $V$ with the surface $S$ and use the divergence theorem. The result is @eq:mxw-charge-integral.
:::

@eq:mxw-continuity is the [continuity equation]{.idx} of Chapter 6, here derived from the equations of Maxwell. Now remove the displacement current and take the divergence again. The result is $\nabla\cdot\mathbf{J} = 0$ everywhere, so by @eq:mxw-continuity no charge could ever build up at any point. A capacitor could not charge, and a balloon could not be charged by rubbing. So Ampère's law of Chapter 8 is right for steady currents and wrong for every current that changes a charge density. The conservation of charge asks for a new term with the divergence $-\mu_0\,\partial\rho/\partial t$. By Gauss's law, $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ has it, and it is the simplest term that does. Only experiment can show that it is the right one, and @sec:mxw-equations lists the tests.

::: example ex:mxw-leaking-sphere (A charge that leaks away)
A small metal ball with the charge $Q$ sits in a large tank of weakly conducting liquid. The charge leaks away through the liquid in all directions alike, as in @fig:mxw-leaking, with the current $I = -\mathrm{d}Q/\mathrm{d}t$. What is the magnetic field in the liquid?

*Symmetry.* Everything is the same in every direction from the ball. A magnetic field that circles round some axis would pick out that axis. A field straight outward from the ball would have a flux through a sphere round it, and no magnetic charge is there. So $\mathbf{B} = \mathbf{0}$ everywhere, and the circulation of $\mathbf{B}$ round any loop is zero.

*Only the current of charges.* Take a small loop in the liquid and a cap on it, a piece of a sphere of radius $r$ round the ball. The current density is $J = I/(4\pi r^2)$, outward, so a current crosses the cap. Ampère's law of Chapter 8 would then give a field that circles the loop, which symmetry forbids.

*With the displacement current.* At the radius $r$ the field is $E = Q/(4\pi\varepsilon_0 r^2)$, outward. It falls as the charge leaks, and $\varepsilon_0\,\partial E/\partial t = (\mathrm{d}Q/\mathrm{d}t)/(4\pi r^2) = -I/(4\pi r^2)$. This is the same size as $J$ and points inward. The sum $\mathbf{J} + \varepsilon_0\,\partial\mathbf{E}/\partial t$ is zero at every point, so the right side of the Ampère-Maxwell law is zero for every loop. The law agrees with symmetry.
:::

::: figure fig:mxw-leaking {fig=e1-12-leaking width=0.8}
A charged ball leaks charge into a conducting liquid. The current density $\mathbf{J}$ points outward, and the displacement current density $\varepsilon_0\,\partial\mathbf{E}/\partial t$ points inward with the same size. Their sum is zero everywhere, and there is no magnetic field.
:::

::: check chk:mxw-continuity
1. In a region the charge per volume rises at \qty{2.0}{C/(m^3 s)}. What is $\nabla\cdot\mathbf{J}$ there?
2. In a wire with a steady current, $\nabla\cdot\mathbf{J} = 0$. What does this say about the charge in each piece of the wire?
3. In @ex:mxw-leaking-sphere, what is the sum of the current and the displacement current through a whole sphere of radius $r$ round the ball?
:::

## The four equations are not independent

Four equations are more than we need, and it is worth seeing why. The two curl equations tell how $\mathbf{E}$ and $\mathbf{B}$ change in time: given the fields and the currents now, they give $\partial\mathbf{B}/\partial t$ and $\partial\mathbf{E}/\partial t$. The two divergence equations contain no time derivative. They are conditions on the fields at one time, and the curl equations keep them true.

- Take the divergence of Faraday's law. The left side is zero by @eq:mxw-div-curl, so $\partial(\nabla\cdot\mathbf{B})/\partial t = 0$. If $\nabla\cdot\mathbf{B} = 0$ at one time, it stays zero.
- Take the divergence of the Ampère-Maxwell law and use @eq:mxw-continuity: $\partial(\nabla\cdot\mathbf{E} - \rho/\varepsilon_0)/\partial t = 0$. If Gauss's law holds at one time and charge is conserved, Gauss's law holds at all times.

So the two divergence equations are conditions on the start, and the two curl equations carry the fields forward. The count is right: $\mathbf{E}$ and $\mathbf{B}$ have six components, and the two curl equations have six components too, one for each rate of change. A computer solves the equations in this way. It steps the two curl equations forward in time, and the divergence equations then stay true by themselves, as @fig:mxw-steps shows.

::: figure fig:mxw-steps {fig=e1-12-steps width=1}
The roles of the four equations. At the start $t_0$ the fields must meet the two divergence equations. The two curl equations give the rates of change of $\mathbf{E}$ and $\mathbf{B}$ and carry the fields to $t_1$ and $t_2$. If charge is conserved, the divergence equations stay true at each later time.
:::

## Without charges: $\mathbf{E}$ and $\mathbf{B}$ almost alike

In a region with no charges and no currents, $\rho = 0$ and $\mathbf{J} = \mathbf{0}$, and the equations become
$$ \nabla\cdot\mathbf{E} = 0 , \qquad \nabla\cdot\mathbf{B} = 0 , \qquad \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} , \qquad \nabla\times\mathbf{B} = \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$ {#eq:mxw-vacuum}
Put $c = 1/\sqrt{\mu_0\varepsilon_0}$ and replace $\mathbf{E}$ by $c\mathbf{B}$ and $\mathbf{B}$ by $-\mathbf{E}/c$. Faraday's law becomes the Ampère-Maxwell law, and the Ampère-Maxwell law becomes Faraday's law, so the equations do not change. Without charges, electric and magnetic fields obey the same laws, up to the factor $c$ and one sign. @ex:mxw-check-field found a field of this kind that moves at the speed $c$, and Chapter 13 makes it a wave.

The constant $1/\sqrt{\mu_0\varepsilon_0}$ has the unit of a speed. With the values of the two constants, $\mu_0 = \const[4]{mu_0}$ and $\varepsilon_0 = \const[4]{epsilon_0}$, it is $\const[4]{c}$, the speed of light. @sec:mxw-weber-kohlrausch tells how Weber and Kohlrausch measured this speed in 1856, with charges at rest and charges in motion and no light at all.

::: remark rem:mxw-monopole (If there were magnetic charge)
With sources the symmetry is broken: there is electric charge, and no magnetic charge has ever been found. If a magnetic charge existed, with the density $\rho_m$ and the current density $\mathbf{J}_m$, the equations would become $\nabla\cdot\mathbf{B} = \mu_0\rho_m$ and $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t - \mu_0\mathbf{J}_m$, and the symmetry would be complete. [Dirac]{.idx key="Dirac, Paul"} showed in 1931 that one magnetic charge anywhere would force all electric charges to be whole multiples of one unit, which they are. The searches of @sec:mxw-equations have found none, so we keep $\nabla\cdot\mathbf{B} = 0$.
:::

## Where this goes

Faraday's law and the Ampère-Maxwell law mix $\mathbf{E}$ and $\mathbf{B}$, and @eq:mxw-vacuum treats them almost alike. [Special relativity]{.idx key="special relativity"} makes this exact: an observer who moves sees part of an electric field as a magnetic field, and the two fields are parts of one object (R1). In the language of differential forms the four equations become two, $\mathrm{d}F = 0$ and $\mathrm{d}{\star F} = \mu_0 J$, and $\mathrm{d}F = 0$ contains the two equations without sources (math3:N2, Chapter 16).

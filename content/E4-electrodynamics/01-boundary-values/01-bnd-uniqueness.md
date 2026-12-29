---
title: Two uniqueness theorems
---

In the tray of @fig:bnd-opening we know three things. The foils sit at known potentials, no current leaves through the walls, and the tin takes in as much current as it gives out. We do not know the field at any point. This section shows that the three facts fix the field, so that any potential which meets them, however it was found, is the right one. E1 proved part of this from the mean value of a harmonic function (@sec:pot-laplace), and F4 proved it for a temperature by an energy argument (@sec:pde-conditions). Electrostatics needs one more kind of boundary, a conductor whose charge is known but whose potential is not, and a region that may reach to infinity.

## The problem and its boundary

Take a region $\mathcal{V}$ bounded by a closed surface $S$, which may be made of several pieces: the inner walls of a box, the surfaces of conductors inside it, a large sphere far away. The density $\rho$ of free charge in $\mathcal{V}$ is given. Then the potential obeys Poisson's equation, @eq:pot-poisson, at every point of $\mathcal{V}$. On each piece of $S$ we are told one of three things.

1. The potential $V$ on the piece, as on a conductor joined to a battery or to the ground.
2. The normal derivative $\partial V/\partial n$ on the piece, which is the normal field $-E_n$. On the surface of a conductor this is the same as giving the surface charge, since $\sigma = \varepsilon_0 E_n$ by @eq:gau-conductor-surface.
3. A conductor of unknown potential that carries the known total charge $Q$. Its surface is an equipotential, but nobody tells us which one.

F4 called the first a Dirichlet condition and the second a Neumann condition. The third is new. It is the usual case for an insulated body: we know what charge we put on it, and its potential comes out of the problem.

The tray of water is the same problem with a current in place of the charge. In a steady state the current density $\mathbf{J} = \sigma_\mathrm{w}\mathbf{E}$ has no divergence, and with the conductivity $\sigma_\mathrm{w}$ the same everywhere, $\nabla\cdot\mathbf{E} = 0$, so $V$ obeys Laplace's equation, @eq:pot-laplace. The foils give condition 1. The walls, the bottom and the surface of the water carry no current across them, so $\partial V/\partial n = 0$ there, condition 2. A tin wrapped in tape gives condition 2 as well. A bare tin is one equipotential that takes in zero net current, which is condition 3 with the current through its surface in place of the charge.

## The proof by energy

Suppose that two potentials $V_1$ and $V_2$ both obey Poisson's equation with the same $\rho$ and both meet the conditions on $S$. Their difference $W = V_1 - V_2$ obeys Laplace's equation, since the charges cancel. The identity $\nabla\cdot(W\nabla W) = \lvert\nabla W\rvert^2 + W\nabla^2W$ and the divergence theorem, @thm:gau-div-theorem, give the relation that F4 used for heat:

::: derivation der:bnd-uniqueness (The energy of the difference) {lean="none: the Dirichlet energy argument needs the Laplacian and the divergence theorem in Mathlib, which the pin does not have; it is asked for"}
With $\nabla^2 W = 0$ in $\mathcal{V}$ and $\mathbf{n}$ the normal that points out of $\mathcal{V}$,
$$ \int_{\mathcal{V}} \lvert\nabla W\rvert^2\,\mathrm{d}V = \oint_S W\,\frac{\partial W}{\partial n}\,\mathrm{d}A . $$ {#eq:bnd-energy-identity}
The left side is $2/\varepsilon_0$ times the energy of the field $-\nabla W$. On a piece of type 1, $W = 0$. On a piece of type 2, $\partial W/\partial n = 0$. On a conductor of type 3, $W$ has one value $W_k$ over the whole surface, so the integral over it is $W_k\oint\partial W/\partial n\,\mathrm{d}A$. That integral is minus the flux of the field $-\nabla W$ out of $\mathcal{V}$, which is the flux into the conductor. By Gauss's law it is fixed by the charge of the conductor in the problem of $W$, and that charge is $Q - Q = 0$. So each piece gives zero, and $\lvert\nabla W\rvert^2$, which cannot be negative, is zero everywhere in $\mathcal{V}$.
:::

So $\nabla W = 0$: the two fields are the same, and the potentials differ at most by a constant. If $V$ is given on any piece of $S$, the constant is zero there, so it is zero everywhere. A region that reaches to infinity needs one more step. Let $S$ include a sphere of radius $R$, and let $V \to 0$ far away. Then $W$ falls at least as $1/R$ and $\partial W/\partial n$ at least as $1/R^2$, while the area grows as $R^2$. The integral over the sphere falls at least as $1/R$ and vanishes as $R \to \infty$. We have proved two results, and each is called a **uniqueness theorem** of electrostatics.

::: theorem thm:bnd-first (The first uniqueness theorem) {lean="none: the Dirichlet energy argument needs the Laplacian and the divergence theorem in Mathlib, which the pin does not have; it is asked for"}
In a region where the charge density is given, the potential is fixed by its values on the boundary. If the normal derivative is given on part of the boundary instead of the value, the field is still fixed, and the potential is fixed up to a constant, which is zero if the value is given anywhere.
:::

::: theorem thm:bnd-second (The second uniqueness theorem) {lean="none: the Dirichlet energy argument needs the Laplacian and the divergence theorem in Mathlib, which the pin does not have; it is asked for"}
In a region bounded by conductors, and by a surface far away where $V \to 0$, with the charge density between the conductors given, the field is fixed by the total charge of each conductor.
:::

The theorems do not tell us how to find the potential. They tell us that every method is allowed. A guess that fits, a set of charges placed outside the region, a sum of separated solutions or a grid on a computer: if the result obeys the equation and the conditions, it is the answer, and there is no other. The rest of this chapter lives on that licence.

::: example ex:bnd-cube (A cube with one hot face)
A hollow metal cube is made of six plates, insulated from each other along the edges. One plate is held at $V_0$ and the other five are grounded. Find the potential at the centre of the cube.

*Estimate.* The hot plate is one of six, and the centre is as far from each plate as from any other, so a sixth of $V_0$ is the natural guess.

*Solution.* Call $V_k$ the potential when plate $k$ is at $V_0$ and the rest are grounded. Add the six problems. The sum $V_1 + \cdots + V_6$ obeys Laplace's equation and equals $V_0$ on every plate. The constant $V_0$ does the same, so by @thm:bnd-first the sum is $V_0$ everywhere inside. A turn of the cube carries any plate to any other and leaves the centre where it is, so the six problems give the centre the same potential. Each gives $V_0/6$.

*Check.* @sec:bnd-slots finds $V_1$ at every point as a series. At the centre the first term is $0.1738\,V_0$, and the sum of the series is $0.16667\,V_0$.
:::

The guess was right here, but only because uniqueness backed it. The same reasoning gives a sharper fact about averages. On a sphere drawn in empty space, the mean of the potential equals its value at the centre (@sec:pot-laplace). The cube is the same rule with a cube in place of the sphere, true at the centre only, because of the symmetry.

## Shields and the ice pail

E1 showed with field lines that an empty cavity in a conductor has no field in it (@fig:gau-empty-cavity). Uniqueness gives the same result in one line, for a cavity of any shape. Inside the cavity, $V$ equal to the potential of the conductor obeys Laplace's equation and meets condition 1 on the wall. By @thm:bnd-first it is the potential, so the field in the cavity is exactly zero. Nothing in the argument depends on the thickness of the wall. A static field is shut out as well by a foil of \qty{10}{\micro m} as by a plate of \qty{1}{cm}. A field that changes in time gets into a thin wall, and Chapter 6 finds how far.

E1 also stated that a charge $q$ in a cavity spreads the charge of the outer surface as if the cavity were not there (@fig:gau-cavity). Now we can prove it. Take as region the space outside the conductor. It is bounded by the outer surface, which carries the total charge $Q + q$ of the conductor and of the charge in the cavity, and by a sphere far away. By @thm:bnd-second the field outside is fixed by $Q + q$ and by the shape of the outer surface. Where $q$ sits in the cavity does not enter. This is why Faraday's ice pail reads the same wherever the ball hangs (@fig:gau-ice-pail). The pail is not closed, and its mouth spoils the argument near the rim, which is why E1 found 84 percent there and the full charge deeper in.

## Earnshaw's theorem

A charge $q$ sits at a point with no other charge, in the field of fixed charges and conductors. Its energy is $U = qV$. For a stable balance the force must vanish and $U$ must have a minimum, so the three second derivatives $\partial^2U/\partial x^2$, $\partial^2U/\partial y^2$ and $\partial^2U/\partial z^2$ must all be positive. Their sum is $q\nabla^2V = 0$, by Laplace's equation. Three numbers with zero sum cannot all be positive. So at least one direction leads away, and a small push along it grows. The same holds for any number of charges held by their own electric forces, since each sits in the field of the others. This is **Earnshaw's theorem**: no set of charges can rest in stable balance under electrostatic forces only. Samuel Earnshaw proved it in 1842 for any force that falls as the inverse square of the distance [@earnshaw1842].

Gravity does not help: a uniform weight adds a term linear in $z$ to $U$, and that has no curvature. The ways out are fields that change in time, magnetic fields, and feedback that measures the position and corrects the field. Matter itself is stable for a reason outside classical physics, as the quantum volumes show.

The simplest field with a balance point is a saddle. Four long rods parallel to the $z$ axis, at the distance $r_0$ from it, carry $+V_0/2$ on the pair on the $x$ axis and $-V_0/2$ on the pair on the $y$ axis. Near the axis the potential is
$$ V = \frac{V_0}{2r_0^2}\left(x^2 - y^2\right) , $$ {#eq:bnd-saddle}
which obeys Laplace's equation and takes the values of the rods at $x = \pm r_0$ and $y = \pm r_0$. If the rods have the shape of the hyperbolas $x^2 - y^2 = \pm r_0^2$, @eq:bnd-saddle holds everywhere between them, by @thm:bnd-first. A positive ion on the axis is pushed back toward it along $x$ and pushed away from it along $y$ (@fig:bnd-paul (a)).

::: figure fig:bnd-paul {fig=e4-01-paul width=1}
The saddle of four rods and the Paul trap. (a) The equipotentials of @eq:bnd-saddle between four rods at $\pm V_0/2$, seen end on, with the force on a positive ion at four points: toward the axis along $x$, away from it along $y$. (b) The position $x$ of an ion against time in units of the period $2\pi/\Omega$ of the voltage, for $q_\mathrm{M} = 0.367$, from the equation of motion (ink) and from the pseudopotential of @eq:bnd-pseudo (dashed). The fast wobble rides on a slow swing at $\Omega/7.7$.
:::

## The Paul trap

Now let the voltage on the rods swing, $V_0\cos\Omega t$. The saddle turns over twice in each period: half the time $x$ is the stable direction, half the time $y$. Wolfgang Paul found in the 1950s that an ion can stay near the axis of such a field [@paul1990]. The field at $\mathbf{r}$ has the amplitude $\mathbf{E}_0(\mathbf{r})$, here $E_0 = V_0 r/r_0^2$, and it pushes an ion of mass $m$ and charge $e$ into a fast wobble $\boldsymbol{\xi} = -e\mathbf{E}_0\cos\Omega t/(m\Omega^2)$, in step against the force. During the half period in which the wobble carries the ion outward, the field there is stronger and points inward. Averaged over a period, the stronger push back wins. The slow motion $\mathbf{R}$ of the centre of the wobble feels the average force of the potential energy
$$ U_\mathrm{eff} = \frac{e^2E_0^2}{4m\Omega^2} , $$ {#eq:bnd-pseudo}
called the pseudopotential. The ion is driven toward the place where the field swings least. In the trap of four rods that is the axis, with $U_\mathrm{eff} = e^2V_0^2(x^2 + y^2)/(4m\Omega^2r_0^4) = \tfrac{1}{2}m\omega^2(x^2 + y^2)$, so the ion swings about the axis at the secular angular frequency
$$ \omega = \frac{eV_0}{\sqrt{2}\,m\Omega r_0^2} = \frac{q_\mathrm{M}\,\Omega}{2\sqrt{2}} , \qquad q_\mathrm{M} = \frac{2eV_0}{m r_0^2\Omega^2} . $$ {#eq:bnd-secular}
The number $q_\mathrm{M}$ is the parameter of Mathieu's equation, which the motion obeys exactly. The averaging holds when the wobble is small next to the swing, which needs $q_\mathrm{M}$ below about 0.4. Above $q_\mathrm{M} = 0.908$ no ion stays at all. Along the axis two end electrodes with a small static voltage close the trap. Earnshaw allows that: the static field holds the ion along $z$ and pushes it outward a little, and the pseudopotential is far stronger.

::: example ex:bnd-paul (An ion of calcium in a trap)
A trap of four rods with $r_0 = \qty{1.00}{mm}$ carries $V_0 = \qty{300}{V}$ at $\Omega/2\pi = \qty{10.0}{MHz}$. It holds an ion $^{40}\mathrm{Ca}^+$ of mass $m = \qty{6.64e-26}{kg}$. Find $q_\mathrm{M}$, the secular frequency, and the depth of the trap at the rods.

*Estimate.* Traps of this kind hold ions with secular frequencies of order \qty{1}{MHz}, a tenth of the drive, and depths of a few electronvolts and more.

*Solution.* By @eq:bnd-secular,
$$ q_\mathrm{M} = \frac{2 \times \qty{1.602e-19}{C} \times \qty{300}{V}}{\qty{6.64e-26}{kg} \times (\qty{1.00e-3}{m})^2 \times (2\pi \times \qty{1.00e7}{s^{-1}})^2} = 0.367 , $$
and $\omega/2\pi = 0.367 \times \qty{10.0}{MHz}/(2\sqrt{2}) = \qty{1.30}{MHz}$. At the rods, $r = r_0$, @eq:bnd-pseudo gives $U_\mathrm{eff} = e^2V_0^2/(4m\Omega^2r_0^2) = q_\mathrm{M}\,eV_0/8 = \qty{13.8}{eV}$.

*Check.* The wobble is $q_\mathrm{M}/2 = 0.18$ of the distance from the axis, small enough for the average, and @fig:bnd-paul (b) agrees with the exact motion. An ion at room temperature has a thermal energy near \qty{0.025}{eV}, five hundred times less than the depth, so in a good vacuum it stays for days. Real traps cool the ion with lasers until it sits within a micrometre of the axis.
:::

The Penning trap holds a charge with a static saddle and a strong uniform magnetic field along the axis. The magnetic force bends the outward drift into a circle, so again it is not electrostatics only. Traps of both kinds hold single ions and single electrons, and the most precise measurements of the magnetic moment of the electron were made in a Penning trap.

::: check chk:bnd-uniqueness
1. A metal sphere carries the charge $Q$ and nothing else is near. Without any calculation, why must its charge spread evenly?
2. The tray of water has its walls painted with a conducting paint, all joined together but to nothing else. Which condition do the walls now give, and is the answer still unique?
3. Find the potential at the centre of a closed box shaped like a regular tetrahedron, with one face at $V_0$ and three faces grounded.
4. In @ex:bnd-paul the drive is raised to \qty{20}{MHz} with the same $V_0$. What happens to $q_\mathrm{M}$ and to the secular frequency?
:::

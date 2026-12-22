---
title: The four equations
---

Rub a balloon, and it pulls bits of paper. Break a magnet, and you hold two magnets. Drop a magnet into a copper pipe, and it falls slowly. Bring a compass near a wire with a current, and its needle turns. Four laws stand behind these four experiments, and they describe every electric and magnetic field of this volume. We have met three of them: Gauss's law in Chapter 3, [Gauss's law for the magnetic field]{.idx key="Gauss's law!for the magnetic field"} in Chapter 8, and Faraday's law in Chapter 10. The fourth is the Ampère-Maxwell law of @sec:mxw-displacement. Together they are the **equations of Maxwell**. In this section we write them for loops and surfaces, then for points, and then we list the experiments that test them.

## The four laws in integral form

Two of the laws are about a closed surface $S$, and two are about a closed loop $C$. Let $Q_\text{enc}$ be the charge inside $S$, $I_\text{enc}$ the current of charges through a surface with the edge $C$, and $\Phi_E$ and $\Phi_B$ the electric and magnetic flux through that surface. The normal of a closed surface points out, and the normal of an open surface goes with the direction round its edge by the right-hand rule.

::: law law:mxw-maxwell (The equations of Maxwell in integral form) {evidence=xp:mxw-weber-kohlrausch lean="none: empirical laws; the evidence for each equation is listed at the end of this section"}
$$ \oint_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} = \frac{Q_\text{enc}}{\varepsilon_0} , $$ {#eq:mxw-int-gauss}
$$ \oint_S \mathbf{B}\cdot\mathrm{d}\mathbf{A} = 0 , $$ {#eq:mxw-int-no-monopole}
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} , $$ {#eq:mxw-int-faraday}
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} . $$ {#eq:mxw-int-ampere}
:::

@fig:mxw-four draws each law as a picture. In words they say:

1. The flux of $\mathbf{E}$ out of a closed surface is the charge inside, divided by $\varepsilon_0$. Lines of $\mathbf{E}$ start on positive charges and end on negative ones.
2. The flux of $\mathbf{B}$ out of a closed surface is always zero. There is no magnetic charge, and lines of $\mathbf{B}$ have no ends.
3. The circulation of $\mathbf{E}$ round a loop, the emf, is minus the rate of change of the magnetic flux through the loop. A changing magnetic field makes an electric field that goes round it.
4. The circulation of $\mathbf{B}$ round a loop is $\mu_0$ times the current through the loop, plus $\mu_0\varepsilon_0$ times the rate of change of the electric flux. A current or a changing electric field makes a magnetic field that goes round it.

::: figure fig:mxw-four {fig=e1-12-four width=1 interactive=four-equations}
The four equations as pictures. (a) Gauss's law: field lines of $\mathbf{E}$ leave a closed surface round a positive charge. (b) No magnetic charge: the lines of $\mathbf{B}$ of a bar magnet are closed, and as many enter a closed surface as leave it. (c) Faraday's law: a magnetic field that grows makes an electric field that circles it, in the direction of the minus sign. (d) The Ampère-Maxwell law: a current, or an electric field that grows, makes a magnetic field that circles it. On the site each picture is a tab with its equation and the experiment that tests it.
:::

In the two laws of closed surfaces, only what is inside counts. In @fig:mxw-gauss-surface (a) each line of $\mathbf{E}$ from the charge crosses the surface once, outward. In (b) the charge is outside: each line that enters the surface also leaves it, and the flux is zero. Lines of $\mathbf{B}$ have no ends, so every line of $\mathbf{B}$ is of the second kind, wherever the surface is (@fig:mxw-no-monopole).

::: figure fig:mxw-gauss-surface {fig=e1-12-gauss-surface width=1}
Gauss's law on a closed surface $S$ of any shape, with its outward normals $\mathrm{d}\mathbf{A}$. (a) The charge is inside: every line of $\mathbf{E}$ leaves through $S$, and the flux is $Q/\varepsilon_0$. (b) The charge is outside: each line that crosses $S$ goes in once and out once, and the flux is zero.
:::

::: figure fig:mxw-no-monopole {fig=e1-12-no-monopole width=1}
No magnetic charge. (a) The lines of $\mathbf{B}$ round a wire are closed circles. Each circle that enters the closed surface $S$ also leaves it, so the flux out of $S$ is zero. (b) A magnetic charge would send lines of $\mathbf{B}$ out through every closed surface round it. None has been found.
:::

Look at the signs in (c) and (d) of @fig:mxw-four: one is minus and the other is plus. A growing $\mathbf{B}$ makes an $\mathbf{E}$ that circles it in the left-hand sense, as Lenz's law of Chapter 10 says. A growing $\mathbf{E}$ makes a $\mathbf{B}$ that circles it in the right-hand sense, like the field of a current in the same direction. Chapter 13 shows that this difference in sign is what makes the fields travel as a wave.

@fig:mxw-faraday-loop and @fig:mxw-ampere-loop draw the two laws of loops in space. The normal $\hat{\mathbf{n}}$ of the surface goes with the direction round $C$ by the right-hand rule. Any surface with the edge $C$ gives the same flux of $\mathbf{B}$: a flat surface and a bag on $C$ close a region, and by the second law no flux of $\mathbf{B}$ leaves it. For the Ampère-Maxwell law, @eq:mxw-same-sum gives the same freedom to the sum of the current and the displacement current.

::: figure fig:mxw-faraday-loop {fig=e1-12-faraday-loop width=1}
Faraday's law on a loop $C$, seen from a little above. A uniform $\mathbf{B}$ points up and grows, and $\mathbf{E}$ goes round $C$ against the direction of the right-hand rule: the minus sign. (a) A flat surface on $C$, with its normal $\hat{\mathbf{n}}$. (b) A bag on the same $C$: the same lines of $\mathbf{B}$ cross it, so the flux is the same.
:::

::: figure fig:mxw-ampere-loop {fig=e1-12-ampere-loop width=1}
The Ampère-Maxwell law on a loop $C$ with a flat surface. (a) A current $I$ goes up through the surface, and $\mathbf{B}$ goes round $C$ by the right-hand rule. (b) No current, but a growing $\mathbf{E}$ points up through the surface, and $\mathbf{B}$ goes round $C$ in the same sense: the plus sign of the law.
:::

The four laws do not say what the fields do to a charge. For this we need the Lorentz force (@law:mag-lorentz). A charge $q$ with the velocity $\mathbf{v}$ feels
$$ \mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B}) . $$ {#eq:mxw-lorentz}
So charges and currents make the fields by the four equations, and the fields push the charges by the Lorentz force. With Newton's second law of M1 for the motion of the charges, the five equations contain the whole classical theory of electricity and magnetism.

::: check chk:mxw-integral
1. A closed surface holds a bar magnet and nothing else. What is the flux of $\mathbf{B}$ out of it?
2. The magnetic flux through a ring grows at \qty{0.20}{Wb/s}. What is the circulation of $\mathbf{E}$ round the ring?
3. Which of the four laws change if the charges in the region move, and which do not?
:::

## From loops to points {#sec:mxw-differential}

Each law in [integral form]{.idx key="Maxwell's equations!integral form"} is about a whole surface or a whole loop. But a wave needs a law that says what happens at one point and the next moment. To get it, we shrink the surface or the loop to the point. For a closed surface, Chapter 3 did this with the divergence (@def:gau-divergence) and the divergence theorem (@thm:gau-div-theorem). For a loop we need a second kind of derivative of a field, the curl, which Chapter 8 defines (@def:bsv-curl). We recall it here.

::: remark rem:mxw-curl (The curl)
Take a point $P$, a unit vector $\hat{\mathbf{n}}$, and a small flat loop round $P$ at right angles to $\hat{\mathbf{n}}$, with the area $\Delta A$ and the direction of the right-hand rule. The curl of a field $\mathbf{F}$ is the vector $\nabla\times\mathbf{F}$ whose component along $\hat{\mathbf{n}}$ is the circulation per area,
$$ (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}} = \lim_{\Delta A \to 0}\frac{1}{\Delta A}\oint \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} . $$ {#eq:mxw-curl}
In Cartesian coordinates,
$$ \nabla\times\mathbf{F} = \left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z},\ \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x},\ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right) . $$ {#eq:mxw-curl-cartesian}
:::

The curl measures how much a field whirls round a point: it is what turns the paddle wheel of Chapter 8. @fig:mxw-curl (a) shows the field $\mathbf{F} = (-y, x, 0)$, which goes round the origin. A small square of side $h$ at the origin has the circulation $4 \cdot h \cdot h/2 = 2h^2$, so the curl has the $z$ component 2, as @eq:mxw-curl-cartesian gives: $\partial F_y/\partial x - \partial F_x/\partial y = 1 - (-1) = 2$. A field can have a curl even when its arrows do not go round in circles. In @fig:mxw-curl (b) the field is $(y, 0, 0)$: the arrows point along $x$ above the axis and against $x$ below it. They grow with the distance from the axis. Go round a square at the origin in the right-hand sense. The top edge and the bottom edge both go against the arrows, so the circulation is $-h^2$ and the curl is $-1$, into the page. In Chapter 4 the electrostatic field had zero curl (@eq:pot-curl). Where a magnetic field changes, this is no longer true.

::: figure fig:mxw-curl {fig=e1-12-curl width=1}
The curl as the circulation round a small loop. (a) The field $(-y, x)$ goes round the origin, and a small square at the origin has the circulation $2h^2$: the curl is 2. (b) The field $(y, 0)$ points along $x$ above the axis and against it below, and its lines are straight. Round the square both the top and the bottom edge go against the arrows, and the curl is $-1$, into the page. (c) Stokes' theorem: a surface cut into small squares. The circulations along each inner edge cancel, and only the outer edge remains.
:::

@fig:mxw-curl (c) shows the step from small loops to a large one. Cut a surface $S$ with the edge $C$ into small squares, and go round each square in the same sense. Each inner edge belongs to two squares, which go along it in opposite directions, so the inner edges cancel. The sum of the small circulations is the circulation round $C$. Each small circulation is the curl times the small area. In the limit of small squares the sum becomes an integral, and we get Stokes' theorem (@eq:bsv-stokes): for a surface $S$ with the edge $C$, and a field $\mathbf{F}$ with continuous derivatives on $S$,
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} = \int_S (\nabla\times\mathbf{F})\cdot\mathrm{d}\mathbf{A} . $$ {#eq:mxw-stokes}
Math 3.0 gives the proof (math3:N2, Chapter 15). With the two theorems, each integral law becomes a law at each point.

::: derivation der:mxw-differential (The equations at a point)
*Gauss's law.* The charge inside $S$ is $Q_\text{enc} = \int_V \rho\,\mathrm{d}V$, where $\rho$ is the charge per volume and $V$ the region inside $S$. The divergence theorem turns the flux into $\int_V \nabla\cdot\mathbf{E}\,\mathrm{d}V$. The two integrals are equal for every region, so the integrands are equal at every point: $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$. This is @eq:gau-differential of Chapter 3.

*No magnetic charge.* In the same way, $\int_V \nabla\cdot\mathbf{B}\,\mathrm{d}V = 0$ for every region, so $\nabla\cdot\mathbf{B} = 0$.

*Faraday's law.* [Stokes' theorem]{.idx} turns the circulation of $\mathbf{E}$ into $\int_S (\nabla\times\mathbf{E})\cdot\mathrm{d}\mathbf{A}$. For a surface that does not move, $\mathrm{d}\Phi_B/\mathrm{d}t = \int_S (\partial\mathbf{B}/\partial t)\cdot\mathrm{d}\mathbf{A}$. The two surface integrals are equal for every surface, so $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$.

*The Ampère-Maxwell law.* The current through $S$ is $\int_S \mathbf{J}\cdot\mathrm{d}\mathbf{A}$, with the current density $\mathbf{J}$ of Chapter 6. Stokes' theorem on the left and the same step for $\Phi_E$ give
$$ \int_S (\nabla\times\mathbf{B})\cdot\mathrm{d}\mathbf{A} = \int_S \left(\mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}\right)\cdot\mathrm{d}\mathbf{A} $$
for every surface, so $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$.
:::

Together these are the four equations that people print on T-shirts:
$$ \nabla\cdot\mathbf{E} = \frac{\rho}{\varepsilon_0} , $$ {#eq:mxw-diff-gauss}
$$ \nabla\cdot\mathbf{B} = 0 , $$ {#eq:mxw-diff-no-monopole}
$$ \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} , $$ {#eq:mxw-diff-faraday}
$$ \nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$ {#eq:mxw-diff-ampere}
Which form should you use? Take the integral form when a symmetry makes the field the same over a surface or along a loop, as in Chapters 3 and 8. Take the [differential form]{.idx key="Maxwell's equations!differential form"} for a field that changes from point to point. Chapter 13 starts from it. The table gives both forms side by side.

| Law | Integral form | Differential form | In words |
| --- | --- | --- | --- |
| Gauss | $\oint_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} = Q_\text{enc}/\varepsilon_0$ | $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ | charge is the source of $\mathbf{E}$ |
| No magnetic charge | $\oint_S \mathbf{B}\cdot\mathrm{d}\mathbf{A} = 0$ | $\nabla\cdot\mathbf{B} = 0$ | lines of $\mathbf{B}$ have no ends |
| Faraday | $\oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\mathrm{d}\Phi_B/\mathrm{d}t$ | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ | a changing $\mathbf{B}$ makes a circling $\mathbf{E}$ |
| Ampère-Maxwell | $\oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ | $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ | a current or a changing $\mathbf{E}$ makes a circling $\mathbf{B}$ |

::: example ex:mxw-check-field (Check a field against the equations)
In a region with no charges and no currents, the field is $\mathbf{E} = E_0\cos(kz - \omega t)\,\hat{\mathbf{x}}$ and $\mathbf{B} = B_0\cos(kz - \omega t)\,\hat{\mathbf{y}}$, with constants $E_0$, $B_0$, $k$ and $\omega$. Which conditions must the constants meet?

*Divergences.* $E_x$ depends only on $z$ and $t$, so $\partial E_x/\partial x = 0$ and $\nabla\cdot\mathbf{E} = 0$. In the same way $\nabla\cdot\mathbf{B} = 0$. Both Gauss laws hold with $\rho = 0$, for any constants.

*Faraday.* By @eq:mxw-curl-cartesian the only component of $\nabla\times\mathbf{E}$ is $\partial E_x/\partial z = -kE_0\sin(kz - \omega t)$, along $y$. The right side is $-\partial B_y/\partial t = -\omega B_0\sin(kz - \omega t)$, along $y$. They agree if $kE_0 = \omega B_0$.

*Ampère-Maxwell.* The only component of $\nabla\times\mathbf{B}$ is $-\partial B_y/\partial z = kB_0\sin(kz - \omega t)$, along $x$. With $\mathbf{J} = 0$ the right side is $\mu_0\varepsilon_0\,\partial E_x/\partial t = \mu_0\varepsilon_0\omega E_0\sin(kz - \omega t)$. They agree if $kB_0 = \mu_0\varepsilon_0\omega E_0$.

*Result.* The first condition gives $E_0/B_0 = \omega/k$, and the second gives $E_0/B_0 = k/(\mu_0\varepsilon_0\omega)$. Set the two equal: $(\omega/k)^2 = 1/(\mu_0\varepsilon_0)$. The pattern moves along $z$ at the speed $\omega/k = 1/\sqrt{\mu_0\varepsilon_0} = \const[3]{c}$, and $E_0 = cB_0$. This is only a check that the equations allow such a pattern. Chapter 13 builds the full wave from it, with its energy, its momentum and its sources.
:::

::: check chk:mxw-differential
1. Compute the curl of $\mathbf{F} = (0, x^2, 0)$.
2. In a region the magnetic field is $\mathbf{B} = (\qty{0.30}{T/s})\,t\,\hat{\mathbf{z}}$. What is $\nabla\times\mathbf{E}$ there?
3. Can a field have $\nabla\times\mathbf{B} = \mathbf{0}$ at a point where $\mathbf{J}$ is not zero?
:::

## The evidence for each equation

Why should you believe these four lines? Each one is a summary of experiments, and each one has been tested well beyond the experiments that first suggested it. @fig:mxw-evidence sketches one test of each, and the list below gives the evidence in more detail.

::: figure fig:mxw-evidence {fig=e1-12-evidence width=1}
One test of each equation. (a) Gauss's law: two metal shells, one inside the other. The outer shell is joined to a high voltage, and a detector on the inner shell finds no field. (b) No magnetic charge: a bar magnet broken in two gives two magnets, each with a north and a south end. (c) Faraday's law: a magnet falls slowly through a copper pipe, because it drives currents round the pipe. (d) The Ampère-Maxwell law: a small coil in the gap of a charging capacitor picks up the magnetic field there.
:::

- Gauss's law follows from the inverse square law of Coulomb (@sec:gau-law). [Williams]{.idx key="Williams, E. R."}, [Faller]{.idx key="Faller, J. E."} and [Hill]{.idx key="Hill, H. A."} found no field inside a charged shell, so the law holds to better than one part in $10^{15}$ (@xp:gau-williams). The [ice pail]{.idx key="ice-pail experiment"} of Chapter 3 (@lab:gau-ice-pail) tests the law on a desk.
- No magnetic charge. Every magnet that has been cut has given two magnets, each with two poles. [Searches]{.idx key="magnetic monopole!searches for"} in cosmic rays, in old rocks and at particle colliders have found no particle with a magnetic charge. One detector saw one event in 1982 that looked like such a particle [@cabrera1982], and no detector has seen a second one.
- Faraday's law. Every generator and transformer tests it. In the home lab of Chapter 10 a magnet falls slowly through a copper pipe. Its changing flux makes currents in the pipe, and these push against its motion.
- The Ampère-Maxwell law. The current term is tested by the field of a coil and by the force between the coils of the [current balance]{.idx} (@xp:bsv-current-balance). The displacement term is tested by the field inside a charging capacitor (@xp:mxw-bartlett-corle) and by the existence of electromagnetic waves, which [Hertz]{.idx key="Hertz, Heinrich"} made in 1888 (Chapter 13). The equations give these waves the speed $1/\sqrt{\mu_0\varepsilon_0}$, and measurements with only charges and currents give the speed of light for it (@xp:mxw-weber-kohlrausch, @lab:mxw-speed-of-light).

::: remark rem:mxw-limits (Where the equations stop)
The equations hold for all the fields of this volume, from a balloon to a power line. They hold in the same form for a radio wave and for light, and with the Lorentz force they are exact in special relativity, R1 in the map of Physics 3.0. They are not enough where the quanta of the field matter. Examples are single photons, the light of one atom, and fields so strong that they make pairs of particles. [Quantum electrodynamics]{.idx key="quantum electrodynamics"} keeps the equations of Maxwell as the limit for many photons, and Q1 starts on that road.
:::

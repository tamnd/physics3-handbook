---
title: The force in a non-uniform field
---

To sort atoms by the direction of their magnets, Stern needed a field that pushes on a magnet and does more than turn it. A uniform field cannot do that. It pulls the two poles of a compass needle with equal forces in opposite directions. The needle turns, but its centre stays put. A field that is stronger on one side than on the other pulls harder on one pole, and the needle moves. This section finds that force and the trace that classical physics expects from a beam.

## The force on a small magnet

A magnet with the fixed moment $\boldsymbol{\mu}$ has the energy $U = -\boldsymbol{\mu}\cdot\mathbf{B}$ in the field $\mathbf{B}$ (@eq:mag-dipole-energy). Where this energy changes from place to place, a force pushes the magnet towards lower energy, $\mathbf{F} = -\nabla U$:
$$
\mathbf{F} = \nabla(\boldsymbol{\mu}\cdot\mathbf{B}).
$$ {#eq:stg-force}
The rule needs two conditions. The moment must keep its size and direction while it moves. The magnet must also be small compared with the distance over which the field changes. An atom is a tenth of a nanometre across, and the field changes over a tenth of a millimetre. The second condition holds by a factor of a million. In a uniform field the gradient is zero and so is the force, as for the compass.

In the magnet of Gerlach and Stern the field points mainly along one direction, the $z$ axis, and its strength changes fastest along $z$. Then @eq:stg-force has three terms for $F_z$, one for each component of $\boldsymbol{\mu}$. The moment precesses about the field (@sec:stg-atomic-magnets), so $\mu_x$ and $\mu_y$ turn round many times during the flight. An atom spends about $\qty{5e-5}{s}$ in the magnet, so an orbital moment turns about $8 \times 10^5$ times in a field of a tesla. The terms with $\mu_x$ and $\mu_y$ average to zero, and only $\mu_z$ stays:
$$
F_z = \mu_z\,\frac{\partial B_z}{\partial z}.
$$ {#eq:stg-force-z}
A field cannot change along $z$ only. Magnetic field lines never begin or end, so $\nabla\cdot\mathbf{B} = 0$ and $\partial B_x/\partial x + \partial B_y/\partial y = -\partial B_z/\partial z$. The field also changes sideways, but those changes push on $\mu_x$ and $\mu_y$, and the precession averages them away. The force depends on the component of the moment along the field and on the gradient $G = \partial B_z/\partial z$, and on nothing else. @fig:stg-dipole-gradient shows the two extreme cases.

::: figure fig:stg-dipole-gradient {fig=q1-10-dipole-gradient width=0.85 alt="Two panels. Each shows field lines that come up from the bottom and crowd together towards the top, so the field is stronger higher up. Panel a, moment up: a small arrow labelled mu points up, and a thick arrow labelled F points up from it. Panel b, moment down: the small arrow points down, and the thick arrow F points down. An axis arrow labelled z points up beside the panels."}
A small magnet in a field that grows upwards. (a) A moment along the field moves up, towards the stronger field. (b) A moment against the field moves down. The force is $F_z = \mu_z G$, @eq:stg-force-z.
:::

## A magnet with a steep gradient

A gradient of a few teslas per metre, as near a bar magnet, is far too weak. Stern needed a field that changes by a tesla in a millimetre. Erwin Madelung suggested the shape of the pole pieces [@toennies2011]. One pole ends in a sharp knife edge, and the other has a groove along it, @fig:stg-pole-pieces. The field lines crowd into the edge, so the field is strongest there and falls quickly away from it. Near the edge the gradient reaches about $\qty{10}{T/cm}$, which is $\qty{1000}{T/m}$ [@friedrich2003]. Gerlach and Stern measured it at four distances below the edge, @fig:stg-pole-pieces (b). The beam is a narrow ribbon that runs along the edge, a little below it.

::: figure fig:stg-pole-pieces {fig=q1-10-pole-pieces width=1 alt="Two panels. Panel a: a cross section of two iron pole pieces, the upper one ending downwards in a sharp wedge labelled knife edge, the lower one with a rectangular groove facing it. Field lines run from the wedge to the lower pole, crowded near the wedge and spread out near the groove. A small dot below the edge marks the beam, and a bar marks 1 mm. Panel b: the field gradient in T per mm against the distance from the edge in mm, four points with error bars that fall from 2.35 at 0.15 mm to 1.12 at 0.40 mm."}
The magnet of Gerlach and Stern in cross section. (a) Field lines computed for a model of the pole pieces [@mostafaeipour2024]. The wedge of $64^\circ$ has its tip $\qty{1}{mm}$ above a groove $\qty{1.5}{mm}$ wide. The lines crowd into the knife edge, so the field is strongest there. The beam runs along the edge into the page. (b) The gradient that Gerlach and Stern measured below the edge [@gerlach1922b], read from a replot [@mostafaeipour2024]. It halves between 0.15 and $\qty{0.40}{mm}$.
:::

::: example ex:stg-force (The force on a silver atom)
A silver atom with $\mu_z = \mu_\mathrm{B}$ flies through a gradient of $\qty{1000}{T/m}$. The atom has the mass $m_\mathrm{Ag} = \qty{1.791e-25}{kg}$. Find the force and compare it with the weight. Then find the deflection after $D = \qty{3.5}{cm}$ at $\qty{639}{m/s}$, a typical speed in the beam of Section 3.

By @eq:stg-force-z, $F_z = \qty{9.274e-24}{J/T} \times \qty{1000}{T/m} = \qty{9.27e-21}{N}$. The weight of the atom is $\qty{1.757e-24}{N}$, so the magnetic force is 5280 times larger. The acceleration is $F_z/m_\mathrm{Ag} = \qty{5.18e4}{m/s^2}$. The flight takes $t = D/v = \qty{5.48e-5}{s}$, so the atom moves sideways by $\tfrac12(F_z/m_\mathrm{Ag})t^2 = \qty{0.078}{mm}$. An atom with the opposite moment moves the other way, so the two would end up $\qty{0.155}{mm}$ apart. In the same time gravity pulls the atom down by $\qty{15}{nm}$, which we can ignore.
:::

## What a classical beam should do

In the oven the atoms collide all the time, so their moments point in every direction with equal chance. Picture each moment as an arrow from the centre of a sphere to a point on its surface. Equal chance for every direction means that the points cover the sphere evenly, @fig:stg-classical-band. What does that say about $\mu_z = \mu\cos\theta$?

::: derivation der:stg-classical-band (The spread of the component along the field)
Take moments of size $\mu$ whose directions cover the sphere evenly. The band of the sphere between the polar angles $\theta$ and $\theta + \mathrm{d}\theta$ has the area $2\pi\sin\theta\,\mathrm{d}\theta$ on a unit sphere, out of $4\pi$. So the fraction of moments in it is
$$
\mathrm{d}P = \frac{1}{2}\sin\theta\,\mathrm{d}\theta = \frac{1}{2}\,\bigl|\mathrm{d}(\cos\theta)\bigr|.
$$ {#eq:stg-uniform-cos}
Each value of $\cos\theta$ between $-1$ and $1$ is equally likely. Hence $\mu_z = \mu\cos\theta$ is spread evenly between $-\mu$ and $+\mu$. Archimedes found the geometry behind it. A band of a sphere has the same area as the band of equal height on the cylinder around it.
:::

In the magnet nothing changes this spread. The vacuum is so good that an atom meets no other atom on its way, so nothing can turn its moment. The field makes each moment precess at a fixed angle, which keeps $\mu_z$. Even in equilibrium the moments would hardly line up, because $\mu_\mathrm{B}B$ is less than a thousandth of $k_\mathrm{B}T$ (@ex:stg-thermal). So the force $\mu_zG$ takes every value between $-\mu G$ and $+\mu G$ with equal chance. For atoms of one speed, the deflections cover a range evenly, from the largest deflection up to the largest deflection down. A real beam has many speeds. Slow atoms spread wide and fast atoms spread little, so all of them overlap in the middle. The classical trace is one band, densest along its centre line and with no gap, as in @fig:stg-opening a.

::: figure fig:stg-classical-band {fig=q1-10-classical-band width=0.95 alt="Two panels. Panel a: a circle drawn as a sphere, seen a little from above, with a vertical axis labelled z and an equator ellipse, covered with 400 small dots spread over its near half. Panel b: a histogram of mu z over mu from minus 1 to plus 1 in 20 bars of nearly equal height, around a horizontal dashed line at the expected height of 200."}
Random directions of 4000 atomic moments, from a computer draw with a fixed seed. (a) The tips of 400 moments on the near half of the sphere. They cover the surface evenly and look crowded at the rim only because the surface turns away there. (b) The component $\mu_z/\mu$ of all 4000 is spread evenly between $-1$ and $1$, @eq:stg-uniform-cos. The dashed line is the expected height of each bar.
:::

::: check chk:stg-gradient
1. A compass needle sits in a uniform field. Does the field move the needle, turn it, or both?
2. The gradient in a magnet is doubled. By what factor does the deflection of an atom change?
3. The moments in a beam point in random directions. What fraction of them have $\mu_z > \mu/2$?
:::

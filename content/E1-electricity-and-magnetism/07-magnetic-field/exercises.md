---
title: Problems
---

Use the constants of the back of the book. Give each answer with the number of significant figures of the data. In these problems the charges move slowly next to the speed of light, so the momentum is $m\mathbf{v}$.

## The magnetic field and the Lorentz force

::: exercise exr:mag-directions {level=1 kind=computation}
@fig:mag-exr-directions shows four charges, each with its velocity $\mathbf{v}$, in a uniform field $\mathbf{B}$. For each, find the direction of the magnetic force, or say that it is zero. (a) A proton moves toward the top of the page in a field into the page. (b) An electron moves to the right in a field out of the page. (c) A proton moves to the left in a field that points to the right. (d) An electron moves into the page in a field that points toward the top of the page.
:::

::: figure fig:mag-exr-directions {fig=e1-07-exr-directions width=0.95}
The four charges of @exr:mag-directions. A cross in a circle is a vector into the page, and a dot in a circle is a vector out of the page.
:::

::: exercise exr:mag-force-vector {level=2 kind=computation}
A proton has the velocity $\mathbf{v} = (\qty{2.0e5}{m/s}, \qty{3.0e5}{m/s}, 0)$ in the field $\mathbf{B} = (0, \qty{0.40}{T}, \qty{0.30}{T})$. (a) Find the force $\mathbf{F}$ on it, in components. (b) Find the size of $\mathbf{F}$. (c) Show that $\mathbf{F}$ is at a right angle to $\mathbf{v}$ and to $\mathbf{B}$. (d) Find the angle between $\mathbf{v}$ and $\mathbf{B}$, and check that $F = evB\sin\theta$ gives the same size.
:::

::: exercise exr:mag-crt {level=2 kind=context}
In an old television tube, electrons start at rest and move through a potential difference of $\qty{25}{kV}$. Then they fly $\qty{0.30}{m}$ to the screen. The part of the field of the Earth at a right angle to their path is $\qty{30}{\mu T}$. (a) Find the speed of the electrons. (b) Find the radius of the circle that the field of the Earth gives them. (c) By how much does the spot on the screen move? Use $y \approx L^2/(2r)$ for a short arc of length $L$ on a circle of radius $r$. (d) Why did the makers put a shield of iron round the tube, and why did the picture shift when the set was turned to face another direction?
:::

## Charges in a magnetic field

::: exercise exr:mag-fine-beam {level=2 kind=derivation}
In a fine-beam tube, electrons start at rest, move through the potential difference $V$, and then move on a circle of radius $r$ in a uniform field $B$ at a right angle to their velocity. A trace of gas makes the circle glow. (a) Show that $e/m_\mathrm{e} = 2V/(B^2r^2)$. (b) A student uses $V = \qty{200}{V}$ and $B = \qty{0.80}{mT}$ and measures the diameter of the circle as $\qty{12.0}{cm}$. Find $e/m_\mathrm{e}$ from these data. (c) By what percentage does the result differ from the value of the constants? Which measurement is most likely to be the cause?
:::

::: exercise exr:mag-alpha-proton {level=2 kind=computation}
An alpha particle (charge $2e$, mass $4.00$ times the mass of a proton) and a proton move in the same uniform field, at a right angle to it. (a) Find the ratio of their cyclotron frequencies. (b) They have the same kinetic energy. Find the ratio of the radii of their circles. (c) They have the same speed instead. Find the ratio of the radii.
:::

::: exercise exr:mag-helix-pitch {level=2 kind=computation}
An electron moves with the speed $\qty{3.0e6}{m/s}$ at the angle $60^\circ$ to a uniform field of $\qty{0.50}{mT}$. Find (a) the radius of its helix, (b) the time for one turn, and (c) the pitch of the helix.
:::

::: exercise exr:mag-carbon {level=2 kind=computation}
A mass spectrometer like the one of @fig:mag-mass-spectrometer has a velocity selector with $E = \qty{4.0e4}{V/m}$ and $B = \qty{0.40}{T}$, and the same field $B = \qty{0.40}{T}$ in the region of the half circles. Ions of carbon-12 ($\qty{12.000}{u}$) and of carbon-14 ($\qty{14.003}{u}$), each with the charge $+e$, go through. (a) What speed does the selector pass? (b) How far from the slit does each kind of ion land? (c) How far apart are the two spots?
:::

::: exercise exr:mag-medical-cyclotron {level=2 kind=context}
Hospitals make the isotope fluorine-18 for scans by positron emission tomography with small cyclotrons. One such machine gives protons $\qty{18}{MeV}$ in a field of $\qty{1.9}{T}$. (a) Find the cyclotron frequency. (b) Find the radius of the last half circle. (c) The voltage across each gap reaches $\qty{40}{kV}$, and a proton crosses two gaps in each turn. About how many turns does it make? (d) At $\qty{18}{MeV}$ the proton has a fifth of the speed of light. By the theory of relativity (Volume R1), its period then grows by about 2 %. What does the machine have to do so that the protons stay in step with the voltage?
:::

::: exercise exr:mag-boris {level=3 kind=computation}
Write a short program, in Go, Python or any language, that follows a charge in uniform fields $\mathbf{E}$ and $\mathbf{B}$ by the Boris method. In each step of time $\Delta t$: give the velocity half the electric kick, $\mathbf{v}^- = \mathbf{v} + (q/m)\mathbf{E}\,\Delta t/2$; turn $\mathbf{v}^-$ about $\mathbf{B}$ with $\mathbf{t} = (q/m)\mathbf{B}\,\Delta t/2$, $\mathbf{s} = 2\mathbf{t}/(1 + t^2)$, $\mathbf{v}' = \mathbf{v}^- + \mathbf{v}^-\times\mathbf{t}$, $\mathbf{v}^+ = \mathbf{v}^- + \mathbf{v}'\times\mathbf{s}$; give the second half kick, $\mathbf{v} = \mathbf{v}^+ + (q/m)\mathbf{E}\,\Delta t/2$; and move, $\mathbf{x} = \mathbf{x} + \mathbf{v}\,\Delta t$. Use units with $q/m = 1$, $E = 1$ and $B = 1$. (a) With $\mathbf{E} = 0$, start the charge with the speed 1 at a right angle to $\mathbf{B}$. Show that its speed stays 1 to the precision of the computer, even with a large step such as $\Delta t = 0.5$. Find the radius of its circle for $\Delta t = 0.5$ and for $\Delta t = 0.01$, and compare with 1. (b) With $\mathbf{E}$ along $y$ and $\mathbf{B}$ along $z$, start the charge at rest. Plot its path for two periods and compare with @fig:mag-crossed-fields. (c) Measure the mean speed along $x$ and the height of the arches. Compare with $E/B$ and with $2mE/(qB^2)$. (d) Change the sign of $q$ and find the direction of the drift.
:::

## The force on a current

::: exercise exr:mag-rails {level=2 kind=computation}
A metal rod of mass $\qty{50}{g}$ lies across two horizontal rails $\qty{20}{cm}$ apart, at a right angle to them, as in @fig:mag-exr-rails. A battery drives a current of $\qty{5.0}{A}$ through the rails and the rod. A field of $\qty{0.30}{T}$ points straight down, into the page of the figure. (a) Find the size and the direction of the force on the rod. (b) Find its acceleration if the rails have no friction. (c) The coefficient of friction between the rod and the rails is $0.40$. Does the rod move? If it does, find its acceleration.
:::

::: figure fig:mag-exr-rails {fig=e1-07-exr-rails width=0.75}
The rails of @exr:mag-rails seen from above. The current flows from the battery along the upper rail, through the rod toward the bottom of the page, and back along the lower rail. The field points into the page.
:::

::: exercise exr:mag-float-wire {level=2 kind=estimation}
Can the field of the Earth hold up a copper wire? Take a horizontal wire of diameter $\qty{1.0}{mm}$ at a right angle to a horizontal field of $\qty{50}{\mu T}$. Copper has the density $\qty{8960}{kg/m^3}$. (a) Find the weight of one metre of the wire. (b) Find the current for which the magnetic force on one metre is equal to this weight. (c) Is this possible? A copper wire of this size gets hot at some tens of amperes.
:::

::: exercise exr:mag-half-circle {level=3 kind=derivation}
A wire is bent into a half circle of radius $R$ in the plane $(x, y)$, from $(R, 0)$ round through $(0, R)$ to $(-R, 0)$. It carries the current $I$ in this sense, in a uniform field $\mathbf{B} = B\hat{\mathbf{z}}$. (a) Write $\mathrm{d}\boldsymbol{\ell}$ at the angle $\phi$ in components and find $\mathrm{d}\mathbf{F} = I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B}$. (b) Integrate from $\phi = 0$ to $\phi = \pi$ and show that the force is $2IRB$ in the direction $+\hat{\mathbf{y}}$. (c) Compare with @eq:mag-curved-wire. (d) A straight wire from $(-R, 0)$ back to $(R, 0)$ closes the loop. Find the force on it and the net force on the loop.
:::

::: exercise exr:mag-voice-coil {level=2 kind=context}
You design a voice coil for a speaker of a car. The cone needs a peak force of $\qty{5.0}{N}$. The gap of the magnet has $B = \qty{1.2}{T}$ and the coil has the radius $\qty{1.9}{cm}$. The amplifier gives at most $\qty{2.0}{A}$. (a) What length of wire must be in the field? (b) How many turns does the coil need? (c) More turns give a larger force for the same current. Name one reason not to use many more turns.
:::

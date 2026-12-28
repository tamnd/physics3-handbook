---
title: The cross section
---

Nobody can aim one alpha particle at one nucleus with a chosen impact parameter. The nucleus is $10^{-14}$ m across, and a beam is many millions of times wider. What one can do is send a wide beam at a thin foil and count how many particles come out at each angle. The impact parameters are then spread at random, and the count at an angle measures how much of the beam is sent there. This section turns @eq:orb-coulomb-angle into a prediction of that count.

## A beam, a target and a counter

Let a wide beam carry $j$ particles per unit time through each unit of area across it, and let it fall on one centre. The particles that pass through the ring between $b$ and $b + \mathrm{d}b$ round the axis cross the area $2\pi b\,\mathrm{d}b$. By @eq:orb-deflection all of them are turned through the same angle, between $\Theta$ and $\Theta + \mathrm{d}\Theta$. They leave in a thin cone round the axis, which fills the solid angle (math3:N2) $\mathrm{d}\Omega = 2\pi\sin\Theta\,\mathrm{d}\Theta$ (@fig:orb-beam-ring).

::: figure fig:orb-beam-ring {fig=m3-05-beam-ring width=0.9}
The particles that pass through a ring of radius $b$ and width $\mathrm{d}b$ round the axis are all turned through the angle $\Theta$, and leave in a cone of solid angle $\mathrm{d}\Omega = 2\pi\sin\Theta\,\mathrm{d}\Theta$. The area of the ring is the cross section $\mathrm{d}\sigma$ for that cone.
:::

The **classical cross section** $\mathrm{d}\sigma$ for a set of directions is the area across the beam whose particles are sent into those directions. For the cone it is the area of the ring, $\mathrm{d}\sigma = 2\pi b\,|\mathrm{d}b|$. Divide by the solid angle:

$$ \frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{b}{\sin\Theta}\left|\frac{\mathrm{d}b}{\mathrm{d}\Theta}\right| . $$ {#eq:orb-dsigma}

This is the differential cross section. The sign of $\mathrm{d}b/\mathrm{d}\Theta$ does not matter, since an area is positive. The total cross section $\sigma$ is the integral of @eq:orb-dsigma over all directions, the area of the beam that is turned at all.

A cross section turns into a count. A thin foil of thickness $t$ holds $n$ atoms per unit volume, so each unit of its area holds $nt$ centres. If the foil is thin enough that each particle passes close to at most one centre, a counter that sees the solid angle $\Delta\Omega$ at the angle $\Theta$ catches the fraction

$$ \frac{\Delta N}{N} = nt\,\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega}\,\Delta\Omega $$ {#eq:orb-count}

of the particles that hit the foil. The beam's own area and its strength drop out of a ratio of two counts.

## The hard sphere

For the hard sphere @eq:orb-hard-sphere gives $b = a\cos(\Theta/2)$ and $|\mathrm{d}b/\mathrm{d}\Theta| = (a/2)\sin(\Theta/2)$. With $\sin\Theta = 2\sin(\Theta/2)\cos(\Theta/2)$, @eq:orb-dsigma becomes

$$ \frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{a^2}{4} , \qquad \sigma = 4\pi\cdot\frac{a^2}{4} = \pi a^2 . $$ {#eq:orb-hard-sphere-sigma}

A hard sphere sends a beam equally into all directions, as many particles straight back as off to the side. Its total cross section is the area of its shadow, $\pi a^2$. This is the only case in this chapter where the cross section is the area of the target as the beam sees it.

::: example ex:orb-argon (Argon atoms as hard spheres)
*Problem.* Treat an argon atom as a hard sphere of radius \qty{0.18}{nm}. A beam of argon atoms crosses argon gas at \qty{273}{K} and one atmosphere, where there are \qty{2.69e25}{m^{-3}} atoms. The gas atoms are much slower than the beam, so treat them as at rest. Find the total cross section, the distance a beam atom goes on average before it is turned, and the share of the collisions that turn it back in the frame of the centre of mass.

*Solution.* Two spheres of radius \qty{0.18}{nm} touch when their centres are \qty{0.36}{nm} apart. So the relative motion is a point on a hard sphere of radius $a = \qty{0.36}{nm}$, and $\sigma = \pi a^2 = \qty{0.407}{nm^2}$. In a length $x$ of gas the beam meets $n\sigma x$ centres per unit of its area, so its mean free path is $1/(n\sigma) = 1/((\qty{2.69e25}{m^{-3}})(\qty{4.07e-19}{m^2})) = \qty{91}{nm}$. The cross section is the same in all directions, so half the collisions send the beam atom back, $\Theta > 90^\circ$.

*Check.* The mean free path is 27 times the mean distance between the gas atoms, \qty{3.3}{nm}, so a beam atom passes many of them before it hits one. The beam then thins as $e^{-n\sigma x}$, so after \qty{1}{\micro m} a share $e^{-11}$ of it is left untouched. In the lab the two atoms have equal masses, so the beam atom never goes back, as @sec:orb-lab-frame shows.
:::

## The Rutherford formula

For the push between two charges, @eq:orb-coulomb-angle gives $b = (d/2)\cot(\Theta/2)$ and $|\mathrm{d}b/\mathrm{d}\Theta| = (d/4)/\sin^2(\Theta/2)$. Then @eq:orb-dsigma gives the formula that Rutherford found in 1911 [@rutherford1911]:

$$ \frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \left(\frac{d}{4}\right)^2\frac{1}{\sin^4(\Theta/2)} = \left(\frac{k}{4E}\right)^2\frac{1}{\sin^4(\Theta/2)} . $$ {#eq:orb-rutherford}

It has three parts that a count can test. It grows as $k^2$, the square of the product of the charges, and it is the same for a push and for a pull. It falls as $1/E^2$. And at a fixed energy it falls as $1/\sin^4(\Theta/2)$, steeply at small angles and slowly at large ones. For the alpha particles of @ex:orb-closest on gold, $(d/4)^2 = \qty{0.568}{b}$, where one barn is \qty{1e-28}{m^2}. The formula gives \qty{9840}{b/sr} at $10^\circ$, \qty{2.27}{b/sr} at $90^\circ$ and \qty{0.65}{b/sr} at $150^\circ$, a fall by a factor of $15\,000$ (@fig:orb-cross-section).

The share turned beyond an angle $\Theta_0$ needs no integral over directions. All the particles with $b < b(\Theta_0)$ are turned further, and they fill a disc:

$$ \sigma(\Theta > \Theta_0) = \pi b(\Theta_0)^2 = \pi\left(\frac{d}{2}\right)^2\cot^2\frac{\Theta_0}{2} . $$ {#eq:orb-sigma-beyond}

::: example ex:orb-foil (The share turned back by a gold foil)
*Problem.* The alpha particles of @ex:orb-closest fall on a gold foil \qty{0.40}{\micro m} thick. Gold has \qty{5.90e28}{m^{-3}} atoms. What share of the alpha particles is turned through more than $90^\circ$?

*Solution.* By @eq:orb-sigma-beyond with $\cot 45^\circ = 1$, $\sigma(\Theta > 90^\circ) = \pi(\qty{15.07}{fm})^2 = \qty{714}{fm^2} = \qty{7.14}{b}$. The foil holds $nt = (\qty{5.90e28}{m^{-3}})(\qty{4.0e-7}{m}) = \qty{2.36e22}{m^{-2}}$ nuclei per unit area. The share is $nt\sigma = (\qty{2.36e22}{m^{-2}})(\qty{7.14e-28}{m^2}) = 1.68\times10^{-5}$, one alpha in $59\,000$.

*Check.* The nuclei cover a share $1.68\times10^{-5}$ of the foil with discs of \qty{7.14}{b}, so two discs hardly ever overlap, and one nucleus does the turning, as @eq:orb-count assumes. The share grows in proportion to the thickness. Geiger and Marsden's one in eight thousand in 1909 came from a thick sheet of platinum, where the alphas were turned back at all depths [@geiger1909].
:::

## A total that has no limit

Now let $\Theta_0$ go to zero in @eq:orb-sigma-beyond. The cotangent grows without limit, and so does $\sigma$. Every particle of the beam, however far out it passes, is turned a little, by about $d/b$. So the total cross section of the push between two charges has no limit. This holds for any force that reaches to every distance. Only a force with an edge, such as the hard sphere, gives a finite total in classical mechanics.

In matter the nucleus is not bare. Its electrons surround it, and far out the atom has no charge. A simple model cuts the push off at a screening radius $a_\mathrm{s}$:

$$ U = \frac{k}{r}\,e^{-r/a_\mathrm{s}} . $$ {#eq:orb-screened}

For gold a common choice is $a_\mathrm{s} = \qty{0.011}{nm}$, about 360 times $d$. @eq:orb-deflection gives the angle for this force, and @eq:orb-dsigma its cross section, by a computer (@fig:orb-cross-section). Above $10^\circ$ the two cross sections agree to half a percent, since those alphas pass far inside the electrons. At $1^\circ$ the screened one is ten percent lower, and below $0.1^\circ$ it falls far below. The share turned beyond $0.01^\circ$ is 36 times smaller with the screening.

::: figure fig:orb-cross-section {fig=m3-05-cross-section width=1}
Cross sections of \qty{7.7}{MeV} alpha particles on gold. (a) The differential cross section against the angle, both on logarithmic scales: the Rutherford formula @eq:orb-rutherford (solid) and the screened push @eq:orb-screened with $a_\mathrm{s} = \qty{0.011}{nm}$ (dashed), computed from @eq:orb-deflection. (b) The cross section for an angle larger than $\Theta_0$. The screened curve still has no limit as $\Theta_0 \to 0$, but it grows far more slowly.
:::

The screened total still has no limit, though. The exponential in @eq:orb-screened is never exactly zero, so every particle is still turned by some tiny angle. A counter cannot see angles below some smallest one, and a measured total is always the cross section beyond that angle. Quantum mechanics changes this: there, a force whose potential energy falls off faster than $1/r^2$ has a finite total cross section.

::: check chk:orb-cross-section
1. Show that $\sigma(\Theta > \Theta_0) = \pi a^2\cos^2(\Theta_0/2)$ for a hard sphere, and that it is $\pi a^2$ for $\Theta_0 = 0$.
2. By what factor does the Rutherford cross section at $90^\circ$ change if the energy of the alpha particles is halved? If the foil is changed from gold to silver, $Z = 47$, at the same energy?
3. Use @eq:orb-rutherford to find the ratio of the counts at $30^\circ$ and at $150^\circ$.
4. Why does a counter at small angles see the electrons that screen the nucleus, while a counter at large angles does not?
:::

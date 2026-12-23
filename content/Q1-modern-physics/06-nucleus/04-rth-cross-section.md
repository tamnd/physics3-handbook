---
title: The cross section
---

Section 3 links the angle to the impact parameter, but no one can aim an alpha particle at a nucleus. An impact parameter of $\qty{15}{fm}$ is ten thousand times smaller than an atom. A beam falls on the foil at random, with every impact parameter. What a counter measures is the share of particles that arrive at a given angle. This section turns the orbit into that share. The tool is the cross section, an area that each nucleus offers to the beam.

## Beam, target and count

One orbit gives one angle, but an experiment counts many particles at many impact parameters. A beam of $N_\mathrm{in}$ particles falls on a foil of thickness $t$ with $n$ nuclei per unit volume. Seen from the beam, the foil holds $nt$ nuclei per unit area. A particle is turned through more than $\theta$ when it passes a nucleus closer than $b(\theta)$ of @eq:rth-impact. So each nucleus offers a small disc of area $\pi b^2$ to the beam. A particle that falls into a disc is turned through more than $\theta$; a particle that misses every disc is not. The share of the foil covered by discs is $nt\pi b^2$, so

$$
\frac{N(>\theta)}{N_\mathrm{in}} = nt\,\sigma(>\theta), \qquad \sigma(>\theta) = \pi b(\theta)^2.
$$ {#eq:rth-count}

This holds when the discs do not overlap and a particle meets at most one of them, that is when $nt\sigma \ll 1$.

The area $\sigma$ is the **cross section** for the process: the area that one target offers to the beam. It is defined by the count, as the number of events per target divided by the number of beam particles per unit area. In @eq:rth-count it is the area of a disc, but the definition does not need a disc. Cross sections of nuclei are of the order of $\qty{1e-28}{m^2}$, a unit called the barn, $\qty{1}{b} = \qty{1e-28}{m^2} = \qty{100}{fm^2}$.

With @eq:rth-impact the cross section for a turn through more than $\theta$ is

$$
\sigma(>\theta) = \pi\left(\frac{d}{2}\right)^2\cot^2\frac{\theta}{2}.
$$ {#eq:rth-sigma-beyond}

::: example ex:rth-fraction-90 (The share turned back by a gold foil)
Alpha particles of $\qty{7.7}{MeV}$ fall on a gold foil $\qty{0.4}{\micro m}$ thick. What share of them is turned through more than $90°$?

By @eq:rth-sigma-beyond with $\cot 45° = 1$, $\sigma(>90°) = \pi(d/2)^2 = \qty{685.7}{fm^2}$, or $\qty{6.857}{b}$. With @eq:rth-number-density, $nt = \qty{5.907e28}{m^{-3}} \times \qty{4e-7}{m} = \qty{2.363e22}{m^{-2}}$. So @eq:rth-count gives $nt\sigma = \qty{2.363e22}{m^{-2}} \times \qty{6.857e-28}{m^2} = 1.62 \times 10^{-5}$, one particle in 61 700. For alpha particles of $\qty{5.0}{MeV}$ the share is $(7.7/5.0)^2 = 2.37$ times larger, one in 26 000. Rutherford's account of the experiments of 1909 gives about one in 20 000 for a foil of this thickness [@rutherford1911]. Their alpha particles came from several sources and were slowed by the window and the foil, so their energies were lower and spread out.
:::

## The ring and the cone

The count beyond an angle is not what a counter sees. A screen at the angle $\theta$ catches the particles turned through angles between $\theta$ and $\theta + \mathrm{d}\theta$. Which impact parameters send a particle there?

The particles with impact parameters between $b$ and $b + \mathrm{d}b$ fall through a thin ring of area $\mathrm{d}\sigma = 2\pi b\,|\mathrm{d}b|$ around the nucleus, @fig:rth-ring-cone. They leave between $\theta$ and $\theta + \mathrm{d}\theta$, on a thin cone around the axis of the beam. The size of a cone of directions is measured by its [[solid-angle]]: the area that it cuts out of a sphere of unit radius. The band between $\theta$ and $\theta + \mathrm{d}\theta$ on the unit sphere has the radius $\sin\theta$ and the width $\mathrm{d}\theta$, so

$$
\mathrm{d}\Omega = 2\pi\sin\theta\,\mathrm{d}\theta.
$$ {#eq:rth-solid-angle}

::: figure fig:rth-ring-cone {fig=q1-06-ring-cone width=1 alt="A scheme in perspective. On the left a thin ring, drawn as an ellipse with two edges, lies in a plane across a horizontal axis. Its inner radius is marked b and its width d b. Lines from the ring go to the right towards a dot on the axis. A thin line joins the dot to its label, nucleus, below it. From the nucleus a thin cone opens to the right around the axis. Its half angle is marked theta and its width d theta. Where the cone meets a sphere drawn around the nucleus it cuts a thin band, labelled d Omega."}
The ring and the cone. Particles that cross the ring between $b$ and $b + \mathrm{d}b$ leave between the angles $\theta$ and $\theta + \mathrm{d}\theta$. On a sphere around the nucleus they cross a band of solid angle $\mathrm{d}\Omega = 2\pi\sin\theta\,\mathrm{d}\theta$. A smaller $b$ gives a larger $\theta$.
:::

The ratio of the two is the cross section per unit solid angle, the **differential cross section**:

$$
\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{b}{\sin\theta}\left|\frac{\mathrm{d}b}{\mathrm{d}\theta}\right|.
$$ {#eq:rth-dsdo-general}

It holds for any central force for which each angle comes from one impact parameter. Its unit is an area per steradian, often barns per steradian. A counter of area $A$ at the distance $r$ from the foil, at the angle $\theta$, sees the solid angle $\Delta\Omega = A/r^2$. By the argument of @eq:rth-count it counts

$$
\Delta N = N_\mathrm{in}\,nt\,\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega}\,\Delta\Omega
$$ {#eq:rth-detector}

particles, if the counter is small and the foil is thin.

## The Rutherford formula

Now put the orbit of Section 3 into @eq:rth-dsdo-general.

::: derivation der:rth-rutherford (The Rutherford formula)
From @eq:rth-impact, the derivative of $\cot x$ is $-1/\sin^2x$, so
$$
\frac{\mathrm{d}b}{\mathrm{d}\theta} = -\frac{d}{4}\,\frac{1}{\sin^2(\theta/2)}.
$$
With $\sin\theta = 2\sin(\theta/2)\cos(\theta/2)$,
$$
\frac{b}{\sin\theta} = \frac{d}{2}\,\frac{\cos(\theta/2)}{\sin(\theta/2)}\,\frac{1}{2\sin(\theta/2)\cos(\theta/2)} = \frac{d}{4}\,\frac{1}{\sin^2(\theta/2)}.
$$
The product of the two is @eq:rth-rutherford.
:::

::: theorem thm:rth-rutherford (The Rutherford formula) {lean="none: the algebra of der:rth-rutherford is a target of the Lean list of Q1 that is not written yet"}
Particles of charge $ze$ and kinetic energy $K$ are scattered by a nucleus of charge $Ze$ at rest. If both are point charges and the Coulomb force is the only force, the differential cross section is
$$
\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \left(\frac{d}{4}\right)^2\frac{1}{\sin^4(\theta/2)} = \left(\frac{zZe^2}{16\pi\varepsilon_0K}\right)^2\frac{1}{\sin^4(\theta/2)}.
$$ {#eq:rth-rutherford}
:::

This is the law of **Rutherford scattering**, the scattering of charged particles by the Coulomb force with no other force. It makes three predictions that an experiment can test. The count grows as the square of the charge of the nucleus, so gold scatters $(79/13)^2 = 37$ times as much as aluminium per nucleus. It falls as the square of the energy. And it falls with the angle as $1/\sin^4(\theta/2)$, @fig:rth-cross-section. For alpha particles of $\qty{7.7}{MeV}$ on gold, $(d/4)^2 = \qty{0.5457}{b}$. The differential cross section falls from 9457 b/sr at $10°$ to 2.18 b/sr at $90°$ and 0.546 b/sr at $180°$. That is a factor of 17 000 between $10°$ and $180°$. Section 5 tests all three predictions with the counts of 1913.

::: figure fig:rth-cross-section {fig=q1-06-cross-section width=1 interactive=rutherford-curve alt="A plot of the differential cross section in barns per steradian on a logarithmic scale, from 0.1 to 100 000, against the angle theta from 0 to 180 degrees. A curve falls steeply from the top of the plot near 5.5 degrees, through about 9500 at 10 degrees, 120 at 30 degrees and 2.2 at 90 degrees, and flattens to about 0.55 at 180 degrees. Dots on the curve mark 10, 30 and 90 degrees."}
The Rutherford formula for alpha particles of $\qty{7.7}{MeV}$ on gold, @eq:rth-rutherford, on a logarithmic scale. Most particles are turned through small angles. The curve flattens towards $180°$, where it is $(d/4)^2 = \qty{0.546}{b/sr}$.
:::

::: example ex:rth-ratio (Counts at 30° and at 120°)
A counter of the same area at the same distance from a gold foil counts at $30°$ and at $120°$. What ratio of counts does @eq:rth-rutherford predict?

By @eq:rth-detector, the counts are in the ratio of the differential cross sections. Everything except the angle cancels:
$$
\frac{\Delta N(30°)}{\Delta N(120°)} = \frac{\sin^4 60°}{\sin^4 15°} = \frac{0.5625}{0.004487} = 125.4.
$$
The ratio does not depend on the energy, on the charge or on the thickness of the foil. So it tests only the shape of the law, and Section 5 compares it with the counts of Geiger and Marsden.
:::

## Small angles and the electrons

What is the total cross section, for a turn through any angle at all? Let $\theta$ go to zero in @eq:rth-sigma-beyond. Then $\cot(\theta/2)$ grows without bound, and so does $\sigma(>\theta)$. A point charge turns every particle that passes it, however far away, so its total cross section is infinite. This holds for every force that falls as $1/r^2$.

In a real atom the electrons screen the nucleus. A particle that passes outside the atom, $b > R$, sees a neutral atom and is not turned. So the formula holds only for $b$ well below $R$. By @eq:rth-impact, $b = R$ gives the angle $\theta \approx d/R$, which is $0.0106°$ for alpha particles of $\qty{7.7}{MeV}$ on gold. Below this angle the formula fails. The total cross section of the screened atom is then about $\pi R^2$, the area of the atom.

The foil sets a second limit. @eq:rth-count needs $nt\sigma(>\theta) \ll 1$, so that a particle is turned by at most one nucleus. For Rutherford's gold foil, $nt\sigma(>\theta)$ reaches 1 at $\theta = 0.46°$. Below about half a degree every particle is turned by many nuclei, and the small turns add as in Section 1. So the cone of $0.87°$ that Geiger measured is mostly a cone of many small Coulomb turns by nuclei, not by Thomson spheres. Above a few degrees a particle meets at most one strong push, and @eq:rth-rutherford holds.

A last condition concerns the waves of matter. Chapter 11 shows that a particle has a wavelength $h/p$, which is $\qty{5.2}{fm}$ for an alpha particle of $\qty{7.7}{MeV}$. This is six times smaller than $d$, so the orbit is well defined. For the Coulomb force between point charges, quantum mechanics gives the same formula, @eq:rth-rutherford. This is one reason why Rutherford's classical sum worked.

So @eq:rth-rutherford rests on six conditions. The charges are points, and the Coulomb force is the only force. The nucleus is at rest, or the centre-of-mass frame is used. The speed is small, the angle is above the screening angle, and the foil is thin.

::: check chk:rth-cross-section
1. Show that the unit of @eq:rth-rutherford is an area per steradian. Why is the steradian not written in the formula?
2. You double the kinetic energy of the alpha particles. By what factor does the count at $90°$ change? By what factor does the share beyond $90°$ change?
3. Why must a foil for this experiment be thin?
:::

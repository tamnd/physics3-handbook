---
title: Neutron stars and pulsars
---

In the summer of 1967 Jocelyn Bell, a student at Cambridge, was running a new radio telescope that she had helped to build. It wrote its signal as a pen line on a roll of paper, metres of it every day, and she read every metre by eye. In one place, among the noise, she found a small mark that she called "a bit of scruff" [@bell1977]. It came back at the same place among the stars, night after night. On 28 November 1967 a faster recorder showed what it was: a row of sharp pulses, 1.337 seconds apart. Their period, 1.33730113 seconds, stayed the same to the eighth decimal place [@hewish1968]. What in the sky can tick so steadily?

The answer is the object that the collapse of @sec:die-supernovae leaves behind. This section asks how dense such an object is and how fast it can turn. Then it follows the Crab pulsar as it slows down, and ends with two pulsars in orbit around each other.

## A star made of neutrons

The neutron was found in 1932. Two years later Walter Baade and Fritz Zwicky made a bold guess. They proposed that in a supernova an ordinary star turns into a **neutron star**, a ball of neutrons packed as tightly as they can be [@baade1934]. They also coined the word supernova. For thirty years nobody could test the idea. A ball some twenty kilometres across, with no fusion inside, is far too faint to see at the distance of the stars.

Squeezing a star to this size gives a density beyond anything on the Earth. For a ball of mass $M$ and radius $R$, the mean density is the mass over the volume,
$$
\rho = \frac{3M}{4\pi R^3}.
$$ {#eq:die-sphere-density}
The radius enters as its cube. Halve the radius of a star, and its density grows eight times.

::: example ex:die-ns-density (The density of a neutron star)
A neutron star has a mass of $1.4\,M_\odot$ and a radius of $\qty{10}{km}$. Find its mean density, and the mass of a teaspoon of it, $\qty{5}{cm^3}$.

$M = 1.4 \times \qty{1.989e30}{kg} = \qty{2.78e30}{kg}$, and
$$
\rho = \frac{3 \times \qty{2.78e30}{kg}}{4\pi \times (\qty{1e4}{m})^3} = \qty{6.6e17}{kg/m^3}.
$$
A teaspoon holds $\qty{6.6e17}{kg/m^3} \times \qty{5e-6}{m^3} = \qty{3.3e12}{kg}$, about three billion tonnes. That is 250 million times the density of Sirius B (@ex:die-sirius-b-density), and three times the density of an atomic nucleus.
:::

@fig:die-density-ladder puts these densities on one scale. Each step up from water to the Sun, to a white dwarf and to a neutron star is a squeeze. The last step makes the whole star a single giant nucleus.

::: figure fig:die-density-ladder {fig=a1-09-density-ladder width=0.5}
The mean density of matter, from water to a neutron star, on a log scale in kilograms per cubic metre. The marks are water, the Sun as a whole [@prsa2016], the centre of the Sun [@vinyoles2017], Sirius B [@bond2017], an atomic nucleus [@krane1988] and a neutron star of $1.4\,M_\odot$ and $\qty{12}{km}$. A gap of 140 million times lies between the white dwarf and the nucleus.
:::

## The first pulsar

The source of Jocelyn Bell's pulses was named CP 1919, and sources of this kind came to be called **pulsars**. Hewish, Bell and their colleagues reported the first in February 1968 [@hewish1968]. They thought the pulses might come from the vibrations of a white dwarf or a neutron star. @fig:die-first-pulsar redraws the record of November 1967.

::: figure fig:die-first-pulsar {fig=a1-09-first-pulsar width=1}
A sketch of the pulses of CP 1919, now PSR B1919+21, after the record of 28 November 1967 in @hewish1968. Each pulse lasts a small part of the period of 1.337 seconds. The pulses vary in height, but their times keep step.
:::

In late 1968 pulses were found from the Crab Nebula [@staelin1968], and their period was soon measured, only $\qty{33}{ms}$ [@richards1969]. That ruled out white dwarfs. Something that turns or vibrates thirty times a second must be small, and a white dwarf cannot turn that fast without flying apart. @ex:die-breakup puts numbers on it.

::: example ex:die-breakup (The fastest a star can turn)
A star of mass $M$ and radius $R$ turns with period $P$. At its equator, gravity must supply the centripetal force (@eq:centripetal-force), or the surface flies off. Find the shortest period for Sirius B ($M = 1.018\,M_\odot$, $R = \qty{5.63e6}{m}$) and for a neutron star of $1.4\,M_\odot$ and $\qty{10}{km}$.

A piece of mass $m$ at the equator moves at $v = 2\pi R / P$. Gravity holds it if $G M m / R^2 \geq m v^2 / R$, that is if $P \geq 2\pi \sqrt{R^3 / (G M)}$.

For Sirius B, $GM = \qty{6.674e-11}{N.m^2/kg^2} \times \qty{2.024e30}{kg} = \qty{1.351e20}{m^3/s^2}$, and
$$
P \geq 2\pi \sqrt{\frac{(\qty{5.63e6}{m})^3}{\qty{1.351e20}{m^3/s^2}}} = \qty{7.2}{s}.
$$
For the neutron star, $GM = \qty{1.86e20}{m^3/s^2}$, and $P \geq 2\pi \sqrt{(\qty{1e4}{m})^3 / \qty{1.86e20}{m^3/s^2}} = \qty{0.46}{ms}$.

A white dwarf cannot turn faster than about once in seven seconds, far slower than thirty times a second. A neutron star could turn more than two thousand times a second. The fastest pulsar known turns 716 times a second [@hessels2006].
:::

Thomas Gold argued in 1968 that pulsars are turning neutron stars [@gold1968]. He predicted that a pulsar loses energy, so its period must slowly grow. Within months the period of the Crab pulsar was seen to grow by about 36 nanoseconds a day [@richards1969]. A vibrating star would keep its period. Gold's picture is the one we still use.

## The lighthouse

A neutron star has a strong magnetic field, squeezed with the star in its collapse. From $P$ and $\dot P$ the field of the Crab pulsar comes out near $\qty{4e8}{T}$ [@lorimer2004]. The field at the surface of the Earth is about $\qty{5e-5}{T}$, nearly $10^{13}$ times weaker. Fast particles stream out along the magnetic poles and send out two narrow beams of radio waves. The magnetic axis is tilted from the axis of turning. So the beams sweep around the sky, like the beam of a lighthouse (@fig:die-lighthouse). Each time a beam crosses the Earth, we see a pulse. The light does not switch on and off; we see it only when it points at us.

::: figure fig:die-lighthouse {fig=a1-09-lighthouse width=1 interactive=die-lighthouse}
The lighthouse model of a pulsar. (a) The neutron star turns about its axis, and two beams leave along its magnetic axis, which is tilted. (b) Each time a beam sweeps across the Earth, a pulse arrives. If the beams miss the Earth, we see no pulses at all. In the moving version you set the period, the tilt and the direction of the Earth, and watch the pulse train change; the width of the beams follows @rankin1993.
:::

So we see only the pulsars whose beams sweep across the Earth. More than three thousand are known [@manchester2005]. @fig:die-ppdot shows them by their period and by how fast the period grows.

::: figure fig:die-ppdot {fig=a1-09-ppdot width=0.8}
Known pulsars by their period $P$ and the rate $\dot P$ at which it grows, both on log scales, for the 2898 pulsars of the ATNF catalogue with a measured $\dot P$ [@manchester2005]. The dashed lines mark characteristic ages of $10^3$ to $10^9$ years. Most pulsars lie in a cloud with periods near one second, like CP 1919. The Crab is young, fast and slows quickly. The millisecond pulsars at the lower left turn fastest and slow least; most are in binaries.
:::

## The Crab slows down

Gold's idea can be tested with numbers. A turning body of moment of inertia $I$ has the kinetic energy $\tfrac12 I \omega^2$ (@eq:rotational-kinetic-energy). With $\omega = 2\pi / P$ this is
$$
E_\mathrm{rot} = \frac{2\pi^2 I}{P^2}.
$$ {#eq:die-rotational-energy}
The period grows at the rate $\dot P = \mathrm{d}P / \mathrm{d}t$, a pure number: seconds gained for each second of time. Differentiate $E_\mathrm{rot}$ with respect to time. The star loses energy at the rate
$$
\dot E = -\frac{\mathrm{d}E_\mathrm{rot}}{\mathrm{d}t} = \frac{4\pi^2 I \dot P}{P^3}.
$$ {#eq:die-spin-down-power}
This is the spin-down power of the pulsar.

::: example ex:die-crab-power (The power of the Crab pulsar)
The Crab pulsar has $P = \qty{33.7}{ms}$ and $\dot P = 4.2 \times 10^{-13}$. Take $I = \qty{1e38}{kg.m^2}$, as in @lab:crab-pulsar. Find its energy of rotation and its spin-down power.

$$
E_\mathrm{rot} = \frac{2\pi^2 \times \qty{1e38}{kg.m^2}}{(\qty{0.0337}{s})^2} = \qty{1.7e42}{J},
$$
$$
\dot E = \frac{4\pi^2 \times \qty{1e38}{kg.m^2} \times 4.2 \times 10^{-13}}{(\qty{0.0337}{s})^3} = \qty{4.3e31}{W}.
$$
The pulsar loses about $10^5$ times the light of the Sun. M1 found the same power from the frequency of the turn.
:::

The light of the whole Crab Nebula is about $\qty{1.3e31}{W}$ [@hester2008], about 30 percent of this power. So the pulsar can keep the nebula shining. Its wind of fast particles lights the gas and pushes it outward, which is why the nebula grows faster than it did at first (@ex:die-crab-age).

The record of the period also tells the age of a pulsar. For a turning magnet the period grows so that $P \dot P$ stays about constant [@lorimer2004]. Then $\mathrm{d}(P^2)/\mathrm{d}t = 2 P \dot P$ is constant, and $P^2$ grows in step with time. If the pulsar was born turning much faster than today, its age is $t = P^2 / (2 P \dot P)$, or
$$
\tau_\mathrm{c} = \frac{P}{2 \dot P}.
$$ {#eq:die-characteristic-age}
This is the characteristic age. It is also the time that the pulsar would need to lose all its energy of rotation at today's rate, $E_\mathrm{rot} / \dot E$. @sec:die-crab-lab finds $\dot P$ of the Crab from four decades of timing and tests this age against the 972 years since 1054.

## Two pulsars in orbit

In 2003 a pulsar with a period of $\qty{22.7}{ms}$ was found in an orbit of only 2.4 hours around another neutron star [@burgay2003]. A year later the companion was seen to pulse too, with a period of $\qty{2.8}{s}$ [@lyne2004]. It is the only known pair of pulsars, the double pulsar PSR J0737-3039.

Each pulsar is a clock in fast motion in strong gravity. Its pulses arrive a little early or late as it moves around the orbit, so the orbit can be measured to a few metres. The orbit shrinks by about 7 millimetres a day [@kramer2021]. The two stars lose energy to gravitational waves, ripples of space that @sec:die-black-holes meets again. Einstein's general relativity predicts how fast such an orbit must shrink, and the measured rate agrees with it to about one part in ten thousand [@kramer2021]. In about 85 million years the two stars will collide [@burgay2003]. Such collisions make some of the heavy elements of @sec:die-supernovae.

::: check chk:die-neutron-stars
1. By @eq:die-sphere-density, how many times denser does a star become if its radius shrinks from $\qty{6000}{km}$ to $\qty{12}{km}$ at the same mass?
2. Why did the period of 33 milliseconds of the Crab pulsar rule out a white dwarf?
3. What would have told Gold's picture apart from a vibrating star?
4. In the lighthouse model, why do we not see every pulsar in the galaxy?
5. A pulsar has $P = \qty{1}{s}$ and $\dot P = 1 \times 10^{-15}$. Find its characteristic age in years.
:::

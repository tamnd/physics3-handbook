---
title: The wobble
---

A planet is too faint to see beside its star, but it cannot hide its pull. Jupiter seen from $\qty{10}{pc}$ would be a billion times fainter than the Sun, and only half a second of arc from it. Yet Jupiter swings the Sun around a small circle every 12 years. That swing shows up in the spectrum of the star, and it found the first planet of a star like the Sun.

## The star moves too

A planet that orbits a star other than the Sun is an **exoplanet**. The planet does not circle a star that stands still. Star and planet both circle their centre of mass, the barycentre, as the two stars of a binary do in Chapter 8. By @eq:hrd-orbit-ratio their distances from the barycentre go inversely as their masses. If the planet of mass $m$ orbits at the distance $a$ from a star of mass $M$, the star circles at
$$ a_\star = \frac{m}{M + m}\, a . $$ {#eq:exo-barycentre}
For Jupiter, $m/M$ is about 1/1000, and $a = \qty{5.20}{au}$. The Sun circles at $\qty{7.42e8}{m}$ from the barycentre, a little more than its own radius (@fig:exo-barycentre). The centre of mass of the Solar System lies a little outside the surface of the Sun. The star covers its small circle in the same period $P$ as the planet covers its large one.

::: figure fig:exo-barycentre {fig=a1-13-barycentre width=0.8}
The Sun and Jupiter circle their centre of mass (cross) in 11.86 years. The arrows give their velocities at one moment, opposite to each other. Left: the orbit of Jupiter, with the Sun's circle too small to see. Right: the Sun's circle, magnified, which lies a little outside its surface.
:::

The star moves on its circle at the speed $v_\star = 2\pi a_\star/P$. We see only the part of that speed along the line of sight, by the Doppler shift of @eq:spc-radial-velocity. Let $i$ be the inclination between the plane of the orbit and the plane of the sky. Then $i = \qty{90}{°}$ means an orbit seen edge on. For a circular orbit the radial velocity of the star swings as a sine,
$$ v_\mathrm{r}(t) = \gamma + K \sin \frac{2\pi (t - t_0)}{P} , \qquad K = \frac{2\pi a_\star \sin i}{P} , $$ {#eq:exo-velocity-curve}
where $\gamma$ is the velocity of the barycentre and $t_0$ is a moment when the star crosses $\gamma$ on its way out. The half swing $K$ is the *semi-amplitude*. Finding planets from such a swing in the spectrum of the star is the **radial-velocity method**. @fig:exo-velocity-curve lets you set the planet and the orbit, and watch the curve change.

::: figure fig:exo-velocity-curve {fig=a1-13-velocity-curve width=1 interactive=exo-wobble}
The radial velocity of a star with one planet on a circular orbit, over two periods. The curve swings by $\pm K$ about the velocity $\gamma$ of the barycentre, and repeats after the period $P$. In the moving figure the reader sets the mass and the orbit of the planet.
:::

## The semi-amplitude

From the curve we read $P$ and $K$, and we want the mass of the planet. Kepler's third law, @eq:kep-mass, gives the size of the orbit from the period, $a^3 = G(M + m)P^2/(4\pi^2)$. Put $a$ into @eq:exo-barycentre, and $a_\star$ into $K$:
$$ K = \left( \frac{2\pi G}{P} \right)^{1/3} \frac{m \sin i}{(M + m)^{2/3}} . $$ {#eq:exo-k}
A heavier planet gives a larger swing, and so does a shorter period. That is why planets close to their star are the easiest to find by this method.

::: example ex:exo-sun-k (The Sun's own wobble)
Find the semi-amplitude of the Sun's swing seen edge on, from Jupiter by itself and from the Earth by itself.

Jupiter has $m = \qty{1.898e27}{kg}$ at $a = \qty{5.204}{au} = \qty{7.785e11}{m}$, and $P = \qty{11.86}{yr} = \qty{3.743e8}{s}$. With $M = \qty{1.989e30}{kg}$, @eq:exo-barycentre gives
$$ a_\star = \frac{\qty{1.898e27}{kg}}{\qty{1.991e30}{kg}} \times \qty{7.785e11}{m} = \qty{7.42e8}{m} , \qquad K = \frac{2\pi \times \qty{7.42e8}{m}}{\qty{3.743e8}{s}} = \qty{12.5}{m/s} . $$
The Earth has $m = \qty{5.972e24}{kg}$ at $\qty{1.496e11}{m}$, so $a_\star = \qty{4.49e5}{m}$. Over one year, $\qty{3.156e7}{s}$, that gives $K = \qty{0.089}{m/s}$. Jupiter moves the Sun at the pace of a fast bicycle, the Earth at the pace of an ant.
:::

## The minimum mass

The swing gives $m \sin i$, not $m$. A planet on an orbit seen almost face on moves its star across the sky, not toward us, and gives almost no shift. For a planet much lighter than its star, $M + m \approx M$, and @eq:exo-k gives
$$ m \sin i = K \left( \frac{P}{2\pi G} \right)^{1/3} M^{2/3} . $$ {#eq:exo-min-mass}
The mass of the star comes from its spectral class and its place in the HR diagram of Chapter 8. Since $\sin i \le 1$, the true mass is at least $m \sin i$, which is called the **minimum mass**.

How far above the minimum is the true mass? For orbits turned at random in space, the chance that $i$ is less than an angle $i_0$ is $1 - \cos i_0$. Half of all orbits have $i > \qty{60}{°}$, so $\sin i > 0.87$, and their true mass is within 15 percent of the minimum. Only $1 - \cos \qty{30}{°} = 13$ percent have $\sin i < 0.5$, with a true mass more than twice the minimum. @fig:exo-inclination draws this. A transit, @sec:exo-transits, settles $i$ for the few planets that show one.

::: figure fig:exo-inclination {fig=a1-13-inclination width=0.8}
Left: an orbit seen at the inclination $i$. Only the part $v_\star \sin i$ of the star's speed lies along the line of sight. Right: the share of randomly turned orbits for which the true mass exceeds the minimum mass by a given factor.
:::

## 51 Pegasi b

The first hint of a planet from the wobble came in 1988. Bruce Campbell, Gordon Walker and Stephenson Yang saw a slow swing in the star $\gamma$ Cephei, but they could not be sure of it [@campbell1988]. The planet was confirmed only in 2003. In 1995 Michel Mayor and Didier Queloz, in Geneva, found a swing of $\qty{59}{m/s}$ in the star 51 Pegasi, with a period of only 4.23 days [@mayor1995]. Within weeks, Geoffrey Marcy and Paul Butler saw the same swing from California [@marcy1997]. Mayor and Queloz shared the Nobel Prize in Physics for it in 2019. @fig:exo-51peg shows a later record of the same star, with the sine of @eq:exo-velocity-curve.

::: figure fig:exo-51peg {fig=a1-13-51peg width=1}
The radial velocity of 51 Pegasi against the phase of the orbit, with the fitted sine of $K = \qty{56}{m/s}$ and $P = \qty{4.2308}{d}$. Each point carries its error bar. The spectrograph used three detectors in turn, and the fit gives each its own zero. Data: Lick Observatory, 1995 to 2011 [@fischer2014].
:::

::: example ex:exo-51peg (The minimum mass of 51 Pegasi b)
51 Pegasi has the mass $M = 1.11\,M_\odot = \qty{2.21e30}{kg}$ [@butler2006]. Its planet gives $K = \qty{56}{m/s}$ with $P = \qty{4.23}{d} = \qty{3.655e5}{s}$. Find the minimum mass of the planet and the radius of its orbit.

By @eq:exo-min-mass,
$$ m \sin i = \qty{56}{m/s} \times \left( \frac{\qty{3.655e5}{s}}{2\pi \times \qty{6.674e-11}{N.m^2/kg^2}} \right)^{1/3} \times (\qty{2.21e30}{kg})^{2/3} = \qty{9.08e26}{kg} . $$
That is $0.48$ of the mass of Jupiter, or 152 Earth masses. By @eq:hrd-third-law the orbit has $a = (1.11 \times (4.23/365.25)^2)^{1/3}\ \mathrm{au} = \qty{0.053}{au}$. That is seven times closer to its star than Mercury is to the Sun. At that distance the planet must be heated to more than $\qty{1000}{K}$.
:::

Nobody had expected such a world. A giant planet of the mass of Jupiter, on an orbit of a few days, is a **hot Jupiter**. In the Solar System the giants lie far out, beyond $\qty{5}{au}$. The models of how planets form put the giants there, where ice can freeze. So hot Jupiters most likely formed far out and moved inward later. Later in this chapter we ask how common they are.

## A metre per second

How small a shift can a spectrograph measure? A speed of $\qty{1}{m/s}$ shifts a line by $1/c = 3.3 \times 10^{-9}$ of its wavelength. At $\qty{550}{nm}$ that is $\qty{1.8e-6}{nm}$. The spectrograph HARPS, which began work in Chile in 2003, has a pixel of about $\qty{800}{m/s}$ [@mayor2003]. It reaches $\qty{1}{m/s}$ by two tricks. It keeps the instrument in a vacuum at a steady temperature, and it averages the shifts of thousands of lines. Its successor ESPRESSO aims at $\qty{0.1}{m/s}$ [@pepe2021].

@fig:exo-sun-wobble sets the Sun's swing against these limits. Jupiter's $\qty{12.5}{m/s}$ stands far above them. The Earth's $\qty{0.09}{m/s}$ lies below even ESPRESSO's aim. The star itself is a worse limit than the instrument. Its surface boils, and its spots turn with it, and both move the lines by about $\qty{1}{m/s}$. An Earth around a star like the Sun is still beyond the radial velocity method.

::: figure fig:exo-sun-wobble {fig=a1-13-sun-wobble width=1}
The radial velocity of the Sun seen edge on over 24 years. Top: from Jupiter only. Bottom: from the Earth only, and the same swing drawn 10 times larger. The dashed lines mark $\pm\qty{1}{m/s}$, near the best precision of HARPS, and $\pm\qty{0.1}{m/s}$, the aim of ESPRESSO.
:::

::: check chk:exo-wobble
1. A star of one solar mass has a planet of 10 Earth masses at $\qty{1}{au}$. Find $K$ for an orbit seen edge on, by scaling from the Earth's $\qty{0.089}{m/s}$.
2. Two planets of the same mass orbit the same star with periods of 4 days and 400 days. Find the ratio of their semi-amplitudes.
3. A planet has $m \sin i = 2$ Jupiter masses. Its orbit lies at $i = \qty{30}{°}$. Find its true mass.
4. Why can a radial velocity of $\qty{1}{m/s}$ be measured, when one pixel of the spectrograph is about $\qty{800}{m/s}$?
:::

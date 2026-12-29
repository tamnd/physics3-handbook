---
title: Exercises
---

## Proper acceleration and the hyperbola

::: exercise exr:eqv-ring-electron {level=1 kind=computation}
An electron of \qty{3.0}{GeV} of total energy circles a storage ring of radius \qty{100}{m}. Take its rest energy as \qty{0.511}{MeV}. (a) Find $\gamma$. (b) Find its acceleration in the laboratory, with $v = c$ to the digits needed. (c) Find its proper acceleration.
:::

::: exercise exr:eqv-linac {level=2 kind=computation}
In a linear accelerator an electric field of \qty{20}{MV/m} along the beam pushes electrons forward. (a) The field along a boost is the same in both frames (@sec:emr-transform). Find the proper acceleration of an electron. (b) Find its acceleration in the laboratory when $\gamma = 1000$. (c) By how much does its speed grow in \qty{1}{m} of the accelerator at that $\gamma$? Use $dv = a\,dt$ with $dt = \qty{1}{m}/c$.
:::

::: exercise exr:eqv-simultaneity {level=2 kind=derivation}
A rocket has the world line $X = (c^2/g)\cosh\phi$, $ct = (c^2/g)\sinh\phi$, with $\phi = g\tau/c$, as in @eq:lrt-rocket. (a) Show that its speed at $\tau$ is $c\,ct/X$. (b) The events that the rocket counts as simultaneous with $\tau$ lie on the space axis of its frame of that moment. This axis is a line through its event that rises by $\beta$ in $ct$ for each unit of $X$ (@eq:std-axes). Show that this line passes through the event $X = 0$, $t = 0$. (c) Show that the rocket is at the distance $c^2/g$ from that event in its own frame at $\tau$.
:::

::: exercise exr:eqv-andromeda {level=2 kind=computation}
A rocket flies to the galaxy of Andromeda, 2.5 million light years away. It keeps the proper acceleration $g$ for the first half of the distance and slows down at $g$ for the second half. Use $c/g = 0.9684$ year and $c^2/g = 0.9684$ light year. (a) Find $\gamma$ at the middle. (b) How long does the trip last by the clock of the crew? (c) How long does it last on the Earth?
:::

::: exercise exr:eqv-late-message {level=2 kind=computation}
The rocket of @fig:eqv-hyperbola keeps $g$. The Earth sends a radio message at the time $t_e$ after the start, with $t_e < c/g$. (a) Show that the message reaches the rocket at the Earth time $t = t_e(2c/g - t_e)/(2(c/g - t_e))$. (b) Find that time, and the time of the crew, for $t_e = 0.5$ year and for $t_e = 0.9$ year. (c) What happens as $t_e$ nears $c/g$?
:::

## Clocks and light

::: exercise exr:eqv-rocket-laser {level=1 kind=computation}
A rocket keeps the proper acceleration $g$. A laser on its floor sends light of \qty{5.0e14}{Hz} to a detector \qty{100}{m} above it. (a) What frequency does the detector measure? (b) A clock at the top and a clock on the floor start together. By how much do they differ after a year of the floor clock?
:::

::: exercise exr:eqv-tower-down {level=1 kind=computation}
In the second run of Pound and Rebka the source was at the top of the tower, \qty{22.5}{m} above the absorber. (a) Is the frequency at the absorber higher or lower than at the source, and by what fraction? (b) Must the source move toward the absorber or away from it to undo the shift, and at what speed?
:::

::: exercise exr:eqv-sun {level=2 kind=computation}
Light leaves the surface of the Sun and reaches a telescope far away. Take $GM_\odot = \qty{1.327e20}{m^3/s^2}$ and the radius \qty{6.957e8}{m}, and leave out the gravity of the Earth. (a) Use @eq:eqv-potential with the Sun in place of the Earth to find the fractional shift of frequency. (b) What speed away from us would give the same shift by @eq:dop-series? (c) By how much does a line of iron at \qty{525.0}{nm} move?
:::

::: exercise exr:eqv-long-rocket {level=3 kind=derivation}
A long rocket keeps its length by its own rulers. Its points have world lines $X^2 - c^2t^2 = X_0^2$, each with its own $X_0$, round the same event $X = 0$, $t = 0$. (a) Use @eq:eqv-hyperbola to show that the point with $X_0$ has the proper acceleration $c^2/X_0$. (b) Each line through that event with the slope $\beta$ is a line of simultaneity of the rocket (@exr:eqv-simultaneity). Show that the time of the clock at $X_0$ between the lines with rapidities $\phi_1$ and $\phi_2$ is $X_0(\phi_2 - \phi_1)/c$. (c) Let the floor have the proper acceleration $g$ and the top be $h$ higher. Show that the top clock runs fast by the factor $1 + gh/c^2$ exactly. (d) Find the proper acceleration of the top of a rocket \qty{100}{m} tall whose floor keeps $g$.
:::

## Clocks in orbit

::: exercise exr:eqv-geostationary {level=1 kind=computation}
A geostationary satellite circles at \qty{42164}{km} from the centre of the Earth. With the data of @ex:eqv-gps-sum, find (a) the gain of its clock in a day from its height, (b) the loss from its speed, and (c) the net gain.
:::

::: exercise exr:eqv-orbit-far {level=2 kind=derivation}
(a) Show from @eq:eqv-orbit that a clock in a circular orbit keeps the rate of the ground at $r = 3R/2$. (b) Compare the clock of a satellite in a circular orbit of radius $r$ with a clock at rest far from the Earth. Show that the satellite clock runs slow by $3GM_E/(2rc^2)$. (c) Find this fraction for GPS, and check that (b) and @eq:eqv-potential give @eq:eqv-orbit.
:::

::: exercise exr:eqv-thrown-clock {level=3 kind=derivation}
A clock is thrown straight up at \qty{10}{m/s} and caught at the same height when it comes back. Leave out the air. (a) Use @eq:eqv-clock-rate and @eq:pst-gamma-small to show that, against a clock that stays at the height of the throw, the thrown clock gains $\frac{1}{c^2}\int_0^T \left( gh - \tfrac{1}{2}v^2 \right) dt$ over the flight time $T$. (b) Show that the integral gives the gain $u^3/(3gc^2)$ for the throw at the speed $u$, and find it. (c) The thrown clock falls freely. Which clock is the inertial one, by the equivalence principle? Compare with the twins of Chapter 6.
:::

## Light and curved spacetime

::: exercise exr:eqv-earth-light {level=1 kind=computation}
A ray of light grazes the surface of the Earth. Take $GM_E = \qty{3.986e14}{m^3/s^2}$ and $R = \qty{6371}{km}$. (a) Find its bend by @eq:eqv-sun-half. (b) What bend does general relativity give?
:::

::: exercise exr:eqv-jupiter {level=2 kind=computation}
Take $GM = \qty{1.26687e17}{m^3/s^2}$ for Jupiter and its radius \qty{71492}{km}. (a) Find the bend of a ray that grazes Jupiter, by @eq:eqv-sun-half. (b) Find the bend of general relativity, in milliarcseconds. (c) At what distance from the centre of the Sun is the bend of general relativity by the Sun the same? Give it in solar radii, with the data of @ex:eqv-sun-light.
:::

::: exercise exr:eqv-ball-pair {level=2 kind=computation}
Two small balls hang side by side, \qty{1.00}{m} apart, and are let go together. They fall \qty{20.0}{m}. Take $g = \qty{9.81}{m/s^2}$ and $R = \qty{6371}{km}$ for the distance from the centre of the Earth, and leave out the air. (a) Each ball falls straight toward the centre of the Earth. By similar triangles, find how much closer the balls are at the end. (b) The pull on each ball has a small part toward the other ball. Find the acceleration of one ball toward the other, and from it and the time of the fall find the same change of the gap. (c) Show that the two ways agree for any height of fall that is small against $R$.
:::

::: exercise exr:eqv-corpuscle {level=3 kind=derivation}
A particle of mass $m$ moves past the Sun by Newton's mechanics. Far from the Sun it moves at $c$, along a line that passes the centre of the Sun at the distance $b$. (a) Its path stays nearly straight, at the speed $c$. Find the sideways momentum that the pull of the Sun gives it, as an integral over the time. Do the integral, and show that the bend is $2GM/(c^2 b)$, the same as @eq:eqv-sun-half. (b) Does the bend depend on $m$? (c) By energy, find the speed of the particle at the point nearest the Sun, for a ray that grazes it. Is the speed $c$ along the path a good approximation?
:::

## The lab

::: exercise exr:eqv-fall-time {level=1 kind=computation}
In @lab:eqv-fall the phone falls from \qty{0.80}{m}. (a) Find the time of the fall, leaving out the air. (b) How many readings at 200 a second fall within it? (c) With $k = \qty{0.0375}{m^{-1}}$ as in @sec:eqv-free-fall-lab, what does the phone read at the end of the fall?
:::

::: exercise exr:eqv-toss {level=2 kind=computation}
In the last step of @lab:eqv-fall the phone is tossed up by \qty{20}{cm} and caught at the height where it left the hand. (a) How long is it in the air? (b) At what speed does it leave the hand? What does it read then, with $k = \qty{0.0375}{m^{-1}}$? (c) On the way up the phone moves up and slows down, yet it reads nearly zero. Explain why, and tell which way the small reading points on the way up and on the way down.
:::

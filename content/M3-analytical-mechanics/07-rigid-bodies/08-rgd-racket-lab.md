---
title: "Lab: the tossed phone"
---

The opening asked you to toss a phone over a bed. Its gyroscope can record the whole flight. The free app phyphox [@staacks2018] reads the sensor in its experiment "Gyroscope (Rotation Rate)", which shows the three parts of the angular velocity in \unit{rad/s} [@phyphox-gyroscope]. This lab records tosses about each axis. It then tests @eq:rgd-growth and the time of the flip against Euler's equations, started from the measured spin.

## The axes of the sensor

phyphox gives the parts in the axes of the phone [@phyphox-sensors]. The axis $x$ points to the right across the screen, $y$ up along the long side, and $z$ out of the screen. For a phone shaped like ours, $y$ is axis 1, $x$ is axis 2 and $z$ is axis 3. The order $(y, x, z)$ is left-handed, so Euler's equations need one sign changed. Use $\omega_1 = \omega_y$, $\omega_2 = \omega_x$ and $\omega_3 = -\omega_z$.

The sensor need not sit at the centre of mass. @sec:rgd-angular-velocity showed that $\boldsymbol\omega$ is the same for every point of a rigid body, so the gyroscope reads it anywhere in the phone. The moments come from the box of @eq:tns-box, with the mass and the sides of your phone.

## What a phone can record

Three limits decide what you can see. The first is the flight. A phone that rises \qty{0.5}{m} above your hand flies for $2\sqrt{2h/g} = \qty{0.64}{s}$, and a rise of \qty{0.8}{m} gives only \qty{0.81}{s}. The second is the flip. At \qty{10}{rad/s} the opening toss first flips after \qty{0.94}{s}, and then every \qty{1.61}{s}. That is longer than any flight over a bed, so a slow toss shows no flip at all.

The cure is to spin faster. By @eq:rgd-flip-time the time to a flip scales as $1/\Omega$. At \qty{25}{rad/s}, four turns a second, $\lambda = \qty{19.4}{s^-1}$. With a wobble of five percent about each of the other axes, the first flip comes \qty{0.29}{s} after the release. The next one would come \qty{0.48}{s} later.

The third limit is the sensor. Many phone gyroscopes read up to $2000^\circ$ a second, \qty{34.9}{rad/s}, and clip anything faster to a flat top. During a flip the spin swings from axis 2 into the plane of axes 1 and 3, with $0.99\,\Omega$ about axis 1 and $0.79\,\Omega$ about axis 3. So $\lvert\omega_y\rvert$ comes close to $\Omega$. So keep $\Omega$ below about \qty{30}{rad/s}. The window of the lab is a spin of 20 to \qty{30}{rad/s} with a rise of about half a metre (@fig:rgd-window). That gives one flip in each flight, and sometimes a second.

::: figure fig:rgd-window {fig=m3-07-window width=0.8}
What a tossed phone can show. The curves give the time from the release to the first flip against the rate $\Omega$ about axis 2, for wobbles of 2, 5 and 10 percent about axes 1 and 3. The flat lines are the flights of a phone that rises 0.3, 0.5 and \qty{0.8}{m}. Above \qty{34.9}{rad/s} a gyroscope with a range of $2000^\circ$ a second clips the record.
:::

## Two tests

The first test is the time of the flip. Read $\boldsymbol\omega$ at the first sample after the release. Step @eq:rgd-euler forward from it with $\boldsymbol\tau = \mathbf{0}$, as for @fig:rgd-opening. The time at which the computed $\omega_2$ falls through zero should match the zero of $\omega_x$ in the record.

The second test is the growth rate. The wobble has a growing and a shrinking part, as @ex:rgd-opening-growth found. In the axes of the phone they are the two sums

$$ g_\pm = \omega_z \pm c\,\omega_y , \qquad c = \sqrt{\frac{I_1(I_2 - I_1)}{I_3(I_3 - I_2)}} , $$ {#eq:rgd-lab-parts}

with $c = 0.80$ for the phone of this chapter. Early in the flight one of them grows as $\mathrm{e}^{\lambda t}$ and the other shrinks as $\mathrm{e}^{-\lambda t}$. Which one grows depends on the sense of the spin. So a plot of $\ln\lvert g_\pm\rvert$ against $t$ gives two straight lines with the slopes $\pm\lambda$. In computed tosses at 20 to \qty{30}{rad/s}, a straight line fitted until $\lvert\omega_y\rvert$ reaches $\Omega/3$ gives $\lambda$ to within about one percent.

The product $g_+g_-$ is a check of its own. It is $\omega_z^2 - c^2\omega_y^2$, a multiple of the left side of @eq:rgd-separatrix. So it stays the same for the whole flight, flips and all.

::: lab lab:rgd-tossed-phone (The tossed phone) {kind=home kit=extras}
*Goal.* Record the free flight of a phone tossed about each of its three axes. Show that only the toss about the short edge flips. Measure the growth rate $\lambda$, and compare the time of the first flip with Euler's equations started from the measured spin.

*Kit.* A phone with a gyroscope and the app phyphox. A bed or a sofa with thick cushions. A ruler and a kitchen scale. A computer with a spreadsheet, or Python with numpy.

*Steps.*

1. Weigh your phone and measure its three sides. Find $I_1$, $I_2$ and $I_3$ from @eq:tns-box, then $c$ of @eq:rgd-lab-parts and $\lambda/\Omega$ of @eq:rgd-growth. Toss the phone in its case, or without it, and use the same mass and sides throughout.
2. Find the range of your gyroscope. Start "Gyroscope (Rotation Rate)", and twist the phone hard in your hand about $z$. If the record shows a flat top, note its value.
3. Kneel by the bed, with the phone in your hand about \qty{30}{cm} above it, screen up. Start the record. Toss the phone up by about \qty{50}{cm} with a flick about $x$, end over end, at about four turns a second. Let it land on the bed, then stop the record and export it.
4. Find the flight in the record. The throw ends where the rates stop rising, and the landing is a sharp jolt. In between, compute $2K = \sum I_i\omega_i^2$ and $L^2 = \sum I_i^2\omega_i^2$ at each sample. Both should stay flat to within a few percent. Read $\Omega = \omega_x$ at the release.
5. Find the time of the first zero of $\omega_x$ after the release. Step @eq:rgd-euler forward from the first sample of the flight, with the signs given at the start of this section, and compare the zeros.
6. Plot $\ln\lvert g_+\rvert$ and $\ln\lvert g_-\rvert$ against $t$, from the release until $\lvert\omega_y\rvert$ reaches $\Omega/3$. Fit a straight line to each, and compare the slopes with $\lambda$ of step 1.
7. Make five good tosses at different rates between 15 and \qty{30}{rad/s}. Plot the time of the first flip against $1/\Omega$.
8. Toss the phone about $y$ along its long edge, and then flat about $z$, like a pizza. Find the period of the small parts across the spin, and compare it with @eq:rgd-wobble.

::: safety
Toss only over a bed or thick cushions, from low down, and no higher than about \qty{50}{cm}. Keep the space clear of people, pets, lamps and ceiling fans. A phone that misses the bed can break its screen on a hard floor. Use a case if you have one, or an old phone. Do not toss a phone on a charging cable.
:::
:::

## What to expect

::: figure fig:rgd-record {fig=m3-07-record width=1}
A toss of the phone at \qty{25}{rad/s} with five percent of wobble, computed as phyphox would record it, sampled every \qty{10}{ms} over a flight of \qty{0.64}{s}. (a) The three parts in the axes of the phone. The spin $\omega_x$ falls through zero at \qty{0.29}{s}, while $\omega_y$ swings to nearly $-\Omega$ and back. The grey bands lie beyond $2000^\circ$ a second. (b) The two sums of @eq:rgd-lab-parts. Their logarithms fall on lines of slope $\pm\lambda$ until the flip, and their product stays the same.
:::

Your record should look like @fig:rgd-record (a). If the toss was steady, the plateau of $\omega_x$ is followed by a fast swing through zero, and a burst of $\omega_y$ and $\omega_z$. The landing ends the record a few tenths of a second later. In panel (b) the two lines part from the start, with slopes of $\pm\qty{19.4}{s^-1}$ at this rate. The fit of step 6 should give $\lambda$ to within a few percent. A larger error usually comes from the moments.

The moments are the weak point. A real phone is not a uniform box. Its battery, camera and frame move the principal axes a little away from the edges, and change their moments. The flatness of $2K$ in step 4 tests them. For a computed toss at \qty{25}{rad/s}, an error of ten percent in $I_1$ makes $2K$ change by 2.3 percent over the flight. With the right moments it stays flat. If your $2K$ wanders by much more than the noise, change $I_1$ and $I_3$ a little until it stays flat. The best values are a measurement of your phone.

In step 7 the points should lie close to a straight line through zero. The start wobble differs from toss to toss, but @eq:rgd-flip-time depends on it only through a logarithm. In step 8 the small parts swing, and none of them grows. At \qty{25}{rad/s} the period is \qty{0.32}{s} about $y$ and \qty{0.26}{s} about $z$, so a flight shows two or three swings.

::: check chk:rgd-lab
1. Why does this lab ask for a spin of \qty{20}{rad/s} or more, when the opening toss was at \qty{10}{rad/s}?
2. Your record shows $\omega_y$ flat at \qty{34.9}{rad/s} for \qty{40}{ms} during the flip. What happened, and what do you change?
3. In a record both $2K$ and $L^2$ wander by five percent during the flight. Name two possible causes.
:::

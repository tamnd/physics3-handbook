---
title: Exercises
---

## The transformation

::: exercise exr:lrt-coordinates {level=1 kind=computation}
A frame $S'$ moves at $0.8c$ along the $x$ axis of $S$, and the origins meet at the time zero. An event has $x = \qty{600}{m}$ and $t = \qty{3.00}{\micro s}$ in $S$. (a) Find $x'$ and $t'$. (b) Check that $c^2t^2 - x^2$ has the same value in both frames.
:::

::: exercise exr:lrt-inverse {level=1 kind=derivation}
Solve the two lines of @eq:lrt-boost for $x$ and $t$. Show that the result is @eq:lrt-inverse.
:::

::: exercise exr:lrt-slow {level=2 kind=estimation}
An airliner flies at \qty{250}{m/s}. Let $S'$ be its frame, with the origins together at the time zero. An event happens at $t = 0$, \qty{5000}{km} ahead along the route. (a) Find the term $vx/c^2$ in its time $t'$. (b) The factor $\gamma$ changes $x'$ by about $x(\gamma - 1)$. Find it. (c) Which of the two could a clock good to a nanosecond detect?
:::

::: exercise exr:lrt-sideways-light {level=2 kind=derivation}
(a) Show from @eq:lrt-boost that light sent backward, along $x = -ct$, has $x' = -ct'$. (b) A flash at the origin at the time zero sends light along the $y$ axis of $S$, so $x = 0$ and $y = ct$. Find $x'$, $y'$ and $t'$ of its front. (c) Show that its speed in $S'$ is $c$, although it moves at a slant there.
:::

## Dilation, contraction and the lag

::: exercise exr:lrt-two-lamps {level=2 kind=computation}
Two lamps on the ground, \qty{900}{m} apart, flash at the same time by the clocks of the ground. A rocket moves at $0.6c$ along the line from the rear lamp to the front lamp (@fig:lrt-exr-lamps). (a) In the frame of the rocket, which lamp flashes first, and how much earlier? (b) How far apart are the two flashes in the frame of the rocket? (c) The lamps are only $900/1.25 = \qty{720}{m}$ apart in the frame of the rocket. Explain the difference from (b).
:::

::: figure fig:lrt-exr-lamps {fig=r1-04-exr-lamps width=0.8}
The two lamps of @exr:lrt-two-lamps. They stand \qty{900}{m} apart on the ground and flash at once by its clocks. A rocket moves from the rear lamp toward the front lamp at $0.6c$.
:::

::: exercise exr:lrt-rod-marks {level=3 kind=derivation}
A rod \qty{2.00}{m} long at rest in $S'$ lies from $x' = 0$ to $x' = \qty{2.00}{m}$, and $S'$ moves at $0.8c$ along $S$. At $t = 0$ in $S$ both ends of the rod make marks on a ruler at rest in $S$. (a) Where are the two marks on the ruler? (b) At what time $t'$ is the mark at the front end made? (c) In the frame of the rod the ruler moves backward at $0.8c$. Where is the front mark at $t' = 0$, when the rear mark is made? (d) Show that the two marks are \qty{0.72}{m} apart in the frame of the rod, and explain the number.
:::

::: exercise exr:lrt-rocket-flash {level=2 kind=computation}
A rocket passes the Earth at $0.6c$ and moves away. A lamp at its origin flashes once every \qty{1.00}{\micro s} of the rocket's clocks, starting at $t' = 0$ as it passes the Earth. (a) Use @eq:lrt-inverse to find $x$ and $t$ of the flash at $t' = \qty{1.00}{\micro s}$. (b) When does the light of that flash reach the Earth? (c) How often do the flashes reach the Earth? Compare with the factors of @eq:lrt-light-rays.
:::

## The matrix

::: exercise exr:lrt-matrix-numbers {level=1 kind=computation}
An event has $ct = \qty{5}{m}$ and $x = \qty{3}{m}$ in $S$. (a) Use $\Lambda(0.8)$ to find $ct'$ and $x'$ as fractions. (b) Check that $c^2t^2 - x^2$ is the same in both frames.
:::

::: exercise exr:lrt-boost-pair {level=2 kind=computation}
A frame $S'$ moves at $0.5c$ along $S$, and $S''$ moves at $0.8c$ along $S'$. (a) Find the speed of $S''$ along $S$ from @eq:lrt-two-boosts. (b) Find $\gamma$ for it from $\gamma_1\gamma_2(1 + \beta_1\beta_2)$, and check it against @eq:pst-gamma. (c) Show that the product of the two matrices is the same in either order.
:::

::: exercise exr:lrt-galilean-matrix {level=2 kind=derivation}
Write the Galilean transformation $x' = x - vt$, $t' = t$ as a matrix acting on the column $(ct, x)$. (a) Find its determinant and its inverse. (b) Find the product of two such matrices with $\beta_1$ and $\beta_2$, and the speed of the combined frame. (c) Apply the matrix to the light ray $(1, 1)$. Does the result lie on a light ray? What speed does light have in $S'$ by this rule?
:::

## Adding velocities

::: exercise exr:lrt-add-numbers {level=1 kind=computation}
A rocket moves at $0.9c$ along the $x$ axis of the Earth. It fires a probe at $0.5c$, measured in its own frame. Find the velocity of the probe for the Earth if the rocket fires it (a) forward, (b) backward. (c) What does the Galilean rule give in each case?
:::

::: exercise exr:lrt-closing {level=1 kind=computation}
Two rockets fly toward the Earth from opposite sides, each at $0.9c$ in the frame of the Earth. (a) How fast does one rocket move in the frame of the other? (b) At what rate does the distance between them shrink in the frame of the Earth? (c) Explain why the answer to (b) may exceed $c$.
:::

::: exercise exr:lrt-across-numbers {level=2 kind=computation}
A rocket moves at $0.8c$ along the $x$ axis of the Earth. In its own frame it fires a probe at $0.6c$ at a right angle to its motion. (a) Find the two components of the velocity of the probe for the Earth. (b) Find its speed, and the angle between its path and the $x$ axis. (c) Find the speed that the Galilean rule gives.
:::

::: exercise exr:lrt-light-any-angle {level=3 kind=derivation}
A pulse of light moves in $S'$ at the angle $\theta'$ to the $x'$ axis, so $u'_x = c\cos\theta'$ and $u'_y = c\sin\theta'$. (a) Use @eq:lrt-add-across to show that its speed in $S$ is $c$. (b) Show that its angle $\theta$ to the $x$ axis in $S$ obeys $\cos\theta = (\cos\theta' + \beta)/(1 + \beta\cos\theta')$. (c) At $\beta = 0.6$, light leaves at a right angle in $S'$. At what angle does it move in $S$?
:::

## Rapidity and the rocket

::: exercise exr:lrt-rapidity-numbers {level=1 kind=computation}
(a) Show that the rapidities of $0.6c$ and $0.8c$ are $\ln 2$ and $\ln 3$. (b) Add them, and find the speed of the combined boost from the sum. (c) Check the result with @eq:lrt-two-boosts.
:::

::: exercise exr:lrt-ten-boosts {level=2 kind=computation}
A frame moves at $0.1c$ along $S$, a second at $0.1c$ along the first, and so on, ten frames in all. (a) How fast does the tenth frame move along $S$? (b) How many such boosts are needed to pass $0.99c$? (c) What does the Galilean rule give for (a)?
:::

::: exercise exr:lrt-doppler-rapidity {level=2 kind=derivation}
(a) Show that $\gamma(1 + \beta) = e^\phi$ and $\gamma(1 - \beta) = e^{-\phi}$, with $\phi$ the rapidity of @eq:lrt-rapidity. (b) Apply two boosts in a row to the column $(1, -1)$ of @eq:lrt-light-rays. Show that the factors multiply, and derive @eq:lrt-rapidity-sum from this.
:::

::: exercise exr:lrt-rocket-trip {level=3 kind=computation}
A rocket flies to Proxima Centauri, 4.24 light years from the Earth. It keeps the proper acceleration $g = \qty{9.81}{m/s^2}$ for the first half of the distance, and turns round to slow down at $g$ for the second half. Use $c/g = 0.9684$ year and $c^2/g = 0.9684$ light year. (a) Find its top speed. (b) How long does the trip last by the clock of the crew? (c) How long does it last for the Earth?
:::

## Light in moving water

::: exercise exr:lrt-drag-second-order {level=3 kind=derivation}
(a) Keep the terms of the second order in $w/c$ in @der:lrt-drag. Show that $u = c/n + fw - fw^2/(nc)$ to that order, with $f = 1 - 1/n^2$. (b) Find the term of the second order for Fizeau's water at \qty{7.059}{m/s}, and compare it with $fw$.
:::

::: exercise exr:lrt-fizeau-air {level=2 kind=computation}
Before his test with water, Fizeau sent light through moving air at \qty{25}{m/s} and saw no shift [@fizeau1851]. Take $n = 1.00029$ for air. (a) Find the drag coefficient $f$. (b) For the full drag Fizeau worked out a double shift of 0.82 fringe in that test. What double shift does the factor of Fresnel give? (c) Could he see it, if he could read a tenth of a fringe?
:::

::: exercise exr:lrt-fizeau-wavelength {level=2 kind=computation}
Fizeau's paper gives the double shift of 0.92 fringe for the full drag, but no wavelength. (a) Use @eq:lrt-fizeau-shift with $f = 1$, $L = \qty{1.487}{m}$, $n = 1.333$ and $w = \qty{7.059}{m/s}$ to find the wavelength that gives 0.92 fringe. (b) What colour is it?
:::

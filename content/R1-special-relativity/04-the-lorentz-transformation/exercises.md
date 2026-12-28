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

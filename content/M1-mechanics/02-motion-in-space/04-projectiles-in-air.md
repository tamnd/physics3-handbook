---
title: Projectiles in air
---

Throw a table tennis ball at $\qty{20}{m/s}$ and 45°. The formula of @der:projectile-range says that it lands $\qty{40.8}{m}$ away, but it lands less than $\qty{10}{m}$ away. The air pushes on every body that moves through it, and for a light ball at this speed the push is larger than its weight. This section adds the air to the model of @sec:projectiles. We solve one law of the air exactly and solve a second law with a computer. Then we see what the air does to the shape of the path and to the best angle.

## A model of the air {#sec:drag-model}

Ride a bicycle fast on a day with no wind, and you feel the air push you back. The push is opposite to your velocity, and it grows with your speed. Chapter 3 calls such a push a force, and Chapter 4 studies the drag force in detail. Here we need only the acceleration that the air gives to the body. Two simple laws describe it well in two different ranges of size and speed.

::: model mod:air-drag (Linear and quadratic drag)
A body moves through still air with the velocity $\mathbf{v}$ and the speed $v$. Its acceleration is $\mathbf{g}$ plus a part from the air that points opposite to $\mathbf{v}$. The size of this part grows with the speed, in one of two ways:

$$ \mathbf{a} = \mathbf{g} - \frac{g}{v_t}\,\mathbf{v} \quad \text{(linear drag)}, \qquad \mathbf{a} = \mathbf{g} - \frac{g}{v_t^2}\,v\,\mathbf{v} \quad \text{(quadratic drag)}. $$ {#eq:drag-laws}

The constant $v_t$ is the terminal speed of the body (Chapter 4). A body that falls straight down at the speed $v_t$ has $\mathbf{a} = 0$, because the air cancels $\mathbf{g}$, and it keeps this speed.

[Linear drag]{.idx} holds for small bodies at low speed, such as a droplet of fog or a grain of pollen, where the air flows smoothly round the body. [Quadratic drag]{.idx} holds for a ball in air at the speeds of a game. Neither law includes the spin of the body or a wind.
:::

Chapter 4 finds the terminal speed of a ball of mass $m$ and diameter $d$ under quadratic drag. With the area $A = \pi d^2/4$ of its cross-section, the density $\rho_\text{air}$ of the air and the [drag coefficient]{.idx} $C_\mathrm{D}$,

$$ v_t = \sqrt{\frac{2mg}{C_\mathrm{D}\,\rho_\text{air}\,A}}. $$ {#eq:terminal-speed-ball}

For a smooth ball, $C_\mathrm{D}$ is near $0.5$ over a wide range of speeds, and it falls sharply above a critical speed [@achenbach1972]. The dimples of a golf ball move this fall to a lower speed, and a spinning ball also gets a push across its path [@bearman1976]. We use $C_\mathrm{D} = 0.5$ and $\rho_\text{air} = \qty{1.2}{kg/m^3}$ for all the balls of this section.

::: estimate est:when-air-matters (When does the air matter?)
Under quadratic drag the air gives a ball at the speed $v$ the acceleration $g\,(v/v_t)^2$, so the ratio of the air part to $g$ is $(v/v_t)^2$. When this ratio is small, the air changes the range by a fraction of about this size.

A glass marble $\qty{16}{mm}$ across has a mass near $\qty{5.4}{g}$. Then @eq:terminal-speed-ball gives $v_t \approx \qty{30}{m/s}$. At $\qty{2}{m/s}$, as in @lab:galileo-ramp, the ratio is $(2/30)^2 \approx 0.004$, and the vacuum model holds. A table tennis ball has $m = \qty{2.7}{g}$ and $d = \qty{40}{mm}$ [@ittf2022], so $v_t = \qty{8.4}{m/s}$. At $\qty{20}{m/s}$ the air part is $(20/8.4)^2 \approx 6$ times $g$ at the launch, and the vacuum model fails.

A football has a mass of $\qty{410}{g}$ to $\qty{450}{g}$ and a circumference of $\qty{68}{cm}$ to $\qty{70}{cm}$ [@ifab2026]. With $m = \qty{0.43}{kg}$ and $d = \qty{0.22}{m}$, @eq:terminal-speed-ball gives $v_t \approx \qty{19}{m/s}$. For the kick of @ex:football-range at $\qty{25}{m/s}$, the air part is $(25/19)^2 \approx 1.7$ times $g$ at the launch.
:::

## Linear drag: an exact solution {#sec:linear-drag}

Under linear drag the two components of @eq:drag-laws are $a_x = -(g/v_t)\,v_x$ and $a_y = -g - (g/v_t)\,v_y$. Each contains only its own component of the velocity, so the components still do not affect each other, as in @sec:independent-components. That is why we can solve this law exactly.

::: derivation der:linear-drag-path (The path under linear drag)
The body leaves the origin at $t = 0$ with the velocity components $v_{0x} = v_0\cos\theta$ and $v_{0y} = v_0\sin\theta$. The equation $\dot{v}_x = -(g/v_t)\,v_x$ says that $v_x$ changes at a rate proportional to itself. Its solution is $v_x = v_{0x}\,e^{-gt/v_t}$ (math3:N1, Chapter 17). For the vertical part, put $u = v_y + v_t$. Then $\dot{u} = \dot{v}_y = -g - (g/v_t)\,v_y = -(g/v_t)\,u$, so $u = (v_{0y} + v_t)\,e^{-gt/v_t}$. Integrate once more from $x = y = 0$:

$$ x(t) = \frac{v_{0x}v_t}{g}\left(1 - e^{-gt/v_t}\right), \qquad y(t) = \frac{v_t}{g}\left(v_{0y} + v_t\right)\left(1 - e^{-gt/v_t}\right) - v_t\,t. $$ {#eq:linear-drag-position}

The body cannot pass the vertical line $x = v_{0x}v_t/g$. At late times $v_x \to 0$ and $v_y \to -v_t$, so the body falls straight down at its terminal speed. The top of the path is where $v_y = 0$, at the time $t_\text{top} = (v_t/g)\ln(1 + v_{0y}/v_t)$. Since $\ln(1 + v_{0y}/v_t) < v_{0y}/v_t$, this time is less than the vacuum value $v_{0y}/g$.
:::

The path follows when you take $t$ from $x(t)$ and put it into $y(t)$:

$$ y = \frac{v_{0y} + v_t}{v_{0x}}\,x + \frac{v_t^2}{g}\ln\!\left(1 - \frac{g x}{v_{0x}v_t}\right). $$ {#eq:linear-drag-path}

In this form the parabola is hard to see. For weak drag, expand the logarithm as $\ln(1 - w) = -w - w^2/2 - w^3/3 - \dotsb$. The first two terms give the parabola @eq:projectile-path again. The third term adds $-g^2x^3/(3v_{0x}^3 v_t)$, which pulls the path down more and more as $x$ grows. If you put this term into the condition $y(R) = 0$, the range becomes

$$ R \approx \frac{v_0^2\sin 2\theta}{g}\left(1 - \frac{4 v_0\sin\theta}{3 v_t}\right). $$ {#eq:linear-drag-range}

For $v_0 = \qty{20}{m/s}$, $\theta = 45°$ and $v_t = \qty{100}{m/s}$, this gives $R \approx \qty{33.1}{m}$. The exact path gives $\qty{34.2}{m}$, and the next term in $v_0/v_t$ makes up the difference. @fig:linear-drag-paths shows the exact paths for stronger drag.

::: figure fig:linear-drag-paths {fig=m1-02-linear-drag-paths width=0.9}
Paths under linear drag at $\qty{20}{m/s}$ and 45°, for the terminal speeds $\qty{40}{m/s}$, $\qty{20}{m/s}$ and $\qty{10}{m/s}$, and in vacuum (dashed). The ranges are $\qty{27.2}{m}$, $\qty{20.0}{m}$ and $\qty{12.7}{m}$. Each path bends down toward its vertical line $x = v_{0x}v_t/g$, shown for $v_t = \qty{10}{m/s}$ and $\qty{20}{m/s}$.
:::

## Quadratic drag: a numerical solution {#sec:quadratic-drag}

Under quadratic drag the components of @eq:drag-laws are

$$ a_x = -\frac{g}{v_t^2}\,v\,v_x, \qquad a_y = -g - \frac{g}{v_t^2}\,v\,v_y, \qquad v = \sqrt{v_x^2 + v_y^2}. $$ {#eq:quadratic-drag-components}

Each component now contains the speed $v$, and $v$ contains both components. The horizontal motion depends on the vertical motion, and the result of @sec:independent-components fails. These equations have no solution in terms of the usual functions, so we solve them with a computer.

The state of the ball is the four numbers $(x, y, v_x, v_y)$, and @eq:quadratic-drag-components gives their rates of change. A numerical method moves the state forward in small time steps $\Delta t$. Our figures use the fourth-order [Runge-Kutta method]{.idx} with $\Delta t = \qty{1}{ms}$ (math3:N1, Chapter 13). A computer also gives numbers when the program is wrong, so we test it in two ways. With no drag, it gives the parabola of @eq:projectile-path to \qty{1e-6}{m}. When we halve the step, the range of the table tennis ball changes by only \qty{2e-7}{m}. @fig:quadratic-drag-paths shows the paths for three terminal speeds.

::: figure fig:quadratic-drag-paths {fig=m1-02-quadratic-drag-paths interactive=quadratic-drag-paths width=0.9}
Paths under quadratic drag at $\qty{20}{m/s}$ and 45°, and in vacuum (dashed). The terminal speeds are $\qty{32.4}{m/s}$ (a golf ball), $\qty{16}{m/s}$ and $\qty{8.4}{m/s}$ (a table tennis ball). A dot marks the top of each path. As the drag grows, the top moves to a larger fraction of the range, from 53 to 62 percent, and the fall becomes steeper.
:::

::: example ex:table-tennis-golf (A table tennis ball and a golf ball)
Two balls of almost the same size are thrown at $\qty{20}{m/s}$ and 45°. The table tennis ball has $m = \qty{2.7}{g}$ and $d = \qty{40}{mm}$ [@ittf2022]. The golf ball has $m = \qty{45.93}{g}$ and $d = \qty{42.67}{mm}$, the limits of the rules [@randa2019]. Find their terminal speeds and ranges.

For the table tennis ball the area is $A = \pi (\qty{0.040}{m})^2/4 = \qty{1.257e-3}{m^2}$, and @eq:terminal-speed-ball gives $v_t = \sqrt{2 \times \qty{0.0027}{kg} \times \const{g}/(0.5 \times \qty{1.2}{kg/m^3} \times \qty{1.257e-3}{m^2})} = \qty{8.38}{m/s}$. For the golf ball, $A = \pi (\qty{0.04267}{m})^2/4 = \qty{1.430e-3}{m^2}$ and $v_t = \sqrt{2 \times \qty{0.04593}{kg} \times \const{g}/(0.5 \times \qty{1.2}{kg/m^3} \times \qty{1.430e-3}{m^2})} = \qty{32.4}{m/s}$. The golf ball is 17 times heavier and has nearly the same area, so its terminal speed is about $\sqrt{17} \approx 4$ times larger.

The numerical solution gives a range of $\qty{9.59}{m}$ and a time of flight of $\qty{1.75}{s}$ for the table tennis ball. For the golf ball it gives $\qty{31.8}{m}$ and $\qty{2.69}{s}$. In vacuum, both would go $\qty{40.8}{m}$ in $\qty{2.88}{s}$. The table tennis ball loses 76 percent of the vacuum range, and the golf ball loses 22 percent.
:::

::: simulation sim:quadratic-drag (A ball in air, step by step) {sim=trajectory}
The program `sims/M1/trajectory` moves a ball through still air by the fourth-order Runge-Kutta method with $\Delta t = \qty{1}{ms}$, with no drag, with linear drag or with quadratic drag. It finds the top where $v_y$ changes sign, and the landing where $y$ changes sign, by a straight line inside that step. With no drag, the points of the flight lie on the parabola of @eq:projectile-path to $10^{-12}$ m. The straight line of the last step puts the landing point off by $8 \times 10^{-7}$ m, so the range of \qty{40.77}{m} and the whole path agree with the parabola to \qty{1e-6}{m}, as above. With linear drag the program agrees with the exact solution of @sec:linear-drag to $10^{-11}$ m. For the table tennis ball of @ex:table-tennis-golf it gives the range \qty{9.59}{m}, and a step of half the size changes the range by \qty{2e-7}{m}. A search over the launch angle gives the best angles of @sec:best-angle: 43.1° for the golf ball and 34.8° for the table tennis ball. Change the launch speed with the flag `-v0`, the angle with `-angle`, the drag coefficient with `-cd` and the step with `-dt`. Chapter 4 uses the same program for falling coffee filters.
:::

## The path is not symmetric {#sec:drag-asymmetry}

In vacuum the path is a parabola with a vertical axis, and the descent is the mirror image of the rise. In air this symmetry fails, as @fig:drag-asymmetry shows. The ball takes longer to come down than to go up, and its fall is steeper than its rise.

We show the first fact for a ball thrown straight up to the height $H$. Run the rise backward in time. It becomes a motion from rest at the top down to the ground. On the way up the air and gravity both point down, so the size of the acceleration is at least $g$. On the way down the air points up, so the size is at most $g$. From rest, a body with the larger acceleration covers $H$ in a shorter time. So the rise takes less time than the fall.

The second fact comes mainly from the horizontal motion. The air slows $v_x$ at all times, so on the way down the ball moves forward more slowly than on the way up. In @fig:drag-asymmetry the top of the path lies beyond the middle of the range, and the ball comes down at 71°, steeper than the 45° of the launch.

::: figure fig:drag-asymmetry {fig=m1-02-drag-asymmetry width=0.9}
The table tennis ball of @ex:table-tennis-golf, at intervals of $\qty{0.1}{s}$. It rises for $\qty{0.75}{s}$ and falls for $\qty{1.00}{s}$. The top is at $x = \qty{5.9}{m}$, which is 62 percent of the range. The dots are closest a little after the top, and they stay close together to the end, where the ball comes down at 71° below the horizontal at $\qty{7.0}{m/s}$, not far below $v_t$.
:::

## The best angle is less than 45° {#sec:best-angle}

In vacuum, 45° gives the largest range. In air a lower angle is better. A high path stays in the air for a long time, and during all this time the air takes away horizontal speed. A lower path spends less time in the air and keeps more of its horizontal speed.

For linear drag with $v_0 \ll v_t$, put @eq:linear-drag-range into the condition $\mathrm{d}R/\mathrm{d}\theta = 0$ and set $\theta = 45° + \delta$ with $\delta$ small. To first order, $\delta = -v_0/(3\sqrt{2}\,v_t)$ radians. So the best angle is

$$ \theta_\text{best} \approx 45° - 13.5° \times \frac{v_0}{v_t} \quad \text{(linear drag)}. $$ {#eq:best-angle-linear}

For quadratic drag the numerical solution gives @fig:best-angle-vs-drag. The best angle for the golf ball at $\qty{20}{m/s}$ is 43.1°, and for the table tennis ball it is 34.8°. A real golf ball also has backspin, which gives it a lift [@bearman1976] and changes the best angle again.

::: figure fig:best-angle-vs-drag {fig=m1-02-best-angle-vs-drag width=0.7}
The launch angle that gives the largest range, against $v_0/v_t$, for linear drag and for quadratic drag. The dotted line is @eq:best-angle-linear. The two marks are the golf ball and the table tennis ball of @ex:table-tennis-golf at $\qty{20}{m/s}$.
:::

::: pitfall
The air does not only shorten a path. It changes its shape. Do not scale the vacuum parabola down to fit a measured range, because the path in air is lower at the start of the fall and steeper at the end.
:::

::: check chk:projectiles-in-air
1. A ball has $v_t = \qty{40}{m/s}$. Under quadratic drag, what fraction of $g$ is the acceleration from the air at the speeds $\qty{4}{m/s}$ and $\qty{40}{m/s}$?
2. Under linear drag, how far can a body thrown at $\qty{10}{m/s}$ at 60° go horizontally, if $v_t = \qty{5}{m/s}$?
3. Why does the ball of @fig:drag-asymmetry fall for longer than it rises?
:::

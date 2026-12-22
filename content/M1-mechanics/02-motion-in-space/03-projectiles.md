---
title: Projectiles
---

When you throw a ball to a friend, you pick an angle and a speed that are about right, without a calculation. This section does the calculation. Near the ground, and while the air does not matter, the ball has the same acceleration at every point of its path: $\mathbf{g}$, straight down. With the vectors of @sec:vectors-for-motion and @sec:velocity-and-acceleration-vectors that is enough to find the path, the range and the height. At the end we test the result against numbers that Galileo wrote down near 1608, and you repeat his test with a marble.

## The model {#sec:projectile-model}

::: definition def:projectile-motion (Projectile motion)
**Projectile motion** is the motion of a body whose acceleration is the constant vector $\mathbf{g}$, of size $g$ and directed down. A body in projectile motion is a [projectile]{.idx}.
:::

A thrown ball is not exactly a projectile. The air pushes on it, the Earth turns under it, and $\mathbf{g}$ changes a little from place to place. The definition describes a model, and we must state where the model holds.

::: model mod:projectile (The projectile model and its limits)
The model makes four assumptions.

1. The body is a point. Its spin and its size do not change its path.
2. The size of $\mathbf{g}$ is constant. Over a rise of $h = \qty{10}{m}$, $g$ changes by the fraction $2h/R_\oplus \approx 3 \times 10^{-6}$, where $R_\oplus = \const{R_E_mean}$ is the radius of the Earth (Chapter 11).
3. The direction of $\mathbf{g}$ is constant. It points to the centre of the Earth, so it turns by 1° for each $\qty{111}{km}$ of horizontal travel.
4. The air does nothing. This holds when the speed is small next to the terminal speed of the body (@sec:projectiles-in-air). For a marble thrown at a few metres per second it holds to about 1 percent. For a table tennis ball it fails after a few metres.

The turning of the Earth adds an acceleration of at most $2\Omega v$, with $\Omega = \qty{7.3e-5}{rad/s}$. For a ball at $\qty{10}{m/s}$ this is $\qty{1.5e-3}{m/s^2}$, about $1.5 \times 10^{-4}$ of $g$ (Chapter 13). We ignore it.
:::

::: lean mod:projectile
Lean states this model as a structure. A projectile has the size $g > 0$ of the acceleration of gravity, a launch speed $v_0$, a launch angle $\theta$, a position $(x, y)$ and a velocity $(v_x, v_y)$. It starts at the origin with $v_x = v_0\cos\theta$ and $v_y = v_0\sin\theta$, and at each time $\dot v_x = 0$ and $\dot v_y = -g$. So the body is a point with no air, a constant $\mathbf{g}$ and no turn of the Earth. From these assumptions Lean derives $x(t)$, $y(t)$ and $v_y(t)$ of @eq:projectile-position and @eq:projectile-velocity.
:::

## The two components do not affect each other {#sec:independent-components}

We choose the axes so that gravity acts along only one of them. Put the $x$ axis horizontal and the $y$ axis up, with the origin at the launch point, so that $\mathbf{g} = -g\,\hat{\mathbf{y}}$. A projectile has $\mathbf{a} = \mathbf{g}$, so by @prop:vector-derivative its components are $a_x = 0$ and $a_y = -g$. Each component is a motion on a line with constant acceleration, and you know its solution from Chapter 1. The body leaves the origin at $t = 0$ with the speed $v_0$ at the angle $\theta$ above the horizontal, so $v_{0x} = v_0\cos\theta$ and $v_{0y} = v_0\sin\theta$. Then

$$ x(t) = v_0\cos\theta\; t, \qquad y(t) = v_0\sin\theta\; t - \tfrac12 g t^2, $$ {#eq:projectile-position}

$$ v_x(t) = v_0\cos\theta, \qquad v_y(t) = v_0\sin\theta - g t. $$ {#eq:projectile-velocity}

In vector form, $\mathbf{r}(t) = \mathbf{v}_0 t + \tfrac12\mathbf{g}t^2$. The horizontal motion does not depend on the vertical one: $x(t)$ has no $g$ in it, and $y(t)$ has no $\cos\theta$. @fig:projectile-components shows this with two shadows of the motion. The shadow on the floor moves at a constant speed. The shadow on a wall moves as a ball thrown straight up.

::: figure fig:projectile-components {fig=m1-02-projectile-components width=0.9}
A ball thrown at $\qty{12}{m/s}$ at 55°, with a dot every $\qty{0.2}{s}$. The shadow of the ball on the $x$ axis moves the same distance in each step. The shadow on the $y$ axis slows down, stops at the top and comes back, as a ball thrown straight up at $v_0\sin\theta$.
:::

Now we can answer the Predict question of the opening. A ball thrown horizontally has $\theta = 0$, so $y(t) = -\tfrac12 g t^2$, and this does not contain $v_0$. From a table $\qty{0.80}{m}$ high the ball reaches the floor after $t = \sqrt{2 \times \qty{0.80}{m}/g} = \qty{0.40}{s}$, at any horizontal speed. At $\qty{4.0}{m/s}$ it goes $x = \qty{4.0}{m/s} \times \qty{0.40}{s} = \qty{1.6}{m}$, twice as far as at $\qty{2.0}{m/s}$ and in the same time.

## The path is a parabola

The equations for $x(t)$ and $y(t)$ say where the ball is at each instant. The shape of the path does not need the time, so we eliminate $t$ from @eq:projectile-position. For $\cos\theta \neq 0$, $t = x/(v_0\cos\theta)$, and

$$ y = x\tan\theta - \frac{g}{2v_0^2\cos^2\theta}\,x^2. $$ {#eq:projectile-path}

This is a [parabola]{.idx} that opens downward, with a vertical axis. @fig:projectile-parabola shows three paths at $\qty{20}{m/s}$. In the online book you can move the launch angle and read the range.

::: figure fig:projectile-parabola {fig=m1-02-projectile-parabola interactive=projectile width=0.9}
Paths at $\qty{20}{m/s}$ in vacuum at 30°, 45° and 60°. The path at 45° goes furthest, $\qty{40.8}{m}$. The paths at 30° and 60° land at the same point, $\qty{35.3}{m}$ away, but the path at 60° rises three times as high.
:::

The **range** of a projectile is the horizontal distance from its launch point to the point where it comes back to the level of the launch. With the height and the [time of flight]{.idx} it follows from @eq:projectile-position.

::: derivation der:projectile-range (Time of flight, range and height)
A projectile leaves level ground at the speed $v_0$ and the angle $\theta$, with $0 < \theta < \pi/2$, and lands on the same level. It lands when $y = 0$ for $t > 0$. By @eq:projectile-position, $y = t\,(v_0\sin\theta - \tfrac12 g t)$, which is zero at $t = 0$ and at the time of flight $t_\text{f} = 2v_0\sin\theta/g$. The range is $R = x(t_\text{f}) = 2v_0^2\sin\theta\cos\theta/g = v_0^2\sin 2\theta/g$. At the top $v_y = 0$, so the top is at $t_\text{f}/2$, and the greatest height is $y(t_\text{f}/2) = v_0^2\sin^2\theta/g - v_0^2\sin^2\theta/(2g)$. Together,

$$ t_\text{f} = \frac{2v_0\sin\theta}{g}, \qquad R = \frac{v_0^2\sin 2\theta}{g}, \qquad y_\text{max} = \frac{v_0^2\sin^2\theta}{2g}. $$ {#eq:projectile-range}

For $0 < \theta < \pi/2$, $\sin 2\theta \leq 1$, with equality only at $2\theta = \pi/2$. So for a given speed the range is largest at $\theta = \pi/4$, where $R_\text{max} = v_0^2/g$. Also $\sin(2(\pi/2 - \theta)) = \sin(\pi - 2\theta) = \sin 2\theta$, so the angles $\theta$ and $\pi/2 - \theta$ give the same range.
:::

::: lean der:projectile-range
Lean checks this derivation in the model of @mod:projectile, for $v_0 > 0$ and $0 < \theta < \pi/2$. For $t > 0$ the height is zero only at $t_\text{f}$, and the three results of @eq:projectile-range hold. At $t_\text{f}/2$ the vertical velocity is zero, and at no time is the height above $y_\text{max}$. Lean also shows $R \le v_0^2/g$, with equality only at $\theta = \pi/4$, and that the angle $\pi/2 - \theta$ gives the same range.
:::

@fig:range-vs-angle plots the range against the angle. Near 45° the curve is flat: at 40° or 50° the range is $\sin 80^\circ = 0.985$ of its largest value. So you lose little range when you miss 45° by a few degrees. @fig:same-range-pairs shows two pairs of angles that land at the same point. The steeper path of each pair stays longer in the air and rises higher.

::: figure fig:range-vs-angle {fig=m1-02-range-vs-angle width=0.6}
The range in units of $v_0^2/g$ against the launch angle: $R/(v_0^2/g) = \sin 2\theta$. The curve is symmetric about 45°, and the dashed lines show that 30° and 60° give the same range, 0.87.
:::

::: figure fig:same-range-pairs {fig=m1-02-same-range-pairs width=0.85}
Paths at $\qty{15}{m/s}$. The paths at 20° and 70° land at the same point, $\qty{14.7}{m}$ away; the paths at 35° and 55° land at $\qty{21.6}{m}$. The pairs add up to 90°.
:::

::: example ex:football-range (The range of a kicked football)
A football leaves the ground at $\qty{25}{m/s}$ at 35° above the horizontal. Ignore the air. How far does it go, how long is it in the air, and how high does it rise?

First estimate. The largest range is $v_0^2/g \approx (\qty{25}{m/s})^2/(\qty{10}{m/s^2}) \approx \qty{60}{m}$, and 35° is not far from 45°, so expect a little less than $\qty{60}{m}$. Now @eq:projectile-range gives the range $R = (\qty{25}{m/s})^2 \sin 70^\circ/(\const{g}) = \qty{59.9}{m}$ and the time of flight $t_\text{f} = 2 \times \qty{25}{m/s} \times \sin 35^\circ/(\const{g}) = \qty{2.92}{s}$. The greatest height is $y_\text{max} = (\qty{25}{m/s} \times \sin 35^\circ)^2/(2 \times \const{g}) = \qty{10.5}{m}$.

Do not trust this number for a real kick. The model of @sec:projectiles-in-air gives a football a terminal speed of about $\qty{19}{m/s}$, below the launch speed. At $\qty{25}{m/s}$ the drag of the air is then about $(25/19)^2 \approx 1.7$ times the weight of the ball. So the air is far from negligible, and a real kick at this speed lands well short of $\qty{60}{m}$. The model gives an upper bound, not a prediction to 1 percent.
:::

## Hitting a target {#sec:hitting-a-target}

A player knows where the target is and how fast she can throw, and she needs the angle. To hit a point $(x, y)$ at a given speed, we solve @eq:projectile-path for the angle. Write $1/\cos^2\theta = 1 + \tan^2\theta$. Then the equation is a quadratic in $\tan\theta$:

$$ \frac{gx^2}{2v_0^2}\tan^2\theta - x\tan\theta + \left(y + \frac{gx^2}{2v_0^2}\right) = 0. $$ {#eq:aim-quadratic}

A quadratic has two real roots, one double root, or none. So there are two angles that hit the target, or one, or none when the target is out of reach.

::: example ex:target-angle (The angle to hit a target)
You throw a ball at $\qty{15}{m/s}$ at a target $\qty{12}{m}$ away and $\qty{5.0}{m}$ up. At what angle must you throw?

The coefficient is $gx^2/(2v_0^2) = \const{g} \times (\qty{12}{m})^2/(2 \times (\qty{15}{m/s})^2) = \qty{3.139}{m}$. With lengths in metres, @eq:aim-quadratic is $3.139\tan^2\theta - 12\tan\theta + 8.139 = 0$. The quadratic formula gives $\tan\theta = (12 \pm \sqrt{144 - 4 \times 3.139 \times 8.139})/(2 \times 3.139) = (12 \pm 6.465)/6.278$.

The roots are $\tan\theta = 2.941$ and $\tan\theta = 0.8816$, so $\theta = 71.2^\circ$ or $\theta = 41.4^\circ$. @fig:target-two-angles shows the two paths. The low path takes $t = x/(v_0\cos\theta) = \qty{12}{m}/(\qty{15}{m/s} \times \cos 41.4^\circ) = \qty{1.07}{s}$ and arrives a little after its highest point. The high path takes $\qty{2.49}{s}$ and comes down steeply onto the target. A player who must beat a defender chooses the low path; a player who must clear a wall chooses the high one.
:::

::: figure fig:target-two-angles {fig=m1-02-target-two-angles width=0.6}
The two paths of @ex:target-angle, at 41.4° and 71.2°, that reach the target $T$ $\qty{12}{m}$ away and $\qty{5.0}{m}$ up at $\qty{15}{m/s}$.
:::

## Launch from a height {#sec:launch-from-height}

@eq:projectile-range holds only when the body lands at the height of the launch. A ball that leaves a table lands lower, and it stays in the air longer. We then go back to @eq:projectile-position and set $y$ equal to the height of the landing point.

::: example ex:ball-off-table (A ball that rolls off a table)
A ball rolls off a table $\qty{0.90}{m}$ high at $\qty{1.6}{m/s}$. Where does it land, and with what velocity?

Put the origin at the edge of the table. The ball leaves horizontally, so $\theta = 0$, and it lands at $y = \qty{-0.90}{m}$. From $\qty{-0.90}{m} = -\tfrac12 g t^2$, the time of the fall is $t = \sqrt{2 \times \qty{0.90}{m}/(\const{g})} = \qty{0.428}{s}$, and the ball lands at $x = \qty{1.6}{m/s} \times \qty{0.428}{s} = \qty{0.685}{m}$.

At the floor $v_x = \qty{1.6}{m/s}$ and $v_y = -gt = -\const{g} \times \qty{0.428}{s} = \qty{-4.20}{m/s}$. The speed is $v = \sqrt{v_x^2 + v_y^2} = \qty{4.5}{m/s}$, and the velocity points $\arctan(4.20/1.6) = 69^\circ$ below the horizontal, as in @fig:launch-from-height. The velocity is tangent to the path, as @sec:velocity-and-acceleration-vectors says, and the path is steep at the floor.
:::

::: figure fig:launch-from-height {fig=m1-02-launch-from-height width=0.55}
The ball of @ex:ball-off-table, to scale. It lands $\qty{0.685}{m}$ from the table, $\qty{0.428}{s}$ after it leaves the edge, with its velocity at 69° below the horizontal.
:::

## The envelope of all paths {#sec:envelope}

Fix the speed $v_0$ and change the angle. Which points can the projectile reach? A target $(x, y)$, as in @ex:target-angle, can be hit when @eq:aim-quadratic has a real root, that is when its discriminant is not negative:

$$ x^2 - 4\,\frac{gx^2}{2v_0^2}\left(y + \frac{gx^2}{2v_0^2}\right) \geq 0 \quad\Longleftrightarrow\quad y \leq \frac{v_0^2}{2g} - \frac{g}{2v_0^2}\,x^2. $$ {#eq:safety-envelope}

The curve where equality holds is a parabola, the [envelope]{.idx} of the paths, also called the [parabola of safety]{.idx}. @fig:safety-envelope shows it for $\qty{10}{m/s}$. Each path touches it at one point, where the two roots of @eq:aim-quadratic become one. Its top is at $v_0^2/(2g) = \qty{5.10}{m}$, the height of a ball thrown straight up, and it meets the ground at $v_0^2/g = \qty{10.2}{m}$, the largest range. A spectator outside this parabola is safe from a ball thrown at $\qty{10}{m/s}$, at any angle. The same reasoning gives the zone that fragments of a firework can reach, and @exr:envelope asks you to find the focus of the parabola.

::: figure fig:safety-envelope {fig=m1-02-safety-envelope width=0.85}
Paths at $\qty{10}{m/s}$ from one point, at angles from 10° to 85° in steps of 5°, with their envelope (dashed), the parabola of safety. No path crosses it.
:::

## Galileo's test {#sec:galileo-folio}

[Galileo]{.idx} had no clock that could time a fall of $\qty{0.4}{s}$ to 1 percent. He found the parabola by another route. One page of his notes on motion is [folio 116v]{.idx key="Galileo!folio 116v"} of the manuscript Ms. Gal. 72 in Florence. On it he rolled a ball down an inclined plane from a measured height $h$ and let it run onto a table. He then measured the distance $d$ from the foot of the table to the point where the ball landed [@drake1973; @naylor1976]. His unit was the punto, about $\qty{0.94}{mm}$. Drake reads the height of the table as 828 punti, about $\qty{0.78}{m}$. The page has no date; Drake places it near 1608.

| $h$ (punti) | 300 | 600 | 800 | 828 | 1000 |
| --- | --- | --- | --- | --- | --- |
| $d$ (punti) | 800 | 1172 | 1328 | 1340 | 1500 |

@fig:galileo-folio-116v draws the five paths to scale from these numbers. Our model makes a prediction. A ball that starts from rest and descends the height $h$ leaves the table at a speed $v$ that grows as $\sqrt{h}$ (Chapter 6 shows why). By @ex:ball-off-table it falls the height $H$ of the table in the time $\sqrt{2H/g}$, the same for every $h$. So $d = v\sqrt{2H/g}$, and $d$ is proportional to $\sqrt{h}$:

<!-- phb:allow U003 A is the constant of the fit here, in m^(1/2), not the area of the M1 notation -->
$$ d = A\sqrt{h}. $$ {#eq:galileo-model}

::: figure fig:galileo-folio-116v {fig=m1-02-galileo-folio-116v width=0.9}
Galileo's folio 116v redrawn from its numbers, to scale in punti. The ball leaves a table 828 punti high horizontally after it descends the height $h$, and it lands at the distance $d$ marked on the floor. Solid and dashed lines alternate from one path to the next.
:::

A test needs an uncertainty, and Galileo gave none. We estimate it from the scatter of the points. The [least-squares line]{.idx} through the origin has $A = \sum d_i\sqrt{h_i}/\sum h_i = 47.09$ punti$^{1/2}$. The residuals $d_i - A\sqrt{h_i}$ are $-16$, $+19$, $-4$, $-15$ and $+11$ punti, and their standard deviation, with 4 degrees of freedom, is 15.4 punti, about 1.2 percent of $d$. Then the uncertainty of $A$ is $15.4/\sqrt{\sum h_i} = 0.26$ punti$^{1/2}$, so $A = 47.09(26)$ punti$^{1/2}$. @fig:galileo-fit shows the fit with error bars of 15 punti and the residuals. The residuals have no trend, so the $\sqrt{h}$ law describes the data to 1 or 2 percent.

::: figure fig:galileo-fit {fig=m1-02-galileo-fit width=1}
Galileo's distances against $\sqrt{h}$ with the fit $d = A\sqrt{h}$ (solid), and the line of a sphere that rolls without slipping, $d = 2\sqrt{5hH/7}$ (dashed). The error bars, 15 punti, are the scatter of the residuals; Galileo recorded no uncertainty. (b) The residuals.
:::

The size of $A$ tells us more. A ball that slides with no friction leaves the table at $v = \sqrt{2gh}$, so $d = 2\sqrt{hH}$ and $A = 2\sqrt{828} = 57.5$ punti$^{1/2}$, 22 percent above the fit. A sphere that rolls without slipping puts part of its energy into its spin (Chapter 8). It leaves at $v = \sqrt{10gh/7}$, so $d = 2\sqrt{5hH/7}$ and $A = 48.6$ punti$^{1/2}$. This is 3.3 percent above the fit, six times the uncertainty of $A$. The data show a real shortfall of about 3 percent. Possible causes are the friction of the groove and the losses where the plane meets the table. Also, a ball in a groove rolls on a radius smaller than its own, and this puts more of its energy into spin. Breiland studies the size of these resistance forces in Galileo's experiments [@breiland2022]. Galileo's numbers support the parabola, and the small gap points to the next model.

## Repeat the test at home

@lab:galileo-ramp repeats Galileo's test with a marble and a ruler, as in @fig:marble-track-setup.

::: figure fig:marble-track-setup {fig=m1-02-marble-track-setup width=0.9}
The set-up, not to scale. The ruler slopes from the books onto the table and ends level at its edge. The marble starts at the height $h$ above the table, leaves the edge horizontally, and lands at the distance $d$ from the plumb line under the edge. The phone films the edge.
:::

::: lab lab:galileo-ramp (Galileo's ramp at home) {kind=home kit=phone}
The goal is to measure $d$ against $h$, to test $d \propto \sqrt{h}$, and to compare your $A$ with the rolling model $2\sqrt{5H/7}$.

You need a ruler with a groove, or two rulers taped side by side to make a channel. You also need a few books, a marble or a steel ball, a table, a tape measure, and sheets of paper with carbon paper (or a tray of flour). A [plumb line]{.idx} is a thread with a nut tied to it. The phone must film at 120 or 240 frames per second.

::: safety
Marbles on a floor make people slip: count your marbles before and after, and pick each one up. Keep marbles away from small children, who can swallow them. Make sure the pile of books cannot fall off the table.
:::

Do these steps:

1. Build the track as in @fig:marble-track-setup. The last $\qty{5}{cm}$ of the ruler must lie flat on the table and end at its edge, so that the marble leaves horizontally. Measure the table height $H$ from the floor to the top of the track at the edge.
2. Hang the plumb line from the edge, and mark the point under it on the paper.
3. Release the marble from rest at $h = \qty{5}{cm}$ above the table. Do not push it. Mark the landing point. Repeat five times at the same $h$.
4. Repeat for $h = 10$, 15, 20 and $\qty{25}{cm}$.
5. For one value of $h$, film the edge at a high frame rate with a ruler in view, and find the launch speed from the frames. Compare it with $d/\sqrt{2H/g}$.

For each $h$, take the mean of the five values of $d$ and its standard uncertainty, the standard deviation divided by $\sqrt{5}$. Plot $d$ against $\sqrt{h}$ with error bars, as in @fig:galileo-fit. Fit a line through the origin and find $A$ with its uncertainty. For $H = \qty{0.75}{m}$ and $h = \qty{10}{cm}$ the rolling model gives $d = 2\sqrt{5hH/7} = \qty{0.46}{m}$. Expect $A$ a few percent below $2\sqrt{5H/7}$, as Galileo found.

Then answer these questions. Are your residuals random, or do they grow with $h$? Is your shortfall from the rolling model larger or smaller than Galileo's 3 percent? What does a steel ball give against a glass marble of the same size?
:::

::: pitfall
Do not use $R = v_0^2\sin 2\theta/g$ for every projectile. It needs a launch and a landing at the same height. For a ball that leaves a table, a cliff or a hand above the ground, go back to @eq:projectile-position and set $y$ to the height of the landing point.
:::

::: check chk:projectiles
1. A stone is thrown at $\qty{20}{m/s}$ at 30° above the horizontal from level ground. Find its time of flight and its range. At what other angle does it have the same range?
2. Two balls leave a table at the same instant: one is dropped, one is thrown horizontally at $\qty{3.0}{m/s}$. Which one reaches the floor first?
3. At the top of its path, what are the velocity and the acceleration of a projectile launched at $\qty{10}{m/s}$ at 60°?
:::

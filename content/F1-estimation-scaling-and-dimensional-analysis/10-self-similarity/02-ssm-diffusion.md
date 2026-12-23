---
title: Diffusion and the square root of time
---

Ink in water, sugar in tea and heat in a steak all spread in the same way. Each obeys one equation, and that equation has no scale of its own. So its solutions from a point or from a face are self-similar, and they spread as the square root of the time. This section finds the solution from a point and uses it.

## The diffusion equation

Take a substance that spreads along $x$ only, as in a long tube or across a wide layer. Let $u(x, t)$ be its amount per unit length. Where $u$ changes along $x$, the substance flows from more to less, with the flux $-D\,\partial u/\partial x$ of Fick's law. The amount in a short piece changes by what flows in minus what flows out. Together these give the *diffusion equation*
$$ \frac{\partial u}{\partial t} = D\,\frac{\partial^{2} u}{\partial x^{2}} . $$ {#eq:ssm-diffusion}
B1 derives the same equation for heat, @eq:cok-heat-equation, with the thermal diffusivity $D = k/(\rho c_p)$. The equation holds when $D$ is the same everywhere and at all times, and when the water itself does not move. A current or a stirring spoon carries the substance much faster than diffusion does.

The equation has no length and no time in it, only $D$, and that shows in a change of scale. Suppose that $u(x, t)$ solves @eq:ssm-diffusion, and take a number $\lambda > 0$. Then $u(\lambda x, \lambda^{2} t)$ solves it too, because each side gets the same factor $\lambda^{2}$ by the chain rule. Stretch the place by $\lambda$ and the time by $\lambda^{2}$, and a solution stays a solution. The square root of the time is already in the equation.

## A point release

At $t = 0$ an amount $M$ of the substance is put at $x = 0$, and nothing else is in the water. The amount per unit length can depend on $M$, $D$, $x$ and $t$. The dimension of $u$ is that of $M$ over a length. So the groups are $u\sqrt{Dt}/M$ and $x/\sqrt{Dt}$, and
$$ u = \frac{M}{\sqrt{D t}}\, F(\eta) , \qquad \eta = \frac{x}{\sqrt{D t}} . $$ {#eq:ssm-point-form}
The amount does not change, so $\int u \, \mathrm{d}x = M$ at all times. With $\mathrm{d}x = \sqrt{Dt}\,\mathrm{d}\eta$ this gives $\int F \, \mathrm{d}\eta = 1$. The height of the profile falls as $1/\sqrt{t}$ while its width grows as $\sqrt{t}$, and the area stays the same.

::: derivation der:ssm-gaussian (The Gaussian from the similarity variable)
Put @eq:ssm-point-form into @eq:ssm-diffusion. With $\partial \eta/\partial t = -\eta/(2t)$ and $\partial \eta/\partial x = 1/\sqrt{Dt}$,
$$ \frac{\partial u}{\partial t} = -\frac{M}{2 t \sqrt{D t}} \left( F + \eta F' \right) , \qquad D\,\frac{\partial^{2} u}{\partial x^{2}} = \frac{M}{t \sqrt{D t}}\, F'' . $$
Set the two equal and cancel $M/(t\sqrt{Dt})$:
$$ F'' + \frac{1}{2} \left( F + \eta F' \right) = 0 , \quad \text{that is} \quad \left( F' + \frac{\eta F}{2} \right)' = 0 . $$
So $F' + \eta F/2$ is a constant. Far from the release $F$ and $F'$ go to zero, so the constant is zero, and $F' = -\eta F/2$. Its solution is $F = C\,e^{-\eta^{2}/4}$. The integral of $e^{-\eta^{2}/4}$ over all $\eta$ is $\sqrt{4\pi}$ (math3:N1), so $C = 1/\sqrt{4\pi}$. Back in $x$ and $t$,
$$ u(x, t) = \frac{M}{\sqrt{4\pi D t}}\, e^{-x^{2}/(4 D t)} . $$ {#eq:ssm-gauss}
:::

The equation in two variables became an equation in one variable, and that one could be solved by hand. This is what a similarity variable does. @eq:ssm-gauss is a Gaussian with the standard deviation
$$ \sigma = \sqrt{2 D t} . $$ {#eq:ssm-width}
@fig:ssm-gauss shows it at four times. The substance spreads to both sides, and about two thirds of it lies within $\sigma$ of the release.

::: figure fig:ssm-gauss {fig=f1-10-gauss width=0.8}
The amount per unit length from a point release, @eq:ssm-gauss, at four times that double from one to the next. The bars give the standard deviation $\sigma = \sqrt{2Dt}$ at each time. The curves get lower and wider, and the area under each is the same.
:::

::: example ex:ssm-ink (The spread of ink in one hour)
A drop of ink goes into still water. Take $D = \qty{1e-9}{m^2/s}$, the round value of @ex:ssm-sugar-half. Find the standard deviation of the cloud along one direction after 1 minute, 1 hour and 1 day.

*Estimate.* After an hour, $\sqrt{Dt} = \sqrt{10^{-9} \times 4000}$, about 2 mm.

*Solution.* By @eq:ssm-width, after 1 hour $\sigma = \sqrt{2 \times 10^{-9} \times 3600}\ \unit{m} = \qty{2.7}{mm}$. After 1 minute $\sigma = \qty{0.35}{mm}$, and after 1 day $\sigma = \qty{13}{mm}$.

*Check.* A day is 24 times an hour, and $\sqrt{24} = 4.9$. So $2.7 \times 4.9 = \qty{13}{mm}$, as found.
:::

This answers the question of the Predict box. One hour is 60 times one minute, so the cloud is $\sqrt{60} = 7.7$ times wider, about 15 mm. The cloud grows fast at first and then more and more slowly. To spread to $\sigma = \qty{1}{m}$ the ink needs $t = \sigma^{2}/(2D) = \qty{5e8}{s}$, about 16 years. Over a large distance diffusion is slow, and a current or a stir carries the ink much farther.

## Heat in a steak

Heat follows @eq:ssm-diffusion with the thermal diffusivity, about $\qty{1.4e-7}{m^2/s}$ for food that is mostly water (@ex:cok-water-d). A steak in a hot water bath has both faces held at the temperature $T_\mathrm{s}$ of the bath. Near one face, the steak looks like a thick block, and the heat comes in as the sugar of @sec:ssm-similarity-variable did. The part of the step that has arrived at the depth $x$ is $\operatorname{erfc}\!\left(x/(2\sqrt{Dt})\right)$. Each face sends its own front of this kind into the steak.

::: example ex:ssm-steak (Heat to the middle of a steak)
A steak 3 cm thick, at $T_0$ everywhere, goes into a bath at $T_\mathrm{s}$. Take $D = \qty{1.4e-7}{m^2/s}$. How long does the middle take to get half of the step $T_\mathrm{s} - T_0$?

*The scale.* The middle is $L/2 = \qty{1.5}{cm}$ from each face. The only time is $(L/2)^{2}/D = 0.015^{2}/(1.4 \times 10^{-7})\ \unit{s} = \qty{1610}{s}$, or 27 minutes.

*Two fronts.* While the fronts are still apart, they add. At the middle each brings $\operatorname{erfc}(\eta/2)$ of the step, with $\eta = (L/2)/\sqrt{Dt}$. Half of the step needs $2\operatorname{erfc}(\eta/2) = 1/2$, so $\operatorname{erfc}(\eta/2) = 0.25$ and $\eta = 1.627$.

*The time.* $t = (L/2)^{2}/(D \eta^{2}) = 1610/1.627^{2}\ \unit{s} = \qty{607}{s}$, about 10 minutes. A tenth of the step arrives after 3.5 minutes.

*Check.* The series of B1, @eq:cok-slab-series, gives half of the step at the middle after the same 10 minutes. The scale of 27 minutes has the right form, but the number in front is 0.38, not 1.
:::

@fig:ssm-steak compares the two fronts with the full solution. Up to 10 minutes they agree. After that the two fronts overlap more and more, and the sum of the two self-similar solutions is no longer good. At 30 minutes it gives more than the whole step near the faces, which cannot happen. Each self-similar front assumes a block without end, and the steak ends at the other face.

::: figure fig:ssm-steak {fig=f1-10-steak width=1}
The part of the step of temperature that has arrived across a steak 3 cm thick, at four times. Both faces are in a bath from $t = 0$. The solid curves are the series of B1. The dashed curves are the sums of two self-similar fronts, one from each face.
:::

## A random walk

Why does diffusion spread as $\sqrt{t}$? Look at one molecule, pushed by its neighbours now one way and now the other. Take a simple model of this, a *random walk* on a line. Each time $\tau$ the walker steps a distance $a$ to the left or to the right, with equal chances.

The steps are independent, each with the mean 0 and the variance $a^{2}$, and variances of independent steps add. After $N$ steps the mean square distance from the start is therefore $N a^{2}$, and the root mean square distance is $a\sqrt{N}$. With $N = t/\tau$, this is $\sqrt{2Dt}$ of @eq:ssm-width when
$$ D = \frac{a^{2}}{2\tau} . $$ {#eq:ssm-walk-d}
Many walkers released at one point spread as the Gaussian of @eq:ssm-gauss. @fig:ssm-walk shows this for 2000 simulated walkers of 1000 steps each.

::: figure fig:ssm-walk {fig=f1-10-walk width=1 interactive=ssm-random-walk}
Simulated random walks of steps of $\pm 1$. On the left, five walks of 1000 steps against the number of steps, with the curves $\pm\sqrt{N}$. On the right, the histogram of the end points of 2000 walks after 1000 steps, with the Gaussian of the standard deviation $\sqrt{1000}$.
:::

@fig:ssm-spread plots the root mean square distance of the same walkers against the number of steps, on log-log axes. The points lie on a line of slope 0.505, close to $\frac{1}{2}$. After 1000 steps the simulation gives 31.2 against $\sqrt{1000} = 31.6$. With 2000 walkers the root mean square scatters by about 1.6 %, so the two agree. The seven points come from the same walkers, so they are not independent. As for the counts of @sec:pwl-gutenberg-richter, the uncertainty of a fit to such points would be too small.

::: figure fig:ssm-spread {fig=f1-10-spread width=0.8}
The root mean square distance of 2000 simulated walkers against the number of steps, on log-log axes. The line has the slope $\frac{1}{2}$ of $\sqrt{N}$.
:::

Each walk is rough and has no shape of its own. The spread of many walks has a law, and the law comes from the same square root. Later volumes use the random walk again, for errors that add and for the motion of small particles in a liquid.

::: check chk:ssm-diffusion
1. A cloud of dye has $\sigma = \qty{1}{mm}$ after 10 minutes. Find $\sigma$ after 40 minutes.
2. A steak 6 cm thick goes into the bath of @ex:ssm-steak. How long does its middle take to get half of the step?
3. A walker takes a step of 1 mm each second. Find $D$, and the root mean square distance after one hour.
:::

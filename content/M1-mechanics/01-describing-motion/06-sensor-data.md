---
title: Numbers from a sensor
---

Your phone can record its own acceleration, but it does not give you a function $a(t)$ that you can integrate. It gives a list of numbers, one at each tick of the clock of its sensor, and each number has an error. The app [phyphox]{.idx} reads these lists and shows them as graphs [@staacks2018]. So how do you take the derivative of @sec:velocity, or the integral of @sec:motion-from-acceleration, when you have only a list? And what do the errors do in each step?

## Sampling {#sec:sampling}

A sensor measures at equal steps of time. The step $\Delta t$ is the [sample interval]{.idx}, and $f = 1/\Delta t$ is the **sample rate**. Many phones read the [accelerometer]{.idx} at about \qty{400}{Hz}, so $\Delta t = \qty{2.5}{ms}$. A video is slower: at 30 frames per second it has $\Delta t = \qty{33}{ms}$, and in slow motion, at 240 frames per second, $\Delta t = \qty{4.2}{ms}$. So the record of the sensor is the list of pairs $(t_k, a_k)$ with $t_k = k\,\Delta t$.

Do you need so many samples? Drop a phone on a cushion: the landing lasts about \qty{20}{ms}. At \qty{400}{Hz} the sensor reads 8 samples in this time and draws the shape of the peak. At \qty{50}{Hz} it reads only one, often far from the top of the peak. The record then shows a small bump instead of a tall peak. @fig:sampling-grid shows the two cases. As a rule, the sample interval must be several times shorter than the fastest change that you want to see.

::: figure fig:sampling-grid {fig=m1-01-sampling-grid width=0.85}
The acceleration of a phone during a landing of \qty{20}{ms} (grey curve), read at \qty{400}{Hz} (filled points) and at \qty{50}{Hz} (open points). The fast samples follow the peak. The slow samples miss it, and they show a small bump at the wrong time.
:::

## Derivatives of noisy data {#sec:derivatives-of-noisy-data}

From a list of positions $x_k$ you get a velocity with a difference. The [forward difference]{.idx} $(x_{k+1} - x_k)/\Delta t$ is the slope of a secant. It gives the velocity at the middle of the step, not at $t_k$, so for a constant acceleration it is wrong at $t_k$ by $\tfrac12 a\,\Delta t$. The central difference of @eq:central-difference uses the two neighbours of the sample, $v_k \approx (x_{k+1} - x_{k-1})/(2\,\Delta t)$. The sample is then in the middle, and for a constant acceleration the velocity at $t_k$ is exact, as @exr:central-difference-exact shows. For the acceleration you take a second difference, $a_k \approx (x_{k+1} - 2x_k + x_{k-1})/\Delta t^2$.

What does an error of the positions do to the velocity? Suppose the errors are random, with a standard deviation $\sigma_x$, and independent from sample to sample. A difference of two positions has the error $\sqrt2\,\sigma_x$, and then we divide it by $\Delta t$, so a short step makes it large. For the forward difference,
<!-- phb:allow U003 sigma_v is the standard deviation of a velocity, and sigma_x of a position -->
$$ \sigma_v = \frac{\sqrt2\,\sigma_x}{\Delta t}. $$ {#eq:derivative-noise}
Take a video at 240 frames per second in which you find the ball to \qty{1}{mm}. Neighbouring frames give velocities with an error of $\sqrt2 \times \qty{1}{mm} \times \qty{240}{s^-1} = \qty{0.34}{m/s}$, which is large for a ball that moves at \qty{3}{m/s}. Steps of 10 frames cut the error to \qty{0.034}{m/s}. The second difference is worse, because it divides by $\Delta t$ twice. Its error is $\sqrt6\,\sigma_x/\Delta t^2$, which is $\qty{141}{m/s^2}$ for neighbouring frames and $\qty{1.4}{m/s^2}$ for steps of 10 frames.

So why not always take a long step? Because a long step reduces the noise, but it makes the error of the secant larger. The best step lies between the two, and a good analysis says which step it used. @fig:numeric-derivative-noise shows a short and a long step for a simulated fall. With any step, a derivative of measured data makes the noise larger.

::: figure fig:numeric-derivative-noise {fig=m1-01-numeric-derivative-noise width=0.85}
The velocity of a falling ball from a simulated video at 240 frames per second, with a random error of \qty{1}{mm} in each position. Each difference is placed at the middle of its step. Differences over neighbouring frames (grey points) scatter by about $\qty{0.3}{m/s}$. Differences over 10 frames (dark points) follow the true line $v = -g t$ to a few centimetres per second.
:::

## The trapezoid rule {#sec:trapezoid-rule}

From the acceleration back to the velocity we need an integral, the area under the graph of $a$. But the list has only points, and we do not know the graph between them. The simplest guess is a straight line from each sample to the next. The area under the line is a trapezoid, so the change of the velocity in one step is
$$ v_{k+1} = v_k + \tfrac12 \left( a_k + a_{k+1} \right) \Delta t. $$ {#eq:trapezoid}
This is the [trapezoid rule]{.idx} (math3:N1, Chapter 10). Start from a known $v_0$ and repeat the step to get the velocity at each sample. Then do the same with $v$ in place of $a$ to get the position. @fig:trapezoid-rule shows the trapezoids. The rule is exact when $a$ is a straight line in $t$, and its error is small when $a$ changes little in one step. Try it on the samples $0$, $2.0$ and $\qty{3.0}{m/s^2}$ at steps of \qty{0.25}{s}. The two trapezoids give $\tfrac12 (0 + 2.0) \times 0.25 + \tfrac12 (2.0 + 3.0) \times 0.25 = \qty{0.875}{m/s}$.

::: figure fig:trapezoid-rule {fig=m1-01-trapezoid-rule width=0.8}
The trapezoid rule. The samples of $a$ (points) are joined by straight lines, and the area under each line is a trapezoid. The sum of the areas up to $t_k$ is the change of the velocity up to $t_k$. The curve is the true acceleration; the small gaps between the curve and the lines are the error of the rule.
:::

A derivative makes the noise larger. Does an integral do the same? No, because the random errors of the samples have both signs, and in a sum they partly cancel. So the integral of a noisy record is much smoother than the record. But one kind of error does not cancel, and the next subsection is about it.

## Offset and drift {#sec:offset-and-drift}

Put a phone on a table that is tilted by 0.3 degrees. It does not move, but its horizontal axis reads $g \sin 0.3^\circ = \qty{0.05}{m/s^2}$. So the sensor reads $a + \delta a$ instead of $a$, with the same small [offset]{.idx} $\delta a$ at each sample. What does the integral make of it? The offset is constant, so the integrals of @sec:constant-acceleration apply to it. After a time $t$ the velocity is wrong by $\delta a\,t$ and the position by
$$ \delta x = \tfrac12\,\delta a\,t^2. $$ {#eq:drift}
The error grows as the square of the time, and this effect is called **drift**. @ex:drift-ten-seconds puts in the numbers for the tilted phone. An error of \qty{2.6}{m} after \qty{10}{s} grows to \qty{92}{m} after a minute. @fig:offset-drift shows the error for three offsets.

::: example ex:drift-ten-seconds (The drift of a tilted phone)
A phone lies on a table that is tilted by 0.3 degrees. You integrate the record of its horizontal axis twice for \qty{10}{s}, and the phone does not move. What velocity and what position does the integral give? How small must the tilt be for an error of the position below \qty{1}{cm} after \qty{10}{s}?

<!-- phb:allow N001 the text gives the time t in words, as 10 s; it is not an input with a qty value -->
The axis reads the offset $\delta a = g \sin 0.3^\circ = \const{g} \times 0.00524 = \qty{0.051}{m/s^2}$. After \qty{10}{s} the velocity is wrong by $\delta a\,t = \qty{0.51}{m/s}$, and @eq:drift gives $\delta x = \tfrac12 \times \qty{0.051}{m/s^2} \times (\qty{10}{s})^2 = \qty{2.6}{m}$. For $\delta x < \qty{0.01}{m}$, @eq:drift asks for $\delta a < 2\,\delta x / t^2 = \qty{2e-4}{m/s^2}$. That is a tilt of $\delta a / g = 2 \times 10^{-5}$ rad, about 0.001 degrees. No table is that level, so you must measure the offset and subtract it.
:::

::: figure fig:offset-drift {fig=m1-01-offset-drift interactive=offset-drift width=0.8}
The error of the position from a twice-integrated record, for a constant offset of 0.01, 0.05 and $\qty{0.10}{m/s^2}$ and no other error. Each curve is a parabola $\tfrac12\,\delta a\,t^2$. In the moving version you set the offset and the noise and watch the integrated path leave the true path.
:::

So a phone cannot find its way with its accelerometer for long. What can you do against the drift? There are three common cures. First, measure the offset with the phone at rest before the motion, and subtract it from each sample. Second, use the moments when you know that the body is at rest, for example when a lift stops at a floor. There you set the velocity to zero, and the drift starts again from zero. Third, compare with a second sensor that has no drift, such as a [barometer]{.idx} or a satellite receiver.

## A second sensor: the barometer {#sec:barometer}

Ride up in a lift, and your ears feel that the pressure of the air falls. Many phones have a barometer that measures it. Near the ground the pressure falls by $\rho g$ for each metre of height, where $\rho = \qty{1.2}{kg/m^3}$ is the density of the air. That is about \qty{12}{Pa} for each metre, out of about $\qty{101000}{Pa}$. The barometer has a noise of about \qty{1}{Pa}, so it gives a change of height to about \qty{10}{cm}. This error does not grow with time in the way that the drift of @eq:drift does. The weather changes the pressure too, but only by a few pascals in ten minutes.

So the two sensors are good at different things. The accelerometer is precise over a few seconds, and it shows each start and stop. The barometer is rough at each instant, but it stays right over minutes. @fig:lift-height-two-ways compares them for a simulated ride in a lift, and in @lab:lift-height you record a real one.

::: figure fig:lift-height-two-ways {fig=m1-01-lift-height-two-ways width=0.85}
A simulated ride in a lift that goes up \qty{30}{m} in \qty{17}{s}. Top: the acceleration that the phone records, with an offset of $\qty{0.02}{m/s^2}$. Bottom: the true height (solid), the height from the twice-integrated record (dashed), which drifts away, and the height from the barometer with noise of \qty{10}{cm} (points), which does not.
:::

::: simulation sim:integrate-accel (A record integrated twice) {sim=integrate-accel}
The program `sims/M1/integrate-accel` applies @eq:trapezoid twice to a sampled record. A constant offset gives @eq:drift with no error of the rule: offsets of 0.01, 0.05 and $\qty{0.10}{m/s^2}$ give 0.5, 2.5 and \qty{5.0}{m} after \qty{10}{s}, as in @fig:offset-drift. For the lift of @fig:lift-height-two-ways, sampled at \qty{100}{Hz}, the record with no error gives \qty{30.00}{m}, and the offset of $\qty{0.02}{m/s^2}$ gives \qty{36.25}{m}. With noise of $\qty{0.05}{m/s^2}$ on each sample, the first two cures above give the height back. The mean of the \qty{2}{s} at rest before the ride gives \qty{28.6}{m}, because 200 samples set the offset only to about $0.05/\sqrt{200} \approx 0.004$, in $\mathrm{m/s^2}$. The condition that the lift is at rest at the end gives \qty{29.98}{m}. With no offset, the noise at \qty{400}{Hz} moves the position by only \qty{0.045}{m} after \qty{10}{s}, against \qty{2.5}{m} for an offset of the same size. Change the sample rate with the flag `-rate`, the offset with `-offset` and the noise with `-noise`.
:::

::: check chk:sensor-data
1. A phone records at \qty{400}{Hz}. How many samples fall in a landing that lasts \qty{20}{ms}?
2. A video at 60 frames per second gives positions to \qty{1}{mm}. What is the error of a velocity from neighbouring frames?
3. A sensor has an offset of $\qty{0.02}{m/s^2}$. After \qty{30}{s}, by how much are the integrated velocity and position wrong?
4. Samples of the acceleration at steps of \qty{0.50}{s} are $0$, $1.0$ and $\qty{2.0}{m/s^2}$. Use the trapezoid rule to find the change of the velocity over the \qty{1.0}{s}.
:::

---
title: Free fall
---

Hold a ball and a sheet of paper at the same height and let them go. The ball lands first. Now crumple the paper into a tight ball and repeat: the two land together. The paper has the same mass as before, so the mass is not what slowed it. The air slowed it. Without the air, all bodies fall in the same way, and this section measures how.

## The model of free fall {#sec:model-of-free-fall}

::: model mod:free-fall (Free fall) {lean="none: an empirical model; the data of this section test it"}
A body is in **free fall** when gravity is the only force that changes its motion. Near the surface of the Earth its acceleration is the same for every body, constant and down. With the $y$ axis up,
$$ a_y = -g. $$ {#eq:free-fall}
The model assumes that the force of the air is small against the weight, and that the height changes by much less than the radius of the Earth.
:::

How large is $g$? This number, the [acceleration of free fall]{.idx}, is not the same everywhere. It is about $\qty{9.78}{m/s^2}$ at the equator and $\qty{9.83}{m/s^2}$ at the poles, at sea level [@moritz2000]. It also falls by about 0.003 percent for each \qty{100}{m} of height. This book uses $g = \qty{9.81}{m/s^2}$ when it names no place. Chapter 3 says what a force is, and Chapter 11 says why $g$ is the same for every body.

@fig:free-fall-strobe shows a dropped ball at equal steps of time. The gaps grow, because the velocity grows by the same amount in each step.

::: figure fig:free-fall-strobe {fig=m1-01-free-fall-strobe width=0.7}
A ball dropped from rest, drawn every \qty{0.1}{s} for \qty{0.5}{s}. The distances from the start are $\tfrac12 g t^2$: 4.9, 19.6, 44.1, 78.5 and \qty{122.6}{cm}. The velocity (left arrows) grows by $\qty{0.98}{m/s}$ in each step. The acceleration (right arrows) is the same at each point.
:::

Is the acceleration then $g$ or $-g$? The symbol $g$ is a positive number, the size of the acceleration. The acceleration itself points down, so its sign depends on your axis. With the axis up it is $a_y = -g$. With the axis down, as for the distance fallen $d$ in @sec:velocity, it is $+g$.

## Falls and throws {#sec:falls-and-throws}

How long does a phone take to fall from your hand? We need no new equations for this. Free fall is a motion with constant acceleration, so @der:constant-acceleration applies with $a = -g$ and $y$ for $x$:
$$ v_y = v_{0y} - g t, \qquad y = y_0 + v_{0y} t - \tfrac12 g t^2, \qquad v_y^2 = v_{0y}^2 - 2 g (y - y_0). $$ {#eq:free-fall-equations}

Let the phone slip from a hand \qty{1.0}{m} above the floor. It starts from rest, so $v_{0y} = 0$, and it lands when $y - y_0 = -\qty{1.0}{m}$. The second equation gives the time of the fall, $t = \sqrt{2h/g} = \qty{0.45}{s}$, with $h$ the height. The third gives the speed at the floor, $\sqrt{2gh} = \qty{4.4}{m/s}$, or \qty{16}{km/h}. Half a second is so short that your hand cannot catch the phone once it has left your fingers.

::: example ex:throw-up (A ball thrown up)
You throw a ball straight up at \qty{12}{m/s}. How high does it go, when does it reach the top, and when does it come back to your hand?

Take $y_0 = 0$ at the hand. At the top the velocity is zero for an instant. The first equation of @eq:free-fall-equations gives $0 = \qty{12}{m/s} - g t$, so $t = \qty{12}{m/s} / \const{g} = \qty{1.22}{s}$. The third gives the height, $y = v_{0y}^2 / 2g = (144/19.62)\ \mathrm{m} = \qty{7.34}{m}$. The ball is back at the hand when $y = 0$, so $(\qty{12}{m/s})\,t - \tfrac12 g t^2 = 0$, and $t = 2 \times \qty{12}{m/s} / \const{g} = \qty{2.45}{s}$. Then $v_y = \qty{12}{m/s} - \const{g} \times \qty{2.45}{s} = -\qty{12}{m/s}$. The ball comes back at the speed at which it left, and the way up takes as long as the way down.
:::

@fig:ball-up-down-graphs draws the throw, and it gives the full answer to the question of the opening. At the top, $v_y = 0$ and $a_y = -\const{g}$. The acceleration is the same at each point of the flight: on the way up, at the top and on the way down. So the $v$-$t$ graph is one straight line. It goes through zero at the top without a bend, and its slope there is $-g$, as everywhere else. @mis:zero-at-the-top discusses this common mistake.

::: figure fig:ball-up-down-graphs {fig=m1-01-ball-up-down-graphs width=0.85}
The ball of @ex:throw-up. The height is a parabola with its top at \qty{7.34}{m} and \qty{1.22}{s}. The velocity is a straight line that crosses zero at the top. The acceleration is $-\const{g}$ for the whole flight, also at the top, where the dashed line crosses the three graphs.
:::

## Dimensions and estimates {#sec:dimensions-and-estimates}

Does a heavy body fall faster than a light one? You can answer before you solve any equation. The time of a fall can depend on the height $h$, on $g$ and on the mass $m$. Their dimensions are a length L, a length per time squared $\mathrm{L\,T^{-2}}$, and a mass M. The answer is a time, so it must come out as T. The ratio $h/g$ has the dimension $\mathrm{T^2}$, so $\sqrt{h/g}$ is a time. Neither $h$ nor $g$ has a mass in it that could cancel an M, so $m$ cannot appear. What is left is
$$ t = C \sqrt{h/g}, $$
with a number $C$ that dimensions cannot give. This is what [dimensional analysis]{.idx} can do: it gives the form of a law, but not the number. The equations of @sec:falls-and-throws give $C = \sqrt{2}$.

So in a vacuum a hammer and a feather must fall together. In 1971 the astronaut David Scott did the test on the Moon, where there is no air, during [Apollo 15]{.idx}. He let a hammer and a falcon feather go from the same height, and they reached the ground at the same instant. On the Moon $g$ is about $\qty{1.62}{m/s^2}$, so a fall of \qty{1.6}{m} takes $\sqrt{2 \times 1.6/1.62}\ \mathrm{s} = \qty{1.4}{s}$. On the Earth the same fall takes \qty{0.57}{s}. @fig:fall-time-vs-height draws $t = \sqrt{2h/g}$ for the Earth and for the Moon.

::: figure fig:fall-time-vs-height {fig=m1-01-fall-time-vs-height width=0.8}
The time of a fall from rest against the height, $t = \sqrt{2h/g}$, on the Earth and on the Moon. The points are the five mean times of @sec:measuring-g. Four times the height takes twice the time. The time does not depend on the mass, so one curve serves for each body on each world.
:::

::: estimate est:fall-ten-floors (A fall of ten floors)
A flower pot falls from a balcony on the tenth floor. Estimate the time of the fall and its speed at the ground.

A floor is about \qty{3}{m} high, so $h \approx \qty{30}{m}$. With $g \approx \qty{10}{m/s^2}$, the time is $\sqrt{2 \times 30/10}\ \mathrm{s} \approx \qty{2.4}{s}$ and the speed is $\sqrt{2 \times 10 \times 30}\ \mathrm{m/s} \approx \qty{24}{m/s}$, about \qty{90}{km/h}. The air makes the time a little longer and the speed a little lower.
:::

An [estimate]{.idx} uses round numbers and gives one or two significant figures. That is enough to answer a question such as "seconds or minutes?" before you measure. Each estimate in this book states its inputs, so that you can change them.

## Where air matters {#sec:where-air-matters}

The model of @mod:free-fall leaves out the air. When may you do that? It depends on how large the force of the air is beside the weight. For a steel ball \qty{2}{cm} across, after a fall of \qty{1.4}{m}, it is less than 1 percent of the weight. The air then makes the fall longer by less than 0.1 percent, and you can forget it. The flower pot of @est:fall-ten-floors falls longer and faster, so the air matters more. It makes the fall about 5 percent longer and the speed at the ground about 10 percent lower. For a sheet of paper or a feather the model fails. The air force soon equals the weight, and the body falls at a steady speed of about \qty{1}{m/s}. @fig:air-drag-falls compares the four cases. Chapter 4 adds the force of the air to the model.

::: figure fig:air-drag-falls {fig=m1-01-air-drag-falls width=0.8}
The speed of a fall from rest against time. The straight line is free fall. A steel ball stays close to the line for the whole time shown. A heavy flower pot leaves it slowly, and a sheet of paper reaches its steady speed of about \qty{1}{m/s} at once. Model curves for a force of the air that grows as the square of the speed.
:::

## Measuring g {#sec:measuring-g}

A steel ball, a table and a phone are enough to measure $g$. Harnsoongnoen and three colleagues did it in this way [@harnsoongnoen2024]. An electromagnet holds a ball \qty{9.5}{mm} across. A mechanical switch cuts the current, and the ball falls onto a table. The microphone of the phone hears the click of the switch and then the sound of the ball as it hits the table. The time between the two sounds is the time of the fall. They dropped the ball three times from each of five heights $H$, measured from the bottom of the ball to the table. This table gives their mean times and the standard deviation (SD) of each set of three.

| $H$ (m) | mean $t$ (s) | SD (s) | $g = 2H/t^2$ ($\mathrm{m/s^2}$) |
| --- | --- | --- | --- |
| 0.60 | 0.330 | 0.011 | $11.0 \pm 0.4$ |
| 0.80 | 0.392 | 0.005 | $10.4 \pm 0.2$ |
| 1.00 | 0.448 | 0.012 | $10.0 \pm 0.3$ |
| 1.20 | 0.482 | 0.002 | $10.33 \pm 0.05$ |
| 1.40 | 0.522 | 0.002 | $10.28 \pm 0.05$ |

The simple way is to use $H = \tfrac12 g t^2$ at each height, so $g = 2H/t^2$. How well do we know each result? The [standard uncertainty]{.idx} of a mean of three times is the SD divided by $\sqrt 3$. The time is squared, so its relative uncertainty counts twice:
$$ \frac{\delta g}{g} = \sqrt{\left( \frac{\delta H}{H} \right)^2 + \left( 2\,\frac{\delta t}{t} \right)^2}. $$ {#eq:uncertainty-of-g}
At \qty{1.00}{m}, $\delta t = \qty{0.012}{s}/\sqrt 3 = \qty{0.0069}{s}$, which is 1.5 percent of $t$. A height known to \qty{1}{mm} adds almost nothing, so $\delta g/g = 3.1$ percent and $g = 10.0 \pm 0.3\ \mathrm{m/s^2}$. The last column of the table gives all five results, and @fig:fall-g-per-height plots them.

::: figure fig:fall-g-per-height {fig=m1-01-fall-g-per-height width=0.8}
The value $g = 2H/t^2$ from each height of the table, with its uncertainty. The line is the local value of $g$ at the laboratory, $\qty{9.784}{m/s^2}$. All five points lie above it, and the highest point is the shortest fall.
:::

Now compare with the local value. The lab is in Thailand at a latitude of 16 degrees and a height of \qty{176}{m}, where the formula of @moritz2000 gives $g = \qty{9.784}{m/s^2}$. Each of the five values is too high, and the two best ones by about 10 times their uncertainty. Chance cannot explain this, because [random errors]{.idx key="random error"} fall on both sides of the true value. Look at the pattern: the shortest fall gives the highest value, and the two longest falls give values that agree with each other. This is the mark of a [systematic error]{.idx}, an error that is the same in each drop. Suppose each measured time is short by the same few milliseconds, or each height is long by the same few centimetres. Then the error is largest for the shortest fall, as in the figure.

Can the data find such an error for us? Write $H = \tfrac12 g t^2 + H_0$. The constant $H_0$ takes up an error of the height that is the same in each drop, for example a height from the wrong point. Then $H$ is a straight line in $t^2$, with slope $\tfrac12 g$. The constant error moves the line but does not change its slope, so it does not change $g$. A least-squares fit of the five points, each with the same weight, gives
$$ g = 9.81 \pm 0.37\ \mathrm{m/s^2}, \qquad H_0 = 5.0 \pm 3.8\ \mathrm{cm}. $$
@fig:fall-data-fit shows the fit. Its value agrees with the local $\qty{9.784}{m/s^2}$. But the uncertainty is larger than for one height, because two numbers now come from five points. The paper fits the same line and reports $\qty{9.827}{m/s^2}$.

::: figure fig:fall-data-fit {fig=m1-01-fall-data-fit width=0.8}
The height of each fall against the square of its mean time, with the uncertainty of $t^2$ as a horizontal bar. The solid line is the fit $H = \tfrac12 g t^2 + H_0$, with slope $\tfrac12 g = \qty{4.91}{m/s^2}$. The dashed line goes through the origin with the local value of $g$; the points lie 2 to \qty{7}{cm} above it.
:::

Why the same weight for each point? The SD of three drops is itself a rough number. Two of the five SDs are \qty{0.002}{s}, five times smaller than the others, and three drops cannot tell whether that is real. A fit that trusts them would hang on two points. This subsection is also a model for your own lab reports. Give a value, its uncertainty, a check of the pattern of the data, and a comparison with an independent value.

## Uncertainty and significant figures {#sec:significant-figures}

A calculator gives the result of the fit as $g = 9.8135 \pm 0.3747\ \mathrm{m/s^2}$. How many of these digits should you write down? The uncertainty is itself known only to about 40 percent: five points less two fitted numbers leave 3 degrees of freedom, and $1/\sqrt{2 \times 3} \approx 0.4$. So most of the digits mean nothing. Give the uncertainty with one or two [significant figures]{.idx}, and round the value to the same decimal place:
$$ g = 9.8 \pm 0.4\ \mathrm{m/s^2}. $$
<!-- phb:allow U008 9.807(3) is an example of the compact form of an uncertainty, not the value of g_n -->
The same rule gives $10.0 \pm 0.3$ in the table, and $10.33 \pm 0.05$ for the height of \qty{1.20}{m}. A result with too many digits claims a precision that the data do not have, and a result with no uncertainty is not a measurement. You will also meet a compact form, which puts the uncertainty of the last digits in brackets: $9.8(4)\ \mathrm{m/s^2}$ means $9.8 \pm 0.4\ \mathrm{m/s^2}$, and $9.807(3)$ means $9.807 \pm 0.003$.

The square in @eq:uncertainty-of-g also tells you how to plan a measurement. The time matters twice as much as the height, so spend your effort on the time. A hand stopwatch has an error of about \qty{0.05}{s}, which is 11 percent of a fall of \qty{1}{m} and 22 percent of $g$. The sound of the phone cuts the error to a few milliseconds, so @lab:free-fall-g uses it. @fig:timing-error shows the uncertainty of $g$ for the two kinds of timing.

::: figure fig:timing-error {fig=m1-01-timing-error width=0.8}
The relative uncertainty of $g$ from one timed fall, $2\,\delta t/t$, against the height. With a hand stopwatch ($\delta t = \qty{0.05}{s}$) it falls from 31 percent at \qty{0.5}{m} to 13 percent at \qty{3}{m}. With the sound recorded by a phone ($\delta t = \qty{0.005}{s}$) it is 10 times smaller. A higher drop helps, but only as $1/\sqrt h$.
:::

::: check chk:free-fall
1. You drop a stone into a well and hear the splash \qty{2.0}{s} later. Ignore the time of the sound and find the depth. Is the true depth larger or smaller?
2. A ball is thrown straight up at \qty{8.0}{m/s}. Find the time to the top and the height of the top above the hand.
3. One drop from $H = \qty{0.600}{m}$ lasts $t = 0.348 \pm 0.005\ \mathrm{s}$. Find $g$ with its uncertainty, with the right number of significant figures.
4. Use dimensions to show that the speed of a body at the end of a fall from rest through a height $h$ is $C\sqrt{gh}$, with $C$ a number. Find $C$ from @eq:free-fall-equations.
:::

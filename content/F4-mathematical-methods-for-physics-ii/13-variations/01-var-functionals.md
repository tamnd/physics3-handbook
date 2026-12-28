---
title: Numbers from paths
---

A map on a phone gives each route between two places a time, and it picks the route with the smallest. The time belongs to the whole route, not to any one point of it. The race of the opening asks the same kind of question about tracks. This section writes such numbers as integrals along a path, finds the time on the straight ramp, tries a family of curved tracks, and says what it means for a path to be the best.

## A number for each path

Describe a track by its depth $y(x)$ below the start, at the distance $x$ along. The track of the opening runs from $x = 0$ to $x = \qty{2.0}{m}$, with the ends fixed at $y(0) = 0$ and $y(\qty{2.0}{m}) = \qty{1.0}{m}$. A rule that gives one number for each function $y(x)$ is a *functional*. We write it with square brackets, $J[y]$, to show that the whole function goes in. Most functionals of physics are integrals of the form

$$ J[y] = \int_{x_1}^{x_2} F(x, y, y')\,\mathrm{d}x , $$ {#eq:var-functional}

where $F$ is an ordinary function of three numbers: the place $x$, the value $y$ and the slope $y'$ there.

The length of a curve is the first example. A short piece of it has $\mathrm{d}s = \sqrt{\mathrm{d}x^2 + \mathrm{d}y^2} = \sqrt{1 + y'^2}\,\mathrm{d}x$, so

$$ L[y] = \int_{x_1}^{x_2} \sqrt{1 + y'^2}\,\mathrm{d}x . $$ {#eq:var-length}

A chain is the second. Let $z(x)$ be its height and $\mu$ its mass per length. A piece $\mathrm{d}s$ has the mass $\mu\,\mathrm{d}s$ at the height $z$, and the whole chain has the energy

$$ U[z] = \mu g\int_{x_1}^{x_2} z\sqrt{1 + z'^2}\,\mathrm{d}x . $$ {#eq:var-chain-energy}

The chain hangs in the shape that makes this energy smallest for its length, and @sec:var-constraints finds it.

## The travel time of a bead

A bead slides without friction from rest at the start. When it is the depth $y$ lower, its energy gives $\tfrac12 mv^2 = mgy$, so its speed is $v = \sqrt{2gy}$, whatever the shape of the track above. It covers the piece $\mathrm{d}s$ in the time $\mathrm{d}s/v$ (@fig:var-element). The time for the whole track is

$$ T[y] = \int_0^{X} \sqrt{\frac{1 + y'^2}{2gy}}\,\mathrm{d}x . $$ {#eq:var-time}

The integrand is infinite at the start, where $y = 0$ and the bead has no speed. The integral is still finite, because the bead leaves the start at once. Near the start $y$ grows in proportion to $x$, or faster, and $\int x^{-1/2}\,\mathrm{d}x$ is finite at $x = 0$.

::: figure fig:var-element {fig=f4-13-element width=0.7}
A track described by its depth $y(x)$ below the start, from $x = 0$ to $x = X$. At the depth $y$ the bead has the speed $v = \sqrt{2gy}$, and it covers the short piece $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$ in the time $\mathrm{d}s/v$.
:::

::: example ex:var-straight (The time on a straight track)
*Problem.* A straight track drops \qty{1.0}{m} over \qty{2.0}{m}. Find the time of a bead from rest with @eq:var-time.

*Estimate.* The bead ends at $\sqrt{2gy} = \qty{4.43}{m/s}$. Its speed grows steadily on a straight slope, so its mean speed is half of that, and the \qty{2.24}{m} of track take about $2.24/2.21 = \qty{1.0}{s}$.

*Solution.* The track is $y = x/2$, with $y' = 0.5$ everywhere, so $1 + y'^2 = 1.25$. Then

$$ T = \int_0^{2.0} \sqrt{\frac{1.25}{2g\,(x/2)}}\,\mathrm{d}x = \sqrt{\frac{1.25}{g}}\int_0^{2.0} x^{-1/2}\,\mathrm{d}x = \sqrt{\frac{1.25}{g}}\times 2\sqrt{2.0} = \qty{1.01}{s} . $$

*Check.* Along the ramp the bead has the constant acceleration $g\sin\theta = \qty{9.81}{m/s^2}/\sqrt 5 = \qty{4.39}{m/s^2}$. It covers $\qty{2.24}{m} = \tfrac12 at^2$ in $t = \sqrt{2\times 2.24/4.39} = \qty{1.01}{s}$, the same. Inside the root of the solution, $\unit{m}/(\unit{m/s^2})$ is $\unit{s^2}$, as it should be.
:::

## Trying a family of tracks

To beat the ramp, let the track sag below it. Take the family

$$ y_a(x) = \frac{x}{2} + a\,x\,(2 - x) , $$ {#eq:var-family}

with $x$ and $y$ in metres. Each member has the right ends, and it lies the distance $a$ below the ramp at the middle. For $a = 0$ it is the ramp. Put $y_a$ into @eq:var-time, and a computer gives the integral in a moment, after the change $x = u^2$ removes the infinite start. The times fall from \qty{1.01}{s} at $a = 0$ to \qty{0.862}{s} at $a = 0.25$ and \qty{0.830}{s} at $a = 0.5$. Then they rise again, to \qty{0.881}{s} at $a = 1.0$ (@fig:var-trials). The track that sags too far drops fast, but it has too long a way to go: \qty{3.07}{m} against \qty{2.24}{m} for the ramp.

::: figure fig:var-trials {fig=f4-13-trials width=1}
The family of @eq:var-family. (a) Four tracks, $a = 0$, $0.25$, $0.5$ and $1.0$. (b) The time of a bead as a function of $a$, in seconds, with the four tracks marked. It is smallest, \qty{0.830}{s}, at $a = 0.52$, where its slope is zero. The dashed line is the time on the cycloid of @sec:var-brachistochrone, \qty{0.806}{s}, below every member of the family.
:::

The time $T(a)$ is an ordinary function of one number, and it is smallest where $\mathrm{d}T/\mathrm{d}a = 0$. That is at $a = 0.52$, with the time \qty{0.830}{s}. But the family holds only one kind of curve. The best member of a family is the best among those curves only, and a curve of another shape may do better. The cycloid of @sec:var-brachistochrone, the curve of the opening, takes \qty{0.806}{s}. To find the best curve of all, we must let every curve compete.

## Stationary paths

Let every curve compete in the same way. Start from any path $y(x)$, and pick a change $\eta(x)$ that is zero at both ends, so that every changed path still joins the same two points. The paths $y + \varepsilon\eta$ give the numbers

$$ J(\varepsilon) = J[y + \varepsilon\eta] , $$ {#eq:var-j-eps}

an ordinary function of the one number $\varepsilon$. For a fixed $\eta$ this is a family like the one above, with $y$ as its member at $\varepsilon = 0$.

A path $y$ for which $\mathrm{d}J/\mathrm{d}\varepsilon = 0$ at $\varepsilon = 0$, for every change $\eta$ that is zero at both ends, is a **stationary path** of the functional $J$.

On a stationary path a small change of size $\varepsilon$ changes $J$ only by an amount of order $\varepsilon^2$. A path of least $J$ is stationary, since a slope in any direction would lower $J$ on one side. A path of greatest $J$ is stationary too, and so is a saddle, where some changes raise $J$ and others lower it. The best parabola of @fig:var-trials is stationary for the one change $\eta = x(2 - x)$ that the family allows. It is not a stationary path, because other changes, toward the cycloid, still lower the time at first order.

Each functional has its own stationary paths. For the length @eq:var-length, the straight ramp is the shortest track, \qty{2.24}{m}. For the time @eq:var-time it is the slowest of the tracks we tried. The shortest path and the fastest path answer two different questions, and they need not be the same curve.

::: check chk:var-functionals
1. A curve is given in polar coordinates as $r(\theta)$. Use $\mathrm{d}s^2 = \mathrm{d}r^2 + r^2\,\mathrm{d}\theta^2$ to write its length as a functional.
2. A straight track drops $h$ over the distance $X$ along. Use @eq:var-time to show that a bead from rest takes $T = \sqrt{2(X^2 + h^2)/(gh)}$.
3. Why must the change $\eta$ be zero at both ends? Say what a change that moves the end would mean for the race.
:::

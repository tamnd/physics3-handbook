---
title: Exercises
---

## Programs, functions and types

::: exercise exr:gop-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) How many digits of a number printed by a program that compiles and runs do you trust? (b) Does the ball stepped by Euler's method with $\Delta t = 0.1$ s land early or late, and by how much? (c) What tolerance should a test of a computed landing time use?
:::

::: exercise exr:gop-drop-heights {level=1 kind=computation}
Change the program of @sec:gop-first-program so that it loops over the heights 1, 5, 20 and 45 m. It should print one line for each, with the height, the time and the speed. (a) What does it print? (b) Which law links the four times, and how does the output show it?
:::

::: exercise exr:gop-half {level=1 kind=computation}
A student writes `y := h - 1/2*g*t*t` in Go, with `h`, `g` and `t` of type `float64`. (a) The program compiles. What value does `y` get, and why? (b) Give two ways to write the line correctly. (c) Would the same line in a language that divides integers to a decimal give the right answer?
:::

::: exercise exr:gop-steps-by-hand {level=1 kind=computation}
Step the drop of 20 m with $\Delta t = 0.5$ s by @eq:gop-euler, by hand or with a calculator. (a) List $t_n$, $y_n$ and $v_n$ until the height is below the ground. (b) Find the landing time $t_\mathrm{L}$ by the interpolation of `Land`. (c) Check that the error lies in the window of @eq:gop-bound.
:::

::: exercise exr:gop-euler-path {level=2 kind=derivation}
(a) Show from @eq:gop-euler that $v_n = -g t_n$ for every $n$. (b) Show by induction that $y_n = h - g t_n (t_n - \Delta t)/2$, and complete the square to get @eq:gop-euler-path. (c) The exact velocity at $t_n$ is also $-g t_n$. Why are the heights of the steps nonetheless wrong?
:::

::: exercise exr:gop-feet {level=2 kind=computation}
An altimeter reports in feet and a model works in metres. (a) Write two defined types, `Metre` and `Foot`, and a method that converts a `Foot` to a `Metre`, with 1 ft = 0.3048 m exactly. (b) Write a test that checks 1000 ft against 304.8 m. What tolerance fits, and why is it not zero? (c) Which line of a program would the compiler now refuse?
:::

## Packages and files

::: exercise exr:gop-moon {level=1 kind=computation}
Run `go run ./F5/fallcsv -h 20 -dt 0.1 -g 1.62` for a drop on the Moon. (a) How many states does the file hold, and what are the last two? (b) Find the exact time of the fall and the landing time of the steps. (c) Compare the error with the one for the Earth in @ex:gop-euler-landing.
:::

::: exercise exr:gop-read-csv {level=2 kind=computation}
Write a Go program that reads the file of `fallcsv` with the package `encoding/csv` and skips the header. It should print the largest difference between the column `y_m` and the exact height $h - g t^2/2$. (a) What does it print for the file of @sec:gop-packages-output? (b) At which state does the largest difference occur, and why there? Use @eq:gop-euler-path.
:::

## Tests

::: exercise exr:gop-window {level=2 kind=computation}
Use @eq:gop-bound. (a) Give the window of the error of `Land` for the drop of 56 m from the tower with $\Delta t = 0.01$ s, in seconds. (b) A version of `Land` lands at the exact time plus $\qty{0.0049}{s}$. Does it pass the tolerance $\Delta t$? Does it pass the window? (c) Write the check of the window in Go, for one case.
:::

::: exercise exr:gop-version-c {level=2 kind=derivation}
Version C of @ex:gop-tolerance updates $v_{n+1} = v_n - g\,\Delta t$ first and then $y_{n+1} = y_n + v_{n+1}\,\Delta t$. (a) Show that its heights are $y_n = h - g t_n (t_n + \Delta t)/2$. (b) Show that it lands about $\Delta t/2$ early. (c) Explain why it passes `TestOrder`, and name a test of the chapter that it fails.
:::

::: exercise exr:gop-self-convergence {level=3 kind=derivation}
A model gives the result $x(\Delta t) = x_0 + C\,\Delta t^p + O(\Delta t^{p+1})$, where $x_0$ is unknown. (a) Show that $[x(\Delta t) - x(\Delta t/2)]/[x(\Delta t/2) - x(\Delta t/4)] \to 2^p$ as $\Delta t \to 0$. (b) For $p = 1$, show that $2x(\Delta t/2) - x(\Delta t)$ removes the leading error. (c) `Land` gives 2.0697162, 2.0447162 and 2.0321271 s for the drop of 20 m at $\Delta t = 0.1$, 0.05 and 0.025 s. Find the ratio of (a) and the estimate of (b) from the last two. Compare the estimate with $T$.
:::

::: exercise exr:gop-chord {level=3 kind=derivation}
The bound @eq:gop-bound rests on a fact about chords. (a) Let $P(t)$ have $P'' = -g$, and let $\ell(t)$ be the straight line through $(t_n, P(t_n))$ and $(t_n + \Delta t, P(t_n + \Delta t))$. Show that $P(t) - \ell(t) = (g/2)(t - t_n)(t_n + \Delta t - t)$. (b) Show that this gap is at most $g\,\Delta t^2/8$ and say where. (c) For a step longer than the fall, $h = 0.8$ m and $\Delta t = 1$ s, `Land` returns 1.081577 s. Check that the error lies in the window.
:::

## Faults, history and the lab

::: exercise exr:gop-bisect-count {level=1 kind=computation}
Use the count of @ex:gop-bisect. (a) How many runs does `git bisect` need for 20, 1000 and $10^6$ commits in doubt? (b) A suite of tests takes 3 minutes. Compare the time of bisection with that of a search one commit at a time, for 1000 commits in doubt.
:::

::: exercise exr:gop-version-a {level=2 kind=computation}
Version A of @ex:gop-tolerance returns the time of the first state at or below the ground, with no interpolation. (a) Step it by hand for $h = 0.8$ m and $\Delta t = 0.2$ s, and find what it returns. (b) Does it pass the tolerance $\Delta t$ of `TestLand` for this case? Does it pass the window of @eq:gop-bound? (c) Write a regression test for version A in Go, and say why `TestOrder` would be a poor one.
:::

::: exercise exr:gop-drop-air {level=3 kind=derivation}
The lab of @sec:gop-drop-lab leaves out the air. A phone that falls flat has $\ddot{y} = -g + k\,\dot{y}^2$ with $k = g/v_\mathrm{t}^2$, where $v_\mathrm{t}$ is its terminal speed. (a) Treat the drag as small. Put the free-fall velocity $\dot{y} = -gt$ into the drag term. Show that at the time $t$ the phone is higher than in free fall by $k g^2 t^4/12$. (b) Show that it lands later by $g^2 T^3/(12 v_\mathrm{t}^2)$. (c) Take a phone of 0.2 kg with a face of 0.15 m by 0.07 m, the drag coefficient 1.2 and air of 1.2 kg/m³. Find $v_\mathrm{t}$ and the delay for $h = 0.800$ m. State the condition under which (a) holds, and check it.
:::

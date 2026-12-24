---
title: Solutions
---

## Check yourself

::: answer chk:gop-ready
1. $y = h - g t^2/2$ and $v_y = -g t$, landing at $T = \sqrt{2h/g}$.
2. $t_{n+1} = t_n + \Delta t$ and $y_{n+1} = y_n + \Delta t\,f(t_n, y_n)$.
3. Reaching a fixed time takes $T/\Delta t$ steps. Each adds an error of order $\Delta t^2$, so together they make an error of order $\Delta t$. This holds as long as the errors do not grow from step to step.
4. By at most $M\delta^2/2$, the Lagrange form of the remainder.
:::

::: answer chk:gop-first
1. `time 1.010 s, speed 9.90 m/s`, since $T = \qty{1.009810}{s}$ and $v = \qty{9.902853}{m/s}$.
2. `19.81` and `19.8057`.
3. It gives 3.5. The constant `7.0` is a floating-point number, so the division is done in floating point.
:::

::: answer chk:gop-types
1. $(t, y, v) = (0, 20, 0)$, $(0.5, 20, -4.903325)$, $(1.0, 17.5483375, -9.80665)$ and $(1.5, 12.6450125, -14.709975)$, in s, m and m/s. @eq:gop-euler-path, or $y_3 = 20 - 9.80665 \times 1.5 \times 1.0/2$, gives 12.6450125 m too.
2. The new one, since `v` has already changed when the second line runs.
3. $3.0 \times 4.4482216 = \qty{13.344665}{N s}$, from `j.NewtonSeconds()`.
:::

::: answer chk:gop-packages
1. `Path`, `ErrStep` and `State`, whose names start with a capital letter.
2. The header and the line `0.0000,0.000000,0.000000`: one state, since the loop stops at once at a height that is not above the ground.
3. So that the unit travels with the number. A reader or a program that opens the file sees that the heights are in metres.
:::

::: answer chk:gop-tests
1. $5 \times 10^{-7}$ m/s, half a unit in the last decimal of `want`.
2. $T = \qty{1.009810}{s}$, so the window runs from $\qty{0.0050000}{s}$ to $0.005 + 0.0001/(8 \times 1.009810) = \qty{0.0050124}{s}$.
3. The ratios are $0.0800/0.0201 = 3.98$ and $0.0201/0.0050 = 4.02$, close to $2^2$, so the order is 2.
:::

::: answer chk:gop-debugging
1. The size is right and the sign is wrong, which points at the order of the two updates, as in version C. A wrong constant or a lost factor would change the size.
2. A small case fails for one reason, runs in a moment, and its few steps can be checked by hand. When it fails, the reader sees at once which fault came back.
3. 395 ns, the fastest, because other work on the machine can only slow a run down. Report it with the machine, the version of Go and the spread from 395 to 520 ns.
:::

::: answer chk:gop-history
1. 9 runs, since $2^8 = 256$ and $2^9 = 512$.
2. A run that fails by chance marks a good commit as bad. The search then goes into the wrong half and names the wrong commit.
3. The hash of the commit, the version of Go, the inputs with the checksums of their files, and the seed of any random numbers.
:::

::: answer chk:gop-lab
1. Each end of the run is late by up to one period, 10 ms. So the interval can be off by up to 10 ms either way.
2. A knock at rest can bring a reading or two below the threshold before the drop. A bounce on the cushion can do the same after it. The fall is the longest run.
3. $u(T) = T\,u(h)/(2h) = 0.403924 \times 0.001/1.6 = \qty{0.25}{ms}$.
:::

## Programs, functions and types

::: answer exr:gop-predict-check
(a) None until a test confirms them; a running program can be wrong in every digit. (b) Late, by about half a step: $e = \qty{0.050096}{s}$. (c) A tolerance from the error of the method: the window of @eq:gop-bound, or $\Delta t$ as a looser check.
:::

::: solution exr:gop-predict-check
(a) The compiler checks the grammar and the types, not the physics. @sec:gop-first-program shows a program whose number is right because it matches a hand calculation, and @ex:gop-tolerance shows three faulty programs that run without complaint. (b) @eq:gop-euler-path puts the heights of the steps on the exact parabola delayed by $\Delta t/2$, so the ball lands late. @ex:gop-euler-landing finds 2.069716 s against 2.019620 s. (c) A tolerance of $10^{-12}$ s fails correct code and a tolerance of 1 s passes faulty code. The size of the error of the method, from @eq:gop-bound, sets the right one.
:::

::: answer exr:gop-drop-heights
(a) `1.0 m: time 0.452 s, speed 4.43 m/s`, then 1.010 s and 9.90 m/s, 2.020 s and 19.81 m/s, 3.029 s and 29.71 m/s. (b) $T \propto \sqrt{h}$: four times the height doubles the time.
:::

::: solution exr:gop-drop-heights
(a) Put the body of `main` inside the loop `for _, h := range []float64{1, 5, 20, 45} {`, declare `g` before the loop, and print `h` with `%.1f`. The exact values are $T = 0.451601$, 1.009810, 2.019620 and $\qty{3.029430}{s}$, and $v = 4.428691$, 9.902853, 19.805706 and $\qty{29.708559}{m/s}$. (b) From 5 m to 20 m the time doubles, from 1.010 to 2.020 s. From 5 m to 45 m it triples, to 3.029 s. The speed follows the same law, $v = gT$.
:::

::: answer exr:gop-half
(a) $y = h$: the constant `1/2` is a division of integers and gives 0. (b) `0.5*g*t*t` or `g*t*t/2`. (c) Yes: there `1/2` is 0.5.
:::

::: solution exr:gop-half
(a) Go evaluates `1/2` before it meets `g`. Both are integer constants, so the division is of integers and gives 0. The product `0*g*t*t` is then 0.0, and the line compiles because a constant 0 can become a `float64`. (b) Write a floating-point constant, `0.5*g*t*t`, or put the division last, `g*t*t/2`, where the left side is already a `float64`. (c) A language in which `/` always gives a decimal, such as Python 3, computes 0.5 and the right height. Neither habit is safe across languages. A test of the height should catch the fault: for $t = T$ it should give 0, and this line gives $h$.
:::

::: answer exr:gop-steps-by-hand
(a) $(2.0, 5.290025, -19.6133)$ is the last state above the ground, and the next height is $\qty{-4.516625}{m}$. (b) $t_\mathrm{L} = \qty{2.269716}{s}$. (c) $e = \qty{0.250096}{s}$, within the window from 0.25 to 0.265473 s.
:::

::: solution exr:gop-steps-by-hand
(a) The first four states are those of @chk:gop-types. Then $(2.0, 5.290025, -19.6133)$, and the next height is $5.290025 - 19.6133 \times 0.5 = \qty{-4.516625}{m}$. (b) $t_\mathrm{L} = 2.0 + 5.290025/19.6133 = 2.0 + 0.269716 = \qty{2.269716}{s}$. (c) $e = 2.269716 - 2.019620 = \qty{0.250096}{s}$. The window of @eq:gop-bound runs from $\Delta t/2 = 0.25$ s to $0.25 + 0.25/(8 \times 2.019620) = \qty{0.265473}{s}$, and the error lies near its lower end.
:::

::: answer exr:gop-euler-path
(a) $v_n = -g\,n\,\Delta t = -g t_n$. (b) The step adds $v_n\,\Delta t = -g t_n\,\Delta t$, which carries the formula from $n$ to $n + 1$. (c) Each step moves the ball at the velocity of its start, which is too slow by up to $g\,\Delta t$ during the step.
:::

::: solution exr:gop-euler-path
(a) $v_0 = 0$ and each step subtracts $g\,\Delta t$, so after $n$ steps $v_n = -g n\,\Delta t = -g t_n$. (b) The formula holds for $n = 0$, where $y_0 = h$. If it holds for $n$, then $y_{n+1} = h - g t_n (t_n - \Delta t)/2 - g t_n\,\Delta t = h - g t_n (t_n + \Delta t)/2$. With $t_{n+1} = t_n + \Delta t$ this is $h - g t_{n+1} (t_{n+1} - \Delta t)/2$. Expanding, $t_n (t_n - \Delta t) = (t_n - \Delta t/2)^2 - \Delta t^2/4$, which gives @eq:gop-euler-path. (c) During the step from $t_n$ the true speed grows from $g t_n$ to $g t_{n+1}$, but the step uses $g t_n$ throughout. The ball falls short by $g\,\Delta t^2/2$ in each step. After $n$ steps the shortfalls add to $g t_n\,\Delta t/2$, the gap between the parabola and the dots of @fig:gop-euler-steps.
:::

::: answer exr:gop-feet
(a) `type Metre float64`, `type Foot float64` and `func (f Foot) Metres() Metre { return Metre(float64(f) * 0.3048) }`. (b) A tolerance near $10^{-12}$ m; 0.3048 has no exact binary form. (c) Any line that adds, subtracts or compares a `Metre` and a `Foot`.
:::

::: solution exr:gop-feet
(a) The two types and the method are as in the answer, with a doc comment on each, as in `examples/F5/units`. (b) The test computes `Foot(1000).Metres()` and compares it with 304.8. A `float64` holds 0.3048 and 304.8 only to about 16 digits, so the product may differ from 304.8 in the last digit. Chapter 2 explains why. A tolerance of $10^{-12}$ m is far above that and far below any real fault. (c) A line such as `alt + 100*units.Foot(1)` with `alt` a `Metre`, or a call that passes a `Foot` where a `Metre` is expected. The compiler refuses it with a message of mismatched types.
:::

## Packages and files

::: answer exr:gop-moon
(a) 52 states; the last two are `5.0000,0.155000,-8.100000` and `5.1000,-0.655000,-8.262000`. (b) $T = \qty{4.969040}{s}$ and $t_\mathrm{L} = \qty{5.019136}{s}$. (c) $e = \qty{0.050096}{s}$, the same half step as on the Earth.
:::

::: solution exr:gop-moon
(a) The flag `-g` replaces the field. The steps reach $(5.0, 0.155, -8.1)$ and then go below the ground, so the file holds the states $n = 0$ to 51. (b) $T = \sqrt{40/1.62} = \qty{4.969040}{s}$, and the interpolation gives $5.0 + 0.155/8.1 = \qty{5.019136}{s}$. (c) $e = 0.050096$ s on the Moon and on the Earth alike, to six decimals. @eq:gop-bound says why: the error is half a step whatever the field, plus at most $\Delta t^2/(8T)$. The fall takes longer on the Moon, so the steps are more, but each step is still delayed by the same half step.
:::

::: answer exr:gop-read-csv
(a) 1.029698 m. (b) At the last state, $t = 2.1$ s, since the gap $g t_n\,\Delta t/2$ grows with time.
:::

::: solution exr:gop-read-csv
(a) Open the file with `os.Open`, read all rows with `csv.NewReader(f).ReadAll()`, skip the first row, and parse the first two fields of each row with `strconv.ParseFloat`. Compare each height with $20 - 9.80665\,t^2/2$. At $t = 2.1$ s the exact height is $-1.623663$ m and the file gives $-0.593965$ m, a gap of 1.029698 m. (b) @eq:gop-euler-path, or @exr:gop-euler-path, gives the gap $g t_n\,\Delta t/2 = 9.80665 \times 2.1 \times 0.1/2 = \qty{1.029698}{m}$ at the last state. The gap grows in proportion to the time, so the last state has the largest.
:::

## Tests

::: answer exr:gop-window
(a) From 0.0050000 to $\qty{0.0050037}{s}$. (b) It passes the tolerance $\Delta t$ and fails the window. (c) `if e := got - want; e < dt/2 || e > dt/2+dt*dt/(8*want) {` followed by `t.Errorf`.
:::

::: solution exr:gop-window
(a) $T = \sqrt{112/9.80665} = \qty{3.379471}{s}$, so the window runs from $\Delta t/2 = \qty{0.005}{s}$ to $0.005 + 0.0001/(8 \times 3.379471) = \qty{0.0050037}{s}$. (b) $0.0049 < 0.01$, so it passes the tolerance $\Delta t$. It lies below $\Delta t/2$, outside the window, so the window catches it. (c) In a test function, set `got := Land(56, gn, dt)` and `want := FallTime(56, gn)`. Then the line of the answer checks both ends of @eq:gop-bound. Its message should print `e` and the two ends.
:::

::: answer exr:gop-version-c
(a) The step adds $v_{n+1}\,\Delta t = -g t_{n+1}\,\Delta t$. (b) Its heights lie on the exact parabola moved earlier by $\Delta t/2$. (c) Its error is $-\Delta t/2$, which halves with the step; it fails `TestBound`.
:::

::: solution exr:gop-version-c
(a) The velocities are still $v_n = -g t_n$. Now $y_{n+1} = y_n - g t_{n+1}\,\Delta t$, so $y_n = h - g\,\Delta t^2 (1 + 2 + \dots + n) = h - g t_n (t_n + \Delta t)/2$. (b) Completing the square, $y_n = h + g\,\Delta t^2/8 - (g/2)(t_n + \Delta t/2)^2$. That is the exact parabola moved earlier by $\Delta t/2$ and raised by $g\,\Delta t^2/8$, so the ball lands about half a step early. @ex:gop-tolerance finds $e = \qty{-0.005000}{s}$ for $\Delta t = 0.01$ s. (c) An error of $-\Delta t/2$ halves when the step halves, so the ratios of `TestOrder` are near 2. `TestBound` asks for $e \ge \Delta t/2$, and version C fails it.
:::

::: answer exr:gop-self-convergence
(a) Both differences are $C\,\Delta t^p (1 - 2^{-p})$ times $1$ and $2^{-p}$, to leading order. (b) The terms $C\,\Delta t$ cancel. (c) The ratio is 1.986; the estimate is 2.0195380 s, $\qty{8.2e-5}{s}$ below $T$.
:::

::: solution exr:gop-self-convergence
(a) $x(\Delta t) - x(\Delta t/2) = C\,\Delta t^p (1 - 2^{-p}) + O(\Delta t^{p+1})$, and halving every step gives $x(\Delta t/2) - x(\Delta t/4) = C\,\Delta t^p\,2^{-p}(1 - 2^{-p}) + O(\Delta t^{p+1})$. The ratio tends to $2^p$, and $x_0$ has dropped out. (b) $2x(\Delta t/2) - x(\Delta t) = 2x_0 + C\,\Delta t - x_0 - C\,\Delta t + O(\Delta t^2) = x_0 + O(\Delta t^2)$. This is Richardson's extrapolation. (c) $(2.0697162 - 2.0447162)/(2.0447162 - 2.0321271) = 0.0250000/0.0125891 = 1.986$, so $p = 1$. The estimate $2 \times 2.0321271 - 2.0447162 = \qty{2.0195380}{s}$ lies $\qty{8.2e-5}{s}$ below $T = \qty{2.0196200}{s}$. The run at 0.025 s by itself was off by 0.0125 s, about 150 times more.
:::

::: hint exr:gop-self-convergence
Write out $x(\Delta t)$, $x(\Delta t/2)$ and $x(\Delta t/4)$ with the leading term only, and subtract.
:::

::: answer exr:gop-chord
(a) $P - \ell$ has second derivative $-g$ and vanishes at both ends of the step. (b) At most $g\,\Delta t^2/8$, at the middle of the step. (c) $T = \qty{0.403924}{s}$ and $e = \qty{0.677653}{s}$, within the window from 0.5 to 0.809464 s.
:::

::: solution exr:gop-chord
(a) $\ell$ is a straight line, so $(P - \ell)'' = -g$. A quadratic with second derivative $-g$ that vanishes at $t_n$ and $t_n + \Delta t$ is $(g/2)(t - t_n)(t_n + \Delta t - t)$. (b) The product $(t - t_n)(t_n + \Delta t - t)$ of two numbers with the sum $\Delta t$ is largest when they are equal, at the middle of the step. There it is $\Delta t^2/4$, so the gap is $g\,\Delta t^2/8$. (c) $T = \sqrt{1.6/9.80665} = \qty{0.403924}{s}$. The first step leaves the ball at 0.8 m, since it starts at rest. The second would take it to $0.8 - 9.80665 = \qty{-9.00665}{m}$, so $t_\mathrm{L} = 1 + 0.8/9.80665 = \qty{1.081577}{s}$ and $e = \qty{0.677653}{s}$. The window runs from 0.5 s to $0.5 + 1/(8 \times 0.403924) = \qty{0.809464}{s}$. The bound holds even for a step longer than the whole fall.
:::

::: hint exr:gop-chord
The difference $P - \ell$ is a quadratic in $t$ that is zero at both ends of the step. Write it as a product of two factors.
:::

## Faults, history and the lab

::: answer exr:gop-bisect-count
(a) 5, 10 and 20 runs. (b) 30 minutes against up to 2997 minutes, about 50 hours.
:::

::: solution exr:gop-bisect-count
(a) The number of runs is the least $k$ with $2^k \ge N$. For $N = 20$, $2^5 = 32$ and $2^4 = 16$, so 5 runs. For $N = 1000$, $2^{10} = 1024$, so 10 runs. For $N = 10^6$, $2^{20} = 1\,048\,576$, so 20 runs. (b) Bisection takes $10 \times 3 = 30$ minutes. One commit at a time takes up to 999 runs, since the last commit is known to fail, and $999 \times 3 = 2997$ minutes, about 50 hours.
:::

::: answer exr:gop-version-a
(a) It returns 0.6 s against $T = \qty{0.403924}{s}$. (b) Its error of 0.196076 s passes the tolerance of 0.2 s and fails the window from 0.1 to 0.112379 s. (c) Test the window for this case; the ratios of `TestOrder` jump about and fail by chance, not by design.
:::

::: solution exr:gop-version-a
(a) The states are $(0, 0.8, 0)$, then $(0.2, 0.8, -1.96133)$, then $(0.4, 0.407734, -3.92266)$, then $(0.6, -0.376798, -5.88399)$, in s, m and m/s. The first state at or below the ground is at 0.6 s. (b) $T = \sqrt{1.6/9.80665} = \qty{0.403924}{s}$, so $e = \qty{0.196076}{s}$. That is less than $\Delta t = \qty{0.2}{s}$, so the tolerance passes. The window of @eq:gop-bound runs from 0.1 s to $0.1 + 0.04/(8 \times 0.403924) = \qty{0.112379}{s}$, so the window fails. (c) Copy `TestLateLanding` and give it both ends of the window: with `T := FallTime(h, gn)`, fail when `e < dt/2 || e > dt/2+dt*dt/(8*T)`, for $h = 0.8$ m and $\Delta t = 0.2$ s. Name the fault in its comment. The error of version A depends on where the ground falls inside the last step, so the ratios of `TestOrder` jump between 1.000 and 3.323. It fails `TestOrder` only because some ratio happens to leave the band around 2. A regression test should fail for the reason it names.
:::

::: answer exr:gop-drop-air
(a) The drag adds the acceleration $k g^2 t^2$, so the velocity gains $k g^2 t^3/3$ and the height $k g^2 t^4/12$. (b) Divide that height at $T$ by the speed $gT$. (c) $v_\mathrm{t} = \qty{16.1}{m/s}$ and the delay is 2.04 ms; the speed at the cushion, 3.96 m/s, is small against $v_\mathrm{t}$.
:::

::: solution exr:gop-drop-air
(a) With $\dot{y} = -gt$ the drag term is $k g^2 t^2$, upward. Integrating twice from rest, the change of velocity is $k g^2 t^3/3$ and the change of height is $k g^2 t^4/12$. (b) At the time $T$ of free fall the phone is still $k g^2 T^4/12$ above the cushion. It moves at the speed $gT$, so it needs $\delta T = k g T^3/12 = g^2 T^3/(12 v_\mathrm{t}^2)$ more. (c) At the terminal speed the drag $\tfrac12 \rho C_\mathrm{d} A v_\mathrm{t}^2$ equals $mg$, so $v_\mathrm{t} = \sqrt{2mg/(\rho C_\mathrm{d} A)} = \sqrt{2 \times 0.2 \times 9.80665/(1.2 \times 1.2 \times 0.0105)} = \qty{16.107}{m/s}$. With $T = \qty{0.403924}{s}$, $\delta T = 9.80665^2 \times 0.403924^3/(12 \times 16.107^2) = \qty{2.04}{ms}$. The step (a) needs the drag to be small against the weight, that is $\lvert \dot{y} \rvert \ll v_\mathrm{t}$. The phone reaches $\sqrt{2gh} = \qty{3.96}{m/s}$, where the drag is $(3.96/16.107)^2 = 0.06$ of the weight, so the estimate holds to a few percent.
:::

::: hint exr:gop-drop-air
The drag term is small, so in it you may use the velocity of free fall. Integrate the extra acceleration twice, then ask how long the phone needs to cover the extra height.
:::

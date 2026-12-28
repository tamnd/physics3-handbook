---
title: Solutions
---

## Check yourself

::: answer chk:ode-ready
1. With $v = y'$: $y' = v$ and $v' = -y$.
2. $y(0.1) \approx 1 + 0.1 \times (-2) = 0.8$. The exact value is $e^{-0.2} = 0.81873$, so the step is $0.0187$ too low.
3. $f(t + h, y + k) \approx f(t, y) + h\,\partial f/\partial t + k\,\partial f/\partial y$.
4. $q = a(1 - e) = 2.2 \times 0.15$ au $= 0.33$ au.
:::

::: answer chk:ode-first-order
1. The state is $(y, y', y'')$. With $y_1 = y$, $y_2 = y'$ and $y_3 = y''$: $y_1' = y_2$, $y_2' = y_3$ and $y_3' = -y_1 y_3$.
2. $|y|$ does, with $L = 1$, since $\bigl||a| - |b|\bigr| \le |a - b|$. $\sqrt{|y|}$ does not: its slope $1/(2\sqrt{|y|})$ has no bound near 0.
3. Each step multiplies $y$ by $1 - 0.5 = 0.5$, so $y(2) \approx 0.5^4 = 0.0625$. The exact value is $e^{-2} = 0.13534$, more than twice as large.
:::

::: answer chk:ode-runge-kutta
1. $k_1 = -2$, the midpoint value is $1 - 0.05 \times 2 = 0.9$, and $k_2 = -1.8$. So $y(0.1) \approx 1 - 0.18 = 0.82$. Euler's step gives 0.8, and $e^{-0.2} = 0.81873$. The error falls from $-0.0187$ to $+0.0013$.
2. The ratio is $3.2 \times 10^{-5}/2.0 \times 10^{-6} = 16 = 2^4$, so the order is 4.
3. $y_{n+1} = y_n + h f(t_n + h/2)$, the midpoint rule for $\int f\,\mathrm{d}t$ over the step.
:::

::: answer chk:ode-adaptive
1. By @eq:ode-doubling the error of 1.000310 is about $(1.000250 - 1.000310)/15 = -4.0 \times 10^{-6}$. The corrected value is $1.000310 + 0.000004 = 1.000314$.
2. No, since $3.2 \times 10^{-9} > 10^{-10}$. The step is tried again with $h_\mathrm{new} = 0.9 \times 2 \times (1/32)^{1/5}$ days $= 0.9$ days.
3. By $2^{1/5} = 1.15$, since the steps go as $\mathrm{Tol}^{-1/5}$.
:::

::: answer chk:ode-stiff
1. Euler's method: $h \le 2/50 = 0.04$ s. RK4: $h \le 2.785/50 = 0.0557$ s.
2. Euler's method gives $1 - 10 = -9$, and the implicit step $1/(1 + 10) = 0.0909$. The exact value is $e^{-10} = 4.54 \times 10^{-5}$. Both are far off, but only the implicit step keeps the sign and decays.
3. No. To follow a solution that changes within 1 μs over 5 μs, any method needs steps well below 1 μs, for accuracy. Stability does not set the step, so the system is not stiff.
:::

::: answer chk:ode-comet
1. $6.57 \times 10^{-6}/3.53 \times 10^{-4} = 1.86$ percent. Next come Venus with $2.75 \times 10^{-8}$ and Saturn with $2.49 \times 10^{-8}$, 240 times less than Jupiter.
2. $A_1 \times 20.04 = 8.711928501725 \times 10^{-11} \times 20.04 = 1.746 \times 10^{-9}\ \mathrm{m/s^2}$.
3. $114/37.11 = 3.1$ s. At 69.42 km/s the same delay is $3.07 \times 69.42 = 214$ km.
:::

## Systems and Euler's method

::: answer exr:ode-predict-check
(a) 12.09 au from the Sun, out beyond Saturn. (b) By about 16, from 13.4 to 15.7 on the oscillator and from 18.3 to 16.3 on the orbit. (c) About 76 times. (d) $7.63 \times 10^6$ steps, set by polonium.
:::

::: solution exr:ode-predict-check
(a) The table of `ExampleEuler_orbit` gives 12.089 au for 1207 steps of 0.9998 days. Near perihelion each step follows the tangent, a straight line, while the true path curves towards the Sun. The comet lands farther out and too fast for that place, so the energy of its orbit grows at every step, as on the oscillator. Its orbit swells, and it ends far out.

(b) On the oscillator the ratios of successive errors are 13.45 at first and 15.74 at the end. On the orbit they are 18.3, 17.2, 16.6 and 16.3. Both tend to $16 = 2^4$, the order of RK4.

(c) With $\mathrm{Tol} = 10^{-10}$ the steps run from 0.374 days to 28.41 days. The ratio is 76, close to the 80 of the third choice.

(d) By @ex:ode-stiff-limit, $7.63 \times 10^6$ steps of at most $4.7167 \times 10^{-4}$ s, the third choice. Polonium sets the number, though it reaches its fixed ratio to bismuth within 5 ms. Bismuth by itself would allow steps of seconds.
:::

::: answer exr:ode-drag
(a) $x' = v_x$, $z' = v_z$, $v_x' = -(k/m)|\mathbf{v}|v_x$ and $v_z' = -g - (k/m)|\mathbf{v}|v_z$. (b) $x = z = 1.0$ m, $v_x = 9.8586$ m/s and $v_z = 8.8776$ m/s. (c) Without drag $v_z = 9.019$ m/s, so the drag takes off 0.141 m/s.
:::

::: solution exr:ode-drag
(a) The state is $(x, z, v_x, v_z)$. The positions change at the rates $v_x$ and $v_z$. The velocity changes at the rate of the acceleration, gravity plus drag. The drag points against $\mathbf{v}$ and has the size $(k/m)|\mathbf{v}|^2$.

(b) At the start $|\mathbf{v}| = \sqrt{200} = 14.1421$ m/s, so $(k/m)|\mathbf{v}| = 0.141421\ \mathrm{s^{-1}}$. The accelerations are $a_x = -0.141421 \times 10 = -1.41421\ \mathrm{m/s^2}$ and $a_z = -9.81 - 1.41421 = -11.22421\ \mathrm{m/s^2}$. One step of 0.1 s gives $x = 0.1 \times 10 = 1.0$ m and $z = 1.0$ m. The velocity becomes $v_x = 10 - 0.141421 = 9.85858$ m/s and $v_z = 10 - 1.122421 = 8.87758$ m/s.

(c) Without drag $v_z = 10 - 0.981 = 9.019$ m/s. The drag lowers $v_z$ by a further 0.141 m/s. The positions after the first step are the same in both cases. Euler's method moves them with the velocity at the start of the step, before the drag has acted.
:::

::: answer exr:ode-blowup
(a) $y = 1/(1 - t)$, infinite at $t = 1$. (b) $|a^2 - b^2| = |a + b|\,|a - b| \le 2Y|a - b|$. The theorem gives a solution only on an interval, and the solution leaves every bounded region. (c) The values do not settle as $h$ shrinks, so they approximate nothing.
:::

::: solution exr:ode-blowup
(a) Write $\mathrm{d}y/y^2 = \mathrm{d}t$ and integrate: $-1/y = t + C$. The start $y(0) = 1$ gives $C = -1$, so $y = 1/(1 - t)$. It becomes infinite as $t \to 1$.

(b) For $|a| \le Y$ and $|b| \le Y$, $|a + b| \le 2Y$, so $|a^2 - b^2| \le 2Y|a - b|$. The condition holds on every bounded region, but with a constant that grows with the region. The theorem then gives a solution on some interval, and says nothing about its length. Here the solution passes every bound $Y$ before $t = 1$, so no single region contains it up to $t = 1$.

(c) A tenfold shorter step multiplies $y(1)$ by about 5 and then by about 6. The values grow without limit, as the true solution does near $t = 1$. None of them is an approximation to $y(1)$, which does not exist. A program can notice by halving the step and comparing: here the two results differ by a large factor, not by a small fraction. An adaptive step, as in @sec:ode-adaptive, would shrink without end as $t$ nears 1.
:::

::: answer exr:ode-euler-energy
(a) The amplitude grows by $\sqrt{1 + h^2}$ per step, and there are $T/h$ steps. (b) $h \le 3.17 \times 10^{-4}$, about 198,000 steps. (c) $h \le 0.47$, about 134 steps.
:::

::: solution exr:ode-euler-energy
(a) By @eq:ode-euler-growth the square of the amplitude grows by $1 + h^2$ per step, so the amplitude grows by $(1 + h^2)^{1/2}$. Over $T/h$ steps the factor is $(1 + h^2)^{T/(2h)}$. Its logarithm is $\tfrac{T}{2h}\ln(1 + h^2)$. For a short step $\ln(1 + h^2) \approx h^2$, so the logarithm is close to $hT/2$, and the factor close to $e^{hT/2}$.

(b) The growth stays below 1 percent if $hT/2 \le \ln 1.01 = 0.0099503$. With $T = 20\pi = 62.832$, this needs $h \le 2 \times 0.0099503/62.832 = 3.167 \times 10^{-4}$. That is $62.832/(3.167 \times 10^{-4})$, about 198,000 steps.

(c) The loss over $T/h$ steps is about $(T/h)\,h^6/144 = T h^5/144$. It stays below 0.01 if $h^5 \le 1.44/62.832 = 0.022918$, that is $h \le 0.470$. That is about $62.832/0.470 = 134$ steps. A run with 134 steps ends with the amplitude 0.99043, a loss of 0.96 percent. RK4 needs about 1500 times fewer steps than Euler's method, at four slopes each.
:::

## Runge-Kutta methods

::: answer exr:ode-heun
(a) Its result agrees with the Taylor series through $h^2$. (b) $y_{n+1} = y_n + \tfrac{h}{2}\bigl(f(t_n) + f(t_n + h)\bigr)$, the trapezoid rule. (c) $k_2 = \lambda y_n(1 + z)$ gives the factor $1 + z + z^2/2$.
:::

::: solution exr:ode-heun
(a) Expand $k_2$ to the first order in $h$, as in @sec:ode-runge-kutta: $k_2 = f + h\,\partial f/\partial t + h k_1\,\partial f/\partial y + O(h^2)$, with everything at $(t_n, y_n)$. Then
$$ y_{n+1} = y_n + h f + \frac{h^2}{2}\Bigl(\frac{\partial f}{\partial t} + f\frac{\partial f}{\partial y}\Bigr) + O(h^3). $$
The exact solution has $y'' = \partial f/\partial t + f\,\partial f/\partial y$, so its Taylor series has the same terms through $h^2$. The local error is of the order $h^3$, and the method has order 2.

(b) Both slopes ignore $y$: $k_1 = f(t_n)$ and $k_2 = f(t_n + h)$. The step is the trapezoid rule for $\int f\,\mathrm{d}t$ over one panel.

(c) $k_1 = \lambda y_n$ and $k_2 = \lambda(y_n + h\lambda y_n) = \lambda y_n(1 + z)$. So $y_{n+1} = y_n + \tfrac{h\lambda y_n}{2}(2 + z) = y_n(1 + z + z^2/2)$. The midpoint method gives the same factor, since both agree with $e^z$ through $z^2$ and have only two slopes.
:::

::: answer exr:ode-rk4-stability
(a) $z = -2.785$. (b) $|R(ih)|^2 = 1 - h^6/72 + h^8/576$, below 1 exactly when $h^2 < 8$. (c) $h \le 2.785 \times 10^{-3}$ s.
:::

::: hint exr:ode-rk4-stability
In (a), $R(z)$ has its least value $0.27$ near $z = -1.6$, so it never reaches $-1$. Look for the point where $R(z) = 1$ again, and divide $R(z) - 1$ by $z$. In (b), use the formula for $|R(ih)|^2$ in @sec:ode-runge-kutta.
:::

::: solution exr:ode-rk4-stability
(a) $R(-2) = 1 - 2 + 2 - \tfrac43 + \tfrac23 = \tfrac13$. $R(-3) = 1 - 3 + 4.5 - 4.5 + 3.375 = 1.375$. So the bound $|R| \le 1$ breaks between $-2$ and $-3$. The least value of $R$ on the real line is about 0.27, near $z = -1.60$, so $R$ stays positive and the bound breaks where $R(z) = 1$. Then $z(1 + z/2 + z^2/6 + z^3/24) = 0$. Apart from $z = 0$, this needs $z^3 + 4z^2 + 12z + 24 = 0$. The cubic is $+0.0038$ at $-2.785$ and $-0.0092$ at $-2.786$, so its root is $z = -2.785$. For $-2.785 \le z \le 0$, $|R(z)| \le 1$.

(b) With $z = ih$, @sec:ode-runge-kutta gives $|R(ih)|^2 = 1 - h^6/72 + h^8/576$. This is below 1 when $h^8/576 < h^6/72$, that is $h^2 < 8$, or $h < 2\sqrt2 = 2.83$. Then the amplitude shrinks. For $h > 2\sqrt2$ it grows. At $h = 2.8$ the square is 0.866 and at $h = 2.9$ it is 1.42.

(c) Here $z = -1000h$ with $h$ in seconds. The computed solution does not grow if $1000h \le 2.785$, that is $h \le 2.785 \times 10^{-3}$ s. The decay itself lasts about a millisecond, so after a few milliseconds this limit is set by the method, not by the accuracy wanted.
:::

::: answer exr:ode-order-measure
(a) 3.24, 3.79, 3.93 and 3.97, near 4: order 2. (b) About 54,400 steps. (c) About $1.1 \times 10^8$ steps.
:::

::: solution exr:ode-order-measure
(a) $0.6319/0.1952 = 3.24$, $0.1952/0.05146 = 3.79$, $0.05146/0.01311 = 3.93$ and $0.01311/0.003304 = 3.97$. The ratios tend to $4 = 2^2$, so the order is 2. As for Euler's method, the order shows only once the step is short.

(b) The error of RK4 goes as $n^{-4}$ for $n$ steps. From the last row, $n = 19{,}312 \times (6.292 \times 10^{-9}/10^{-10})^{1/4} = 19{,}312 \times 2.816 = 54{,}390$. A run with 54,390 steps ends $1.01 \times 10^{-10}$ au off.

(c) The error of the midpoint method goes as $n^{-2}$. So $n = 19{,}312 \times (3.304 \times 10^{-3}/10^{-10})^{1/2} = 19{,}312 \times 5748 = 1.11 \times 10^8$ steps. That is 2000 times as many steps as RK4, with half the slopes each.
:::

## Adaptive steps

::: answer exr:ode-doubling-order
(a) 3 in place of 15, and $1/3$ in place of $1/5$. (b) $2^p - 1$ and $1/(p + 1)$.
:::

::: solution exr:ode-doubling-order
(a) One step of the midpoint method makes the error $\mathbf{C}h^3$. Two half steps make $2\mathbf{C}(h/2)^3 = \mathbf{C}h^3/4$. So $\mathbf{y}_\mathrm{one} - \mathbf{y}_\mathrm{two} \approx \tfrac34\mathbf{C}h^3$, which is 3 times the error of $\mathbf{y}_\mathrm{two}$. Thus $\mathbf{y}_\mathrm{two} - \mathbf{y} \approx (\mathbf{y}_\mathrm{one} - \mathbf{y}_\mathrm{two})/3$. The estimate grows as $h^3$, so the step that brings it to the tolerance is $h(\mathrm{Tol}/\mathrm{err})^{1/3}$.

(b) The local error of a method of order $p$ is $\mathbf{C}h^{p+1}$. Two half steps make $2\mathbf{C}(h/2)^{p+1} = \mathbf{C}h^{p+1}/2^p$. The difference is $(2^p - 1)$ times that, so the divisor is $2^p - 1$. The power in @eq:ode-new-step is $1/(p + 1)$. For $p = 4$ these give 15 and $1/5$.
:::

::: answer exr:ode-tol-steps
(a) 1440, 1600, 1710, 1800 and 1840, in au. Divided by $a = 2.218$ au, 650 to 830, as in the summary. (b) $\mathrm{Tol} \approx 5 \times 10^{-14}$ and about 1100 steps. (c) 13,500 slopes, against 217,560: 16 times fewer.
:::

::: solution exr:ode-tol-steps
(a) $1.44 \times 10^{-5}/10^{-8} = 1440$, then 1600, 1710, 1800 and 1840. The ratio grows slowly as the tolerance falls. These ratios belong to the error in au. As a fraction of $a$ the error is 2.218 times smaller, and the ratios become about 650, 720, 770, 810 and 830.

(b) With a ratio near 1850, an error of $10^{-10}$ au needs $\mathrm{Tol} \approx 10^{-10}/1850 = 5.4 \times 10^{-14}$. The steps go as $\mathrm{Tol}^{-1/5}$, so $627 \times (10^{-12}/5.4 \times 10^{-14})^{1/5} = 627 \times 1.792 = 1124$ steps. The run with 1123 steps confirms this.

(c) The adaptive run makes $1123 + 2 = 1125$ tries of 12 slopes each, 13,500 slopes. The fixed step needs 54,390 steps of 4 slopes each, 217,560 slopes. The adaptive step is 16 times cheaper for the same error. The saving grows with the eccentricity of the orbit.
:::

::: answer exr:ode-energy-check
(a) Both time derivatives cancel term by term. (b) Shorter by $1.1 \times 10^{-5}$ of itself, 0.0134 days. (c) The comet reaches perihelion 0.0134 days early and moves on $0.0401 \times 0.0134 = 5.4 \times 10^{-4}$ au. (d) The check at the end sees half the change. (e) No: a wrong value of $\mu$, or a missing planet, keeps $E$ and $L$.
:::

::: hint exr:ode-energy-check
In (a), differentiate $E$ and $L$ and put in the equations of motion. In (b), take logarithms: $\mathrm{d}P/P = -\tfrac32\,\mathrm{d}E/E$. In (c), the comet that runs ahead by the time $\delta t$ is $v_\mathrm{p}\,\delta t$ along its orbit from the true one.
:::

::: solution exr:ode-energy-check
(a) $\mathrm{d}E/\mathrm{d}t = \mathbf{v}\cdot\mathbf{v}' + \mu\,\mathbf{r}\cdot\mathbf{r}'/r^3 = -\mu\,\mathbf{v}\cdot\mathbf{r}/r^3 + \mu\,\mathbf{r}\cdot\mathbf{v}/r^3 = 0$. Here $\mathrm{d}r/\mathrm{d}t = \mathbf{r}\cdot\mathbf{v}/r$. For $L$: $\mathrm{d}L/\mathrm{d}t = v_x v_y + x v_y' - v_y v_x - y v_x'$. The first and third terms cancel. The others give $-\mu x y/r^3 + \mu y x/r^3 = 0$.

(b) The energy of a bound orbit is negative, and a change of $+7.4 \times 10^{-6}$ of itself makes it more negative. From $P \propto |E|^{-3/2}$, $\mathrm{d}P/P = -\tfrac32 \times 7.4 \times 10^{-6} = -1.11 \times 10^{-5}$. With $P = 1206.71$ days, the period is 0.0134 days shorter, about 19 minutes.

(c) After the first ten days the computed comet moves on a slightly smaller orbit, with the shorter period. It comes back to perihelion 0.0134 days early. At the end it has passed perihelion by $0.0401 \times 0.0134 = 5.4 \times 10^{-4}$ au. At perihelion the orbit runs in the direction of $+y$, so the error lies along the orbit and ahead. The change of $L$ hardly moves the shape, and so nearly the whole error is in time.

(d) At the end, $E$ is off by only $+3.6 \times 10^{-6}$. The period from that value is 0.0065 days short, half the true lead. The lead builds up during the orbit, with the energy of the orbit as it was then. A check at the end sees only the energy at the end, not the energy the comet had on the way.

(e) No. The equations conserve $E$ and $L$ for every value of $\mu$. A program with a wrong $\mu$ conserves its own $E$ and $L$ to every digit, and still has the wrong period. A model of the Sun by itself conserves $E$ exactly, while the real comet, pulled by Jupiter, does not. Conservation checks the method, not the model.
:::

## Stiff equations

::: answer exr:ode-implicit-ratio
(a) Divide the step for polonium by the new bismuth. (b) Both sides become $\lambda_\mathrm{Bi}(1 + h\lambda_\mathrm{Po})/(\lambda_\mathrm{Po} - \lambda_\mathrm{Bi})$. (c) $5.30 \times 10^{-7}$ of the ratio, below it. (d) Both computed and exact polonium are bismuth times the same ratio.
:::

::: solution exr:ode-implicit-ratio
(a) The implicit step for bismuth gives $N_{\mathrm{Bi},n+1} = N_{\mathrm{Bi},n}/(1 + h\lambda_\mathrm{Bi})$. For polonium it gives $(1 + h\lambda_\mathrm{Po})N_{\mathrm{Po},n+1} = N_{\mathrm{Po},n} + h\lambda_\mathrm{Bi}N_{\mathrm{Bi},n+1}$. Divide this by $N_{\mathrm{Bi},n+1}$. Then $N_{\mathrm{Po},n}/N_{\mathrm{Bi},n+1} = (1 + h\lambda_\mathrm{Bi})\rho_n$, and the result follows.

(b) Write $\rho^* = \lambda_\mathrm{Bi}/(\lambda_\mathrm{Po} - \lambda_\mathrm{Bi})$ and put $\rho_n = \rho^*$. The bracket becomes $\lambda_\mathrm{Bi}\bigl[1 + h\lambda_\mathrm{Bi} + h(\lambda_\mathrm{Po} - \lambda_\mathrm{Bi})\bigr]/(\lambda_\mathrm{Po} - \lambda_\mathrm{Bi})$. That is $\rho^*(1 + h\lambda_\mathrm{Po})$. Dividing by $1 + h\lambda_\mathrm{Po}$ gives $\rho_{n+1} = \rho^*$, for every $h$.

(c) Subtract the equation of (b) from that of (a). The terms $h\lambda_\mathrm{Bi}$ cancel, and $\rho_{n+1} - \rho^* = (\rho_n - \rho^*)(1 + h\lambda_\mathrm{Bi})/(1 + h\lambda_\mathrm{Po})$. With $h = 600$ s the factor is $1.348315/2\,544\,127 = 5.30 \times 10^{-7}$. Pure bismuth has $\rho_0 = 0$, a distance of $-\rho^*$. After one step the distance is $-5.30 \times 10^{-7}\rho^*$. The ratio is $1.3690949 \times 10^{-7}$, against $\rho^* = 1.3690957 \times 10^{-7}$. Each later step shrinks the distance by the same factor again.

(d) After the first step, computed polonium is $\rho^*$ times computed bismuth, to within $5.3 \times 10^{-7}$ of itself. After 5 ms, exact polonium is $\rho^*$ times exact bismuth, by @eq:ode-bipo-exact. Dividing the two gives the same ratio for polonium as for bismuth. So both have the same percent error.
:::

::: answer exr:ode-trapezoid
(a) $y_{n+1}(1 - z/2) = y_n(1 + z/2)$. (b) $|R| \le 1$ when $\mathrm{Re}\,z \le 0$. (c) $R = 1 + z + z^2/2 + z^3/4 + \dots$, order 2. (d) $R = -0.99999843$ for polonium. The distance from the fixed value keeps its size and changes sign at every step. The implicit Euler step removes it.
:::

::: hint exr:ode-trapezoid
For (b), write $z = x + iy$ and show that $|1 + z/2|^2 - |1 - z/2|^2 = 2x$. For (d), use @eq:ode-euler-factor with the factor $R$ in place of $1 - h\lambda_\mathrm{Po}$. Compare the distance of polonium from $\rho^* N_\mathrm{Bi}$ after one step and after six.
:::

::: solution exr:ode-trapezoid
(a) For $y' = \lambda y$ the step reads $y_{n+1} = y_n + (z y_n + z y_{n+1})/2$. Collect the terms in $y_{n+1}$: $(1 - z/2)y_{n+1} = (1 + z/2)y_n$. Divide by $1 - z/2$.

(b) With $z = x + iy$, $|1 + z/2|^2 = (1 + x/2)^2 + y^2/4$ and $|1 - z/2|^2 = (1 - x/2)^2 + y^2/4$. Their difference is $2x$. For $x \le 0$ the numerator of $R$ is at most the denominator in size, so $|R| \le 1$. The whole left half of the plane is stable, and the method is A-stable.

(c) Expand $1/(1 - z/2) = 1 + z/2 + z^2/4 + z^3/8 + \dots$, and multiply by $1 + z/2$. That gives $R = 1 + z + z^2/2 + z^3/4 + \dots$, while $e^z = 1 + z + z^2/2 + z^3/6 + \dots$. They agree through $z^2$, and differ by $z^3/12$ a step. The method has order 2.

(d) For polonium, $z = -600 \times 4240.21 = -2\,544\,126$, and $R = (1 - 1\,272\,063)/(1 + 1\,272\,063) = -0.99999843$. Each step multiplies the distance of polonium from its fixed value by $R$. That distance starts at $-1.37 \times 10^{-7}$, for pure bismuth. It keeps that size and changes sign at every step. After one step polonium is $2.33 \times 10^{-7}$, and after six it is $-1.20 \times 10^{-7}$, while $\rho^* N_\mathrm{Bi}$ is only $1.66 \times 10^{-8}$. For bismuth, $z = -0.3483$ and $R = 0.70335$, against $e^z = 0.70588$. Six steps are 2.1 percent low, against 35 percent for the implicit Euler step: order 2 against order 1. The factor of the implicit Euler step, $1/(1 - z)$, goes to 0 as $z \to -\infty$, and removes the fast mode in one step. The factor of the trapezoid method goes to $-1$, and keeps it. A method whose factor goes to 0 there is called *L-stable*.
:::

## A comet for ten years

::: answer exr:ode-comet-pulls
(a) 783,000 times. (b) $8.04 \times 10^{-8}\ \mathrm{m/s^2}$, 82 times smaller than Jupiter's share. (c) By 2.85 million, against 145 for the Sun.
:::

::: solution exr:ode-comet-pulls
(a) $5.13 \times 10^{-2}/6.55 \times 10^{-8} = 783\,000$.

(b) The shares of Mercury, Venus, Earth, Mars, Saturn, Uranus and Neptune add up to $8.04 \times 10^{-8}\ \mathrm{m/s^2}$. Jupiter's $6.57 \times 10^{-6}$ is 82 times larger. The accelerations are vectors that point different ways, and they partly cancel. By the triangle inequality the size of their sum is at most the sum of their sizes.

(c) The jets fall from $1.82 \times 10^{-8}$ to $6.38 \times 10^{-15}\ \mathrm{m/s^2}$, by 2.85 million. The Sun falls from $5.13 \times 10^{-2}$ to $3.53 \times 10^{-4}$, by 145, the square of $4.098/0.340$. The jets fall about 20,000 times more, since $g(r)$ cuts off beyond $r_0 = 2.808$ au, where ice hardly turns to gas.
:::

::: answer exr:ode-gr-size
(a) The bracket of @eq:ode-gr is $(4\mu/q - v^2)\mathbf{r}$. (b) $6.26 \times 10^{-8}$. (c) $8.97 \times 10^{-8}$. Mercury passes perihelion 415 times a century, Encke 30 times. (d) 1243 km and 1018 km, about the same.
:::

::: solution exr:ode-gr-size
(a) With $\mathbf{r}\cdot\mathbf{v} = 0$, @eq:ode-gr becomes $\mu(4\mu/q - v^2)\mathbf{r}/(c^2q^3)$. Its size is $\mu(4\mu/q - v^2)/(c^2q^2)$. Divide by the pull of the Sun, $\mu/q^2$. The ratio is $(4\mu/q - v^2)/c^2$. Put in $v^2 = \mu(2/q - 1/a)$. Then $4\mu/q - v^2 = \mu(2/q + 1/a)$.

(b) $2/0.3392 + 1/2.218 = 5.896 + 0.451 = 6.347$ per au. Times $\mu$ that is $1.878 \times 10^{-3}\ \mathrm{au^2/day^2}$. Divided by $c^2 = 29\,979\ \mathrm{au^2/day^2}$, it gives $6.26 \times 10^{-8}$. @sec:ode-comet gives $6.86 \times 10^{-8}$ three days after perihelion. There $\mathbf{r}\cdot\mathbf{v}$ is no longer 0, and the term $4(\mathbf{r}\cdot\mathbf{v})\mathbf{v}$ adds to the size.

(c) $2/0.3075 + 1/0.3871 = 9.087$ per au, and the ratio is $8.97 \times 10^{-8}$. The term is 1.4 times that of Encke. But Mercury goes round the Sun every 88 days, 415 times a century, and turns its orbit a little at each pass. Encke passes perihelion only 30 times a century.

(d) Without the jets, relativity moves the end by $25\,741 - 24\,498 = 1243$ km. With them, by $1132 - 114 = 1018$ km. The changes are of the same size. Without the jets the error of 25,741 km hides the change, which is only 5 percent of it. A correction shows only once the larger errors are gone.
:::

## The lab

::: answer exr:ode-lab-cost
(a) Power 4.79, about 79,700 slopes. (b) Power 5.21, about 63,000 slopes. (c) The fixed step, 1.27 times cheaper. (d) 4 km is close to the floor of the model.
:::

::: solution exr:ode-lab-cost
(a) Write the error as $C s^{-p}$ for $s$ slopes. Then $p = \ln(114/13)/\ln(121\,968/77\,544) = 2.171/0.453 = 4.79$. An error of 100 km needs $s = 77\,544 \times (114/100)^{1/4.79} = 79\,700$ slopes.

(b) Now $p = \ln(148/4)/\ln 2 = 5.21$, and $s = 58\,400 \times (148/100)^{1/5.21} = 63\,000$ slopes.

(c) The fixed step, by the factor $79\,693/62\,965 = 1.27$.

(d) The error of 4 km holds the difference between the two models, 2 to 3 km, as well as the error of the steps. At that step the error of the steps by itself is smaller than 4 km. So the fitted power mixes two kinds of error. At 114 km and 13 km the floor is a smaller part of both errors.
:::

::: answer exr:ode-lab-norm
(a) The number of steps goes as the length of the state to the power $-1/5$. (b) 6675, against 6700. (c) 1605, against 1618. (d) Divide the error of each body by its own distance from the barycentre, or control the comet only.
:::

::: hint exr:ode-lab-norm
By @eq:ode-new-step the step goes as the fifth root of the tolerance. Dividing the error by a longer state acts like a larger tolerance. In (c), ask what makes up the length of the state for the Sun by itself, and how it changes along the run.
:::

::: solution exr:ode-lab-norm
(a) The solver keeps $\mathrm{err}/|\mathbf{y}| \le \mathrm{Tol}$, so it allows an error of $\mathrm{Tol}\,|\mathbf{y}|$. The step goes as $(\mathrm{Tol}\,|\mathbf{y}|)^{1/5}$, and the number of steps as $|\mathbf{y}|^{-1/5}$.

(b) $6461 \times (37.83/32.15)^{1/5} = 6461 \times 1.0331 = 6675$. The run takes 6700, 0.4 percent more.

(c) $2121 \times (1.398/5.628)^{1/5} = 2121 \times 0.7569 = 1605$. The run takes 1618, 0.8 percent more. With the Sun by itself the comet makes up most of the state. Its distance changes from 0.34 au to 4.1 au along the run. The length at the start does not stand for the whole run. With Jupiter, the planet at about 5 au holds the length nearly fixed.

(d) Divide the error of each body by its own scale, such as its distance from the barycentre, and take the largest ratio. Or control only the six numbers of the comet. Either costs a few more operations a step, far less than the slopes. The planets then take their errors from the steps of the comet. Their errors feed back into the comet only through their pulls, which are small.
:::

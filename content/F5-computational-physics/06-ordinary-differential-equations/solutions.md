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

## Systems and Euler's method

::: answer exr:ode-predict-check
(a) 12.09 au from the Sun, out beyond Saturn. (b) By about 16, from 13.4 to 15.7 on the oscillator and from 18.3 to 16.3 on the orbit. (c) About 76 times.
:::

::: solution exr:ode-predict-check
(a) The table of `ExampleEuler_orbit` gives 12.089 au for 1207 steps of 0.9998 days. Near perihelion each step follows the tangent, a straight line, while the true path curves towards the Sun. The comet lands farther out and too fast for that place, so the energy of its orbit grows at every step, as on the oscillator. Its orbit swells, and it ends far out.

(b) On the oscillator the ratios of successive errors are 13.45 at first and 15.74 at the end. On the orbit they are 18.3, 17.2, 16.6 and 16.3. Both tend to $16 = 2^4$, the order of RK4.

(c) With $\mathrm{Tol} = 10^{-10}$ the steps run from 0.374 days to 28.41 days. The ratio is 76, close to the 80 of the third choice.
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
(a) 1440, 1600, 1710, 1800 and 1840. (b) $\mathrm{Tol} \approx 5 \times 10^{-14}$ and about 1100 steps. (c) 13,500 slopes, against 217,560: 16 times fewer.
:::

::: solution exr:ode-tol-steps
(a) $1.44 \times 10^{-5}/10^{-8} = 1440$, then 1600, 1710, 1800 and 1840. The ratio grows slowly as the tolerance falls.

(b) With a ratio near 1850, an error of $10^{-10}$ au needs $\mathrm{Tol} \approx 10^{-10}/1850 = 5.4 \times 10^{-14}$. The steps go as $\mathrm{Tol}^{-1/5}$, so $627 \times (10^{-12}/5.4 \times 10^{-14})^{1/5} = 627 \times 1.79 = 1124$ steps. The run with 1123 steps confirms this.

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

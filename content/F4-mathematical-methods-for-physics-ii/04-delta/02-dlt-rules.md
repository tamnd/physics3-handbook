---
title: Rules of the delta
---

How do we compute with a delta once it sits inside other functions, with its argument stretched or bent, or in three dimensions? Each such use has a rule, and every rule follows from one idea. Replace the delta by a narrow pulse of area $1$, do the ordinary calculus, and let the width shrink. This section works out the rules that the rest of the chapter needs.

## Stretching the argument

What is $\delta(2x)$? The pulse $\delta_\varepsilon(2x)$ is the pulse $\delta_\varepsilon(x)$ squeezed to half its width at the same height, so its area is $1/2$. In the limit $\delta(2x) = \tfrac{1}{2}\delta(x)$, and for any constant $a \ne 0$
$$ \delta(ax) = \frac{\delta(x)}{|a|} . $$ {#eq:dlt-scale}
The proof is a change of variable. With $u = ax$ and $a > 0$, $\int f(x)\,\delta(ax)\,\mathrm{d}x = \int f(u/a)\,\delta(u)\,\mathrm{d}u/a = f(0)/a$. For $a < 0$ the limits swap, which turns $1/a$ into $1/|a|$. So the delta is even, $\delta(-x) = \delta(x)$.

The rule matters for units. A kick at $t = 0$ is $J\,\delta(t)$. Measured in milliseconds, $t = \qty{1}{ms} \times \tau$ with $\tau$ a pure number, and $\delta(t) = \delta(\tau)/\qty{1}{ms}$. The delta in time picks up the inverse of the unit of time, as @sec:dlt-impulse found.

## A delta of a function

A delta of a function, $\delta(g(x))$, imposes a condition $g(x) = 0$ inside an integral, such as a fixed energy or a fixed time of arrival. It is zero except where $g = 0$. Near a simple zero $x_i$, $g(x) \approx g'(x_i)(x - x_i)$, and @eq:dlt-scale gives a delta at $x_i$ with the weight $1/|g'(x_i)|$. Adding the zeros,
$$ \delta(g(x)) = \sum_i \frac{\delta(x - x_i)}{|g'(x_i)|} , $$ {#eq:dlt-composite}
where the sum runs over the simple zeros of $g$. A zero where $g'$ is also zero, as for $g = x^2$, gives no finite weight, and the rule does not apply.

::: example ex:dlt-square (A delta of $x^2 - a^2$)
Show that $\int f(x)\,\delta(x^2 - a^2)\,\mathrm{d}x = [f(a) + f(-a)]/2|a|$ for $a \ne 0$, and compute it for $f(x) = e^{-x/4}$ and $a = 2$.

*Estimate.* The delta sits at the two zeros $x = \pm 2$. There the slope of $x^2 - 4$ is $\pm 4$, so each zero carries the weight $1/4$. The values $f(\pm 2) = e^{\mp 1/2}$ are near $0.6$ and $1.6$, so the integral should be near $(0.6 + 1.6)/4 \approx 0.55$.

*Solution.* The function $g(x) = x^2 - a^2$ has the zeros $x = a$ and $x = -a$, with $g'(\pm a) = \pm 2a$. By @eq:dlt-composite, $\delta(x^2 - a^2) = [\delta(x - a) + \delta(x + a)]/2|a|$. The sifting rule @eq:dlt-sift gives $[f(a) + f(-a)]/2|a|$. For $f = e^{-x/4}$ and $a = 2$ this is $(e^{-1/2} + e^{1/2})/4 = \cosh(1/2)/2 = 0.563813$.

*Check.* Replace the delta by the Gaussian pulse $\delta_\varepsilon$ of @eq:dlt-families with the width $\varepsilon$ in the variable $g$. A numerical integral gives $0.566734$ for $\varepsilon = 0.5$, $0.564266$ for $\varepsilon = 0.2$ and $0.563841$ for $\varepsilon = 0.05$, which tend to the exact value (@fig:dlt-delta-of-g).
:::

::: figure fig:dlt-delta-of-g {fig=f4-04-delta-of-g width=1}
A delta of a function. (a) The function $g(x) = x^2 - 4$ (ink), with its zeros at $\pm 2$ and its slopes $\pm 4$ there (dashed tangents). (b) The pulse $\delta_\varepsilon(g(x))$ for $\varepsilon = 0.5$ (accent): two bumps at $x = \pm 2$, each of area $0.2515$, near the weight $1/|g'| = 1/4$ of @eq:dlt-composite.
:::

## The step and its derivative

The unit step, or Heaviside function, is
$$ \Theta(x) = \begin{cases} 0 , & x < 0 , \\ 1 , & x > 0 . \end{cases} $$ {#eq:dlt-step}
It switches a voltage on, starts a clock, and marks the edge of a charged plate. Its value at $x = 0$ does not matter inside an integral. Is there a derivative at the jump? In the ordinary sense there is none, but the integral of a delta gives the step:
$$ \int_{-\infty}^{x}\delta(u)\,\mathrm{d}u = \Theta(x) , \qquad \Theta'(x) = \delta(x) . $$ {#eq:dlt-step-derivative}
The narrow pulses show it. The running area of the Gaussian pulse $\delta_\varepsilon$ is a smooth step that rises from $0$ to $1$ over a width $\varepsilon$. Its slope is $\delta_\varepsilon$ itself (@fig:dlt-step). As $\varepsilon$ shrinks, the smooth step tends to $\Theta$ and its slope to $\delta$.

::: figure fig:dlt-step {fig=f4-04-step width=1}
The step and its derivative. (a) Smooth steps, the running areas of the Gaussian pulse $\delta_\varepsilon$, for $\varepsilon = 0.4$, $0.15$ and $0.05$, and the step $\Theta$ (ink). (b) Their slopes, the pulses $\delta_\varepsilon$ themselves, with the peaks $0.997$, $2.660$ and $7.979$. Each has the area $1$, the height of the jump.
:::

So a function with a jump has a delta in its derivative, with the size of the jump as its weight. A body of mass $m$ at rest that gets the kick $J$ at $t_0$ has the speed $v(t) = (J/m)\,\Theta(t - t_0)$. Its acceleration is $(J/m)\,\delta(t - t_0)$, and Newton's law $m\dot{v} = J\,\delta(t - t_0)$ is @eq:dlt-kick again. A current $I$ in a coil switched off at once at $t = 0$ gives the voltage $-L\,\mathrm{d}I/\mathrm{d}t = LI\,\delta(t)$, a delta of the weight $LI$. This is why a switch sparks when it opens.

## The delta in three dimensions

A point in space needs a delta in each coordinate. In Cartesian coordinates
$$ \delta^3(\mathbf{r} - \mathbf{r}_0) = \delta(x - x_0)\,\delta(y - y_0)\,\delta(z - z_0) , \qquad \int f(\mathbf{r})\,\delta^3(\mathbf{r} - \mathbf{r}_0)\,\mathrm{d}V = f(\mathbf{r}_0) , $$ {#eq:dlt-3d}
with the units \unit{m^{-3}}. The volume integral of $\delta^3$ over any region that holds $\mathbf{r}_0$ is $1$.

In curved coordinates the volume element carries scale factors (F3, Chapter 9), and the delta must divide by them so that its integral stays $1$. In cylindrical coordinates $(s, \varphi, z)$, with $\mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$,
$$ \delta^3(\mathbf{r} - \mathbf{r}_0) = \frac{\delta(s - s_0)\,\delta(\varphi - \varphi_0)\,\delta(z - z_0)}{s_0} . $$ {#eq:dlt-cylindrical}
In spherical coordinates, with $\mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$, the divisor is $r_0^2\sin\theta_0$. A delta at the origin itself is round, and it is best written as $\delta^3(\mathbf{r})$ and used in a volume integral; @sec:dlt-point-sources does that.

::: check chk:dlt-rules
1. Compute $\int_{-\infty}^{\infty}x^2\,\delta(3x - 6)\,\mathrm{d}x$.
2. Write $\delta(\sin x)$ for $0 < x < 2\pi$ as a sum of deltas.
3. What is the derivative of $f(x) = x\,\Theta(x)$, and what is its second derivative?
:::

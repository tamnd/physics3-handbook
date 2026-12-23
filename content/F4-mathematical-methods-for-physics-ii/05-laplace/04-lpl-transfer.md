---
title: Transfer functions
---

What does a circuit do to any input, whatever the input? So far each answer has mixed two things, the system and what we did to it. Take a system at rest before $t = 0$. Then the output depends only on the input, and the ratio of their transforms belongs to the system. That ratio holds the modes, the stability and every response.

## Output over input

Let a system with the input $x(t)$ and the output $y(t)$ obey a linear equation with constant coefficients, such as
$$ a_2\,y'' + a_1\,y' + a_0\,y = b_1\,x' + b_0\,x . $$
At rest, all the starting values are zero, and @eq:lpl-derivative turns each derivative into a product by $s$. So $(a_2 s^2 + a_1 s + a_0)\,Y = (b_1 s + b_0)\,X$, and
$$ Y(s) = H(s)\,X(s) , \qquad H(s) = \frac{b_1 s + b_0}{a_2 s^2 + a_1 s + a_0} . $$ {#eq:lpl-transfer}
The ratio $H(s)$ is the **transfer function** of the system. It is fixed by the coefficients of the equation, and the input does not enter it. For the circuit of the opening with the source voltage $x$ as the input, $LC\,v_C'' + RC\,v_C' + v_C = x$, and the capacitor voltage has
$$ H_C(s) = \frac{1}{LC\,s^2 + RC\,s + 1} . $$ {#eq:lpl-transfer-rlc}

What is $H$ in time? Feed in a kick, $x = \delta(t)$. Then $X = 1$, and $Y = H$. So the transfer function is the transform of the impulse response $h(t)$ of Chapter 4:
$$ H(s) = \mathcal{L}\{h\}(s) . $$ {#eq:lpl-h}
In time, the output is the convolution @eq:dlt-convolution of $h$ with the input. In the transform it is the product $H X$, as @fig:lpl-block shows. The second half of the chapter derives this convolution rule. On the imaginary axis, $H(i\omega)$ is the function $\tilde{h}(\omega)$ of @eq:dlt-transfer, which gives the response to a steady drive at $\omega$.

::: figure fig:lpl-block {fig=f4-05-block width=1}
A system as a box. In time (top), the input $x(t)$ enters the box $h(t)$, and the output is the convolution $y = h * x$. In the transform (bottom), $X(s)$ enters the box $H(s)$, and the output is the product $Y = H X$.
:::

## Poles and zeros

Where $Q$, the denominator of $H = P/Q$, vanishes, $H$ is infinite. Each root of $Q$ is a **pole of a response**. At such a point $p$ the system can answer with $e^{pt}$, even after the input has stopped. The equation $Q(s) = 0$ is the characteristic equation of F3, Chapter 13, and its roots are the modes of @sec:lpl-partial-fractions. The roots of $P$ are the zeros of $H$. There an input $e^{zt}$ is blocked and gives no output of that form.

The output $Y = HX$ has two kinds of poles. Those of $H$ belong to the system, and those of $X$ come from the input. In @ex:lpl-rlc-step the pair $-1000 \pm 3000i$ came from $H_C$, and the pole at $s = 0$ came from the step $V_0/s$. The poles of the system set how it rings. The poles of the input set what it settles to.

@fig:lpl-pole-response shows a pair of poles and the impulse response that it gives. For $H = 1/\bigl((s - \sigma)^2 + \omega^2\bigr)$, the table gives $h(t) = e^{\sigma t}\sin(\omega t)/\omega$. Move the pair to the left, and the ring dies faster. Move it up, and the ring is faster.

::: figure fig:lpl-pole-response {fig=f4-05-pole-response width=1 interactive=pole-response}
A pair of poles and its response. (a) The poles $\sigma \pm i\omega$ of $H(s) = 1/\bigl((s - \sigma)^2 + \omega^2\bigr)$ at $\sigma = \qty{-0.3}{s^{-1}}$ and $\omega = \qty{2}{s^{-1}}$, in the stable left half plane (shaded). (b) The impulse response $h(t) = e^{\sigma t}\sin(\omega t)/\omega$ (accent) inside the envelope $\pm e^{\sigma t}/\omega$ (dashed). Its first peak is $0.40$ at \qty{0.71}{s}. In the moving figure, the sliders set $\sigma$ and $\omega$, and the response grows once the poles cross into the right half plane.
:::

## Stability

When is a system safe to switch on? Call it stable if its impulse response dies away. Then every bounded input gives a bounded output. By @eq:lpl-fractions, $h$ is a sum of terms $A_k e^{p_k t}$, and each dies if and only if $\operatorname{Re}p_k < 0$. So a system is stable if and only if all the poles of its transfer function lie in the left half of the $s$ plane.

A pole on the imaginary axis is a borderline case. A pair at $\pm i\omega_0$ rings for ever after a kick, like an oscillator without friction. It is not stable either. A drive at $\omega_0$ puts a second pair on the same points, and the double pole gives a response that grows as $t\sin\omega_0 t$ (@exr:lpl-resonance). A pole in the right half plane makes every small disturbance grow.

::: example ex:lpl-unstable (A stick balanced on its end)
A small heavy ball sits on top of a light stick of length $l = \qty{2.4525}{m}$, which stands on a pivot. For a small tilt $\theta$, $\theta'' = (g/l)\,\theta + u$, where $u$ is an angular acceleration from a push. Find the transfer function and its poles. The stick starts at rest at $\theta_0 = \qty{1}{mrad}$ with no push. When does the tilt reach \qty{100}{mrad}?

*Estimate.* With $g = \qty{9.81}{m/s^2}$, $g/l = \qty{4.00}{s^{-2}}$. Gravity pulls the ball further from the vertical, so the tilt should grow like $e^{2t}$ with $t$ in seconds. If $\theta \approx \tfrac{1}{2}\theta_0 e^{2t}$, the factor $100$ needs $e^{2t} \approx 200$, so $t \approx \ln(200)/2 \approx \qty{2.6}{s}$.

*Solution.* Here $\Theta(s)$ is the transform of the tilt, not the step $\Theta(t)$ of Chapter 4. At rest, $s^2\,\Theta = 4\,\Theta + U$, so $H(s) = 1/(s^2 - 4)$, with poles at $s = \pm\qty{2}{s^{-1}}$. The pole at $+2$ lies in the right half plane, so the stick is unstable. For the free fall from $\theta_0$ the starting values enter through @eq:lpl-second:
$$ s^2\Theta - s\,\theta_0 - 4\,\Theta = 0 , \qquad \Theta = \frac{s\,\theta_0}{s^2 - 4} = \frac{\theta_0}{2}\Bigl(\frac{1}{s - 2} + \frac{1}{s + 2}\Bigr) . $$
So $\theta(t) = \theta_0\cosh 2t$. It reaches $100\,\theta_0$ at $t = \operatorname{arccosh}(100)/2 = \qty{2.6491}{s}$ (@fig:lpl-unstable).

*Check.* At $t = 0$, $\theta = \theta_0$ and $\theta' = 0$, as given, and $(\cosh 2t)'' = 4\cosh 2t$. The mode of the pole at $-2$ has fallen to $\tfrac{1}{2}\theta_0 e^{-2t} < \qty{0.003}{mrad}$ by then. So the estimate from the right pole matches to three digits. At \qty{100}{mrad}, $\sin\theta$ differs from $\theta$ by $0.17$ percent, so the small angle form still holds.
:::

::: figure fig:lpl-unstable {fig=f4-05-unstable width=1}
A stick balanced on its end. (a) The tilted stick with the ball on top. (b) The poles of $H = 1/(s^2 - 4)$ at $\pm 2$, one in the stable left half plane (shaded) and one in the right half. (c) The tilt $\theta_0\cosh 2t$ from $\theta_0 = \qty{1}{mrad}$, which reaches \qty{100}{mrad} at \qty{2.65}{s} (dot).
:::

## The step response

The usual test of a circuit is to switch on a constant input and watch what follows. The input is the unit step $\Theta(t)$ of @eq:dlt-step, whose transform is $1/s$. The output is the **step response**
$$ Y(s) = \frac{H(s)}{s} . $$ {#eq:lpl-step}
Its derivative is the impulse response, since the derivative of the step is the delta (@eq:dlt-step-derivative). In @ex:lpl-rlc-step the input was \qty{5}{V} times a step, and $v_C$ was \qty{5}{V} times the step response of $H_C$.

Where does a step response end? Let $s \to 0$ in @eq:lpl-derivative applied to $y$. The weight becomes $1$, and the integral of $y'$ is $y(\infty) - y(0)$. This gives the final value rule, and a similar limit at large $s$ gives the initial value rule:
$$ \lim_{t \to \infty} y(t) = \lim_{s \to 0} s\,Y(s) , \qquad y(0^+) = \lim_{s \to \infty} s\,Y(s) . $$ {#eq:lpl-final-value}
For a step, $sY = H$, so the final value is $H(0)$, the response to a steady input. The final value rule holds only if $y$ has a limit, that is, if all the poles of $sY$ lie in the left half plane. For the stick of @ex:lpl-unstable, a steady push $u$ would give $H(0)\,u = -u/4$ by the rule, a steady tilt against the push. In truth the tilt grows without end.

@fig:lpl-step applies the rule to two outputs of the circuit of the opening. The capacitor has $H_C(0) = 1$, so it ends at \qty{5}{V}. The voltage on the resistor is $R$ times the current, $RC\,v_C'$, so its transfer function is $H_R = RC\,s\,H_C$. It has a zero at $s = 0$, so $H_R(0) = 0$, and the resistor ends at zero, as the current must once the capacitor is full. At the start, $s\,Y = H_R$ goes to $0$ at large $s$, and so does $v_R(0^+)$.

::: figure fig:lpl-step {fig=f4-05-step width=1}
Two step responses of the circuit of the opening to \qty{5.0}{V}. (a) The capacitor, with $H_C(0) = 1$, ends at \qty{5}{V} (dashed). (b) The resistor, with $H_R(0) = 0$, starts and ends at zero. Its peak is \qty{2.09}{V} at \qty{0.416}{ms} (dot), when the current is \qty{10.4}{mA}.
:::

::: check chk:lpl-transfer
1. A system has $H(s) = 3/(s + 3)$. Find its impulse response, its step response and the final value of the step response.
2. Which of $1/(s^2 + s + 1)$, $1/(s^2 - s + 1)$ and $1/(s^2 + 4)$ are stable?
3. Why does the final value rule fail for $Y(s) = 1/\bigl(s\,(s - 1)\bigr)$?
:::

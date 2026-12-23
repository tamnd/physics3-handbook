---
title: Derivatives become products
---

Why is the transform worth its integral? Because it turns a derivative into a product by $s$. A differential equation then becomes an equation of algebra, and the starting values come along inside it. This section derives the rule and solves an equation of first order and one of second order with it.

## The rule

Transform the derivative $f'$ and integrate by parts, as in F3, Chapter 3:
$$ \int_{0^-}^{\infty} f'(t)\,e^{-st}\,\mathrm{d}t = \Bigl[f(t)\,e^{-st}\Bigr]_{0^-}^{\infty} + s\int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t . $$
Where $F(s)$ exists, the product $f\,e^{-st}$ dies at large $t$, and the bracket leaves only $-f(0^-)$. So
$$ \mathcal{L}\{f'\} = s\,F(s) - f(0^-) . $$ {#eq:lpl-derivative}
A derivative in time is a product by $s$ in the transform, less the starting value. Apply the rule to $f'$ in place of $f$ for the second derivative:
$$ \mathcal{L}\{f''\} = s^2 F(s) - s\,f(0^-) - f'(0^-) . $$ {#eq:lpl-second}
Each derivative brings one more power of $s$ and one more starting value. The starting values are those of a system at rest before $t = 0$ or of a system that was set up then. From here on we write $f(0)$ for $f(0^-)$.

Compare the Fourier rule @eq:ftr-derivative, where a derivative is a product by $i\omega$ and nothing else. The Fourier integral starts at $-\infty$, where the signal is zero, so no start appears. The Laplace integral starts at $t = 0$, and the state there enters the algebra.

## An equation of first order

A capacitor $C$ charges through a resistor $R$ from a source $V_0$ that is switched on at $t = 0$. The voltage $v$ on the capacitor obeys, as in F3, Chapter 12,
$$ \tau\,v' + v = V_0 , \qquad \tau = RC , $$
for $t > 0$, with the starting voltage $v(0) = v_0$. The source is a constant, so its transform is $V_0/s$. By @eq:lpl-derivative the equation becomes
$$ \tau\bigl(s\,V - v_0\bigr) + V = \frac{V_0}{s} . $$
This is algebra in $V$, with the start already inside it. Solve for $V$ and split the result into two simple fractions:
$$ V(s) = \frac{V_0 + \tau s\,v_0}{s\,(1 + \tau s)} = \frac{V_0}{s} - \frac{V_0 - v_0}{s + 1/\tau} . $$ {#eq:lpl-rc}
The table reads each fraction back: $1/s$ is the constant $1$, and $1/(s + 1/\tau)$ is the decay $e^{-t/\tau}$. So $v(t) = V_0 - (V_0 - v_0)\,e^{-t/\tau}$.

@fig:lpl-two-ways sets this route beside the one of F3. There one solves the equation without its start, adds a free decay with an unknown constant, and fits the constant to $v_0$. The transform takes the other three sides of the square and never meets an unknown constant.

::: figure fig:lpl-two-ways {fig=f4-05-two-ways width=1}
Two ways to the charge of a capacitor. Top left, the equation $\tau v' + v = \qty{5}{V}$ with $v(0) = \qty{1}{V}$, and top right, its answer. The transform goes down, solves for $V$ by algebra across the bottom, and comes back up by the table. The dashed arrow across the top is the way of F3: solve in time, then fit the start.
:::

::: example ex:lpl-rc-charge (The charge of a capacitor from the transform)
A capacitor of \qty{1.0}{\mu F} holds \qty{1.0}{V}. At $t = 0$ a switch connects it through \qty{10}{k\Omega} to a source of \qty{5.0}{V}. Find $v(t)$, the voltage after one time constant, and the time at which it reaches \qty{4.0}{V}.

*Estimate.* The time constant is $\tau = RC = \qty{10}{k\Omega} \times \qty{1.0}{\mu F} = \qty{10}{ms}$. The gap to close is \qty{4}{V}. After one time constant the fraction $1 - 1/e \approx 0.63$ of it is closed, so $v(\tau)$ should be near $1 + 2.5 = \qty{3.5}{V}$.

*Solution.* With $V_0 = \qty{5.0}{V}$ and $v_0 = \qty{1.0}{V}$, @eq:lpl-rc gives
$$ V(s) = \frac{\qty{5}{V}}{s} - \frac{\qty{4}{V}}{s + 1/\tau} , $$
so $v(t) = \qty{5}{V} - \qty{4}{V}\,e^{-t/\tau}$. After one time constant $v(\tau) = 5 - 4/e = \qty{3.5285}{V}$. It reaches \qty{4.0}{V} when $e^{-t/\tau} = 1/4$, at $t = \tau\ln 4 = \qty{13.863}{ms}$ (@fig:lpl-rc-charge).

*Check.* At $t = 0$ the formula gives \qty{1}{V}, the start, and at large $t$ it gives \qty{5}{V}, the source. In the equation, $\tau v' = \qty{4}{V}\,e^{-t/\tau} = \qty{5}{V} - v$, as it must be. The units also agree: $V(s)$ is in $\unit{V.s}$, since $1/s$ is a time.
:::

::: figure fig:lpl-rc-charge {fig=f4-05-rc-charge width=1}
The capacitor of @ex:lpl-rc-charge, with $\tau = \qty{10}{ms}$. Its voltage $v = 5 - 4e^{-t/\tau}$ in volts (accent) starts at \qty{1}{V} and passes \qty{4.0}{V} at \qty{13.9}{ms} (dot). The charge from \qty{0}{V} (dashed) rises the same way, below it by $e^{-t/\tau}$ volts. Both approach the level of \qty{5}{V} (dotted).
:::

## An equation of second order

What changes with a second derivative? Take the circuit of the opening with the source removed: $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$ in a loop. At $t = 0$ the capacitor holds $v_0$, and the current is $i_0$. The voltages round the loop add to zero, and $i = C v'$, so
$$ v'' + 2\alpha\,v' + \omega_0^2\,v = 0 , \qquad \alpha = \frac{R}{2L} , \qquad \omega_0^2 = \frac{1}{LC} . $$ {#eq:lpl-rlc}
Here $\alpha = \qty{1000}{s^{-1}}$ and $\omega_0^2 = \qty{1e7}{s^{-2}}$. The starting slope is $v'(0) = i_0/C$. By @eq:lpl-second and @eq:lpl-derivative the equation becomes
$$ s^2 V - s\,v_0 - v'(0) + 2\alpha\bigl(s\,V - v_0\bigr) + \omega_0^2 V = 0 , $$
and so
$$ V(s) = \frac{(s + 2\alpha)\,v_0 + v'(0)}{s^2 + 2\alpha s + \omega_0^2} . $$ {#eq:lpl-free}
The denominator is $(s + \alpha)^2 + \omega_\mathrm{d}^2$, with $\omega_\mathrm{d}^2 = \omega_0^2 - \alpha^2$, so $\omega_\mathrm{d} = \qty{3000}{s^{-1}}$. Write the numerator as $(s + \alpha)\,v_0 + \bigl(\alpha v_0 + v'(0)\bigr)$. The damped rows of the table then give
$$ v(t) = e^{-\alpha t}\Bigl[v_0\cos\omega_\mathrm{d}t + \frac{\alpha v_0 + v'(0)}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\Bigr] . $$
From $v_0 = \qty{5}{V}$ and no current, this is $\qty{5}{V}\,e^{-\alpha t}\bigl(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t\bigr)$. From an empty capacitor with $i_0 = \qty{10}{mA}$, the slope is $v'(0) = \qty{1e4}{V/s}$. The answer is then $\qty{3.3333}{V}\,e^{-\alpha t}\sin\omega_\mathrm{d}t$.

@fig:lpl-initial draws both and their sum. The answer is linear in the starting values, so two starts together give the sum of their answers. The starts set only the numerator of @eq:lpl-free. The denominator belongs to the circuit, and so do the points $-\alpha \pm i\omega_\mathrm{d}$ where it vanishes. Every start rings at the same frequency and fades at the same rate.

::: figure fig:lpl-initial {fig=f4-05-initial width=1}
The free ring of the circuit of the opening from three starts. The starts are \qty{5}{V} and no current (solid), an empty capacitor and a current of \qty{10}{mA} (dashed), and both at once (accent). The last curve is the sum of the other two. All three ring at $\omega_\mathrm{d} = \qty{3000}{s^{-1}}$ and fade as $e^{-\alpha t}$.
:::

::: check chk:lpl-derivatives
1. Test @eq:lpl-derivative on $f = \cos 2t$: compute $s F(s) - f(0)$ and compare it with the transform of $f' = -2\sin 2t$.
2. Solve $y' + 3y = 0$ with $y(0) = 2$ by the transform.
3. In @ex:lpl-rc-charge, which term of $V(s)$ carries the start, and what is $V(s)$ for a capacitor that starts empty?
:::

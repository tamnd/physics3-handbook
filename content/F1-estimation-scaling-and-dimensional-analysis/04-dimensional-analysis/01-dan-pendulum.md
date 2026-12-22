---
title: The pendulum without equations
---

A simple pendulum is a small bob on a light thread that swings in a vertical plane. Which quantities can its period depend on? Make the list first, and say why each one is on it.

- The length $L$ of the thread, from the pivot to the centre of the bob, dimension $\mathsf{L}$.
- The mass $m$ of the bob, dimension $\mathsf{M}$.
- The acceleration of free fall $g$, dimension $\mathsf{L}\mathsf{T}^{-2}$. Gravity pulls the bob back, so it must be on the list.
- The amplitude $\theta_0$, the largest angle of the thread from the vertical. It is dimensionless.

The list leaves out the air, the stretch of the thread and the size of the bob. That is a choice of a model: a small bob on a thread that does not stretch, in air that does not slow it much. @fig:dan-variables shows the list with the column of exponents of each quantity.

::: figure fig:dan-variables {fig=f1-04-variables width=1}
The period of a pendulum and the four quantities on its list, each with its column of exponents of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. The column of the amplitude is all zeros. Only $g$ has a bar in the row of $\mathsf{T}$.
:::

## The exponents

Try a product of powers, $T = C\, L^{x} m^{y} g^{z}$, where $C$ is a pure number. The amplitude is dimensionless, so it cannot change the dimensions of the product. Leave it out for now.

::: example ex:dan-pendulum-exponents (The exponents of the pendulum)
Find $x$, $y$ and $z$ so that $L^{x} m^{y} g^{z}$ has the dimension of a time.

*The dimensions.* $\dim(L^{x} m^{y} g^{z}) = \mathsf{L}^{x}\, \mathsf{M}^{y}\, (\mathsf{L}\mathsf{T}^{-2})^{z} = \mathsf{L}^{x+z}\, \mathsf{M}^{y}\, \mathsf{T}^{-2z}$.

*The equations.* This must equal $\mathsf{L}^{0}\mathsf{M}^{0}\mathsf{T}^{1}$. Each base dimension gives one equation:
$$ \mathsf{L}:\ x + z = 0, \qquad \mathsf{M}:\ y = 0, \qquad \mathsf{T}:\ -2z = 1 . $$
*The solution.* $z = -\frac{1}{2}$, so $x = \frac{1}{2}$, and $y = 0$. The product is $L^{1/2} g^{-1/2} = \sqrt{L/g}$.

*Check.* $\dim\sqrt{L/g} = (\mathsf{L}/\mathsf{L}\mathsf{T}^{-2})^{1/2} = \mathsf{T}$.
:::

Only the mass carries $\mathsf{M}$, so no other quantity can cancel it, and its exponent must be zero. The mass drops out. A heavy bob and a light bob on threads of one length keep in step, and that answers the prediction. The two short pendulums of @fig:dan-opening have one period for this reason.

The amplitude can still come back, because any function of a pure number is a pure number. So the most that the dimensions say is
$$ T = \sqrt{\frac{L}{g}}\; f(\theta_0) , $$ {#eq:dan-pendulum}
where $f$ is a function that the dimensions do not give. For small swings the period of a pendulum hardly changes with the amplitude, so $f(\theta_0)$ is close to a constant $C$. Then $T = C\sqrt{L/g}$, and the method has found that the period grows as the square root of the length. A pendulum 4 times as long has twice the period.

## The constant from one measurement

The constant $C$ is a **dimensionless constant**: a pure number that the dimensions cannot give. It has the same value for every simple pendulum with small swings, so one measurement on one pendulum gives it for all.

::: example ex:dan-pendulum-constant (The constant of the pendulum)
A pendulum with $L = \qty{1.000}{m}$ makes 10 small swings in 20.08 s, where $g = \const{g_n}$. Find $C$. Then find the period of a pendulum of 0.25 m.

*The constant.* One period is 2.008 s, and $\sqrt{L/g} = 0.31933$ s. So $C = 2.008/0.31933 = 6.288$.

*Compare.* The equation of motion of the pendulum, in the volume Oscillations and Waves (M2), gives $C = 2\pi = 6.283$ for small swings. The measured $C$ is 0.08 % above it.

*The second pendulum.* With $C = 2\pi$, the period for $L = \qty{0.25}{m}$ is $2\pi\sqrt{0.25/9.80665} = 1.003$ s. With the ratio of the lengths and no constant at all, $T = 2.008\ \mathrm{s} \times \sqrt{0.25/1.000} = 1.004$ s.
:::

The last line shows a second use of the method. A ratio of two periods needs no constant: $T_2/T_1 = \sqrt{L_2/L_1}$. A law of the form $T = C\sqrt{L/g}$ gives the ratios of all periods to each other, and one measurement fixes the scale.

::: check chk:dan-pendulum
1. A pendulum of 0.50 m has the period 1.42 s. Find the period of a pendulum of 2.00 m in the same place.
2. On the Moon, $g$ is 1.62 m/s². By what factor is the period of a pendulum longer there than on the Earth, where $g$ is 9.81 m/s²?
3. Can the period of a pendulum depend on $m/L$? Say why or why not.
:::

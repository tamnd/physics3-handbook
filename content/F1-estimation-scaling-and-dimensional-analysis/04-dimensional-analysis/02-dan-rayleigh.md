---
title: Rayleigh's method
---

The argument of @sec:dan-pendulum works for many problems. **Dimensional analysis** finds the form of a law from the dimensions of the quantities in it. Lord Rayleigh used the method often and asked other physicists to use it [@rayleigh1915], so its first form has his name. **Rayleigh's method** has four steps.

1. List the quantity that you want, and the quantities that it depends on. Write the dimension of each.
2. Write the wanted quantity as a pure number $C$ times a product of powers of the others, with unknown exponents.
3. Make the dimensions of the two sides equal. Each base dimension gives one linear equation in the exponents.
4. Solve the equations, and write the law with the constant $C$.

The method has conditions. The list must hold every quantity that matters and no more. The equations must have one solution: as many independent equations as exponents. When the list has more quantities than that, the solution has free exponents, and Chapter 5 deals with that case.

## The equations as a table

Step 3 is a small linear system. Write the exponents of the base dimensions of each quantity in a column, as in Chapter 3. The columns of the quantities on the list make a table, and the column of the wanted quantity is the right side. For the pendulum the table has the columns of $L$, $m$ and $g$ and the right side $T$ (@fig:dan-exponents). Each row is one equation of @ex:dan-pendulum-exponents.

::: figure fig:dan-exponents {fig=f1-04-exponents width=1 interactive=dan-exponents}
The exponents of the pendulum as a linear system. Each column holds the exponents of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$ of one quantity, and the column of $T$ is the right side. The row of each base dimension is one equation, and the solution is under the table.
:::

The system has one solution when the table is square and its determinant is not zero, as math3:A1, Chapter 3, shows. Then the exponents are fixed, and so is the law, up to $C$.

## The speed of sound

Sound is a wave of pressure in a gas. Its speed $c_\text{s}$ can depend on the pressure $p$ of the gas and on its density $\rho$. A gas with a higher pressure pushes back harder, and a denser gas is slower to move. Try $c_\text{s} = C p^{x} \rho^{y}$. The dimensions are $\dim p = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ and $\dim \rho = \mathsf{M}\mathsf{L}^{-3}$. The three equations are
$$ \mathsf{M}:\ x + y = 0, \qquad \mathsf{L}:\ -x - 3y = 1, \qquad \mathsf{T}:\ -2x = -1 . $$
So $x = \frac{1}{2}$ and $y = -\frac{1}{2}$, and
$$ c_\text{s} = C\sqrt{\frac{p}{\rho}} . $$ {#eq:dan-sound}
Three equations for two exponents is one equation too many, but the third agrees with the first two. That is a check of the list.

::: example ex:dan-sound (Newton's speed of sound)
Isaac Newton found @eq:dan-sound with $C = 1$. Find his speed of sound in dry air at 20 °C and at $p = \const{atm}$, where $\rho = \qty{1.204}{kg/m^3}$. Compare it with the measured speed, 343.4 m/s [@cramer1993].

*Newton's value.* $\sqrt{p/\rho} = \sqrt{101\,325/1.204} = 290.1$ m/s.

*Compare.* The measured speed is 18 % higher. The constant is $C = 343.4/290.1 = 1.184$.

*The reason.* Pierre-Simon Laplace saw that a sound wave compresses the gas too fast for heat to flow out. The gas is stiffer than Newton took, by the ratio $\gamma$ of the two heat capacities of the gas. Then $C = \sqrt{\gamma}$, and for air $\gamma = 1.40$ gives $C = 1.183$.
:::

Dimensional analysis gave Newton the right form, and the constant was the hard part. It took a century, and physics that the dimensions cannot see: $\gamma$ is a pure number, so it can hide in $C$. For an ideal gas $p/\rho$ is $RT/M$, where $R$ is the gas constant and $M$ the molar mass. So the speed of sound grows as the square root of the absolute temperature (@fig:dan-sound).

::: figure fig:dan-sound {fig=f1-04-sound width=0.8}
The speed of sound in dry air from 0 °C to 30 °C, computed with the formula of Cramer, against two lines from @eq:dan-sound. The lower line has Newton's constant 1, and the upper line has Laplace's constant $\sqrt{1.40}$. The points lie on the upper line.
:::

## The drag at high speed

A ball moves fast through air. The drag force $F$ on it can depend on the density $\rho$ of the air, the speed $v$ of the ball and its area $A$ across the flow. Try $F = C\rho^{x} v^{y} A^{z}$. The equations are $x = 1$ for $\mathsf{M}$, $-y = -2$ for $\mathsf{T}$ and $-3x + y + 2z = 1$ for $\mathsf{L}$. So $y = 2$, $z = 1$, and
$$ F = C \rho v^{2} A . $$
A ball at twice the speed feels 4 times the drag. The list left out the viscosity of the air. That is right for a fast ball and wrong for a slow small one, and Chapter 5 shows how the viscosity enters.

::: check chk:dan-rayleigh
1. A stone falls from rest through the height $h$. The time $t$ of the fall can depend on $h$, $g$ and the mass $m$ of the stone. Find the form of $t$.
2. Why can the speed of sound not depend on the pressure $p$ alone?
3. In the drag law, by what factor does the drag grow when the diameter of the ball doubles at one speed?
:::

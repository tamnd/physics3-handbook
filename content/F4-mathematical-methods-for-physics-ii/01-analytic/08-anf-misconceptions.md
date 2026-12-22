---
title: Misconceptions
---

Six wrong ideas about analytic functions and their use are common. Each one below comes with the evidence against it.

::: misconception mis:anf-any-function (Every smooth function of x and y is a function of z)
Every pair $u(x, y)$, $v(x, y)$ is a map of the plane, but only the maps that pass the Cauchy-Riemann test have a complex derivative (@sec:anf-derivative). The function $|z|^2 = x^2 + y^2$ has smooth partial derivatives of every order, yet it has a derivative at $z = 0$ only. The conjugate $\bar{z}$ has none: its difference quotient is $e^{-2i\alpha}$, which changes with the direction $\alpha$ of the step.
:::

::: misconception mis:anf-two-derivatives (The complex derivative is two real derivatives side by side)
The four partial derivatives $u_x$, $u_y$, $v_x$, $v_y$ of a map are four numbers. The complex derivative is one complex number, the same for every direction of the step, so the Cauchy-Riemann equations tie the four numbers into two (@sec:anf-derivative). It acts as one turn and one stretch: for $z^2$ at $1 + 0.5i$ the derivative $2 + i$ stretches every small step by $2.236$ and turns it by $26.57^\circ$, while a general map stretches different directions by different amounts.
:::

::: misconception mis:anf-log-one-value (The logarithm of a complex number has one value)
The logarithm has the values $\ln|z| + i(\theta + 2\pi k)$ for every whole number $k$, and its principal value jumps by $2\pi$ across the cut: $\ln(-1 + 0.01i)$ and $\ln(-1 - 0.01i)$ have the imaginary parts $3.131593$ and $-3.131593$ (@sec:anf-maps). The jump has a meaning in physics. For a line charge it is the jump $\lambda/\varepsilon_0$ of $\psi$, Gauss's law (@sec:anf-potentials), and for a vortex it is the circulation $\Gamma$ (@sec:anf-flows).
:::

::: misconception mis:anf-field-lines-real (The field lines are the level curves of the real part of the complex potential)
The level curves of the real part $\phi$ are the equipotentials, and the field lines are the level curves of the imaginary part $\psi$ (@sec:anf-potentials). For a line charge, $\phi$ is constant on circles and $\psi$ on rays, and the field points along the rays. The sheet of the lab shows the same: its equipotentials are circles round the disc (@lab:anf-graphite-potential).
:::

::: misconception mis:anf-keeps-lengths (A conformal map keeps lengths)
A conformal map keeps angles, and it stretches lengths by $|f'|$, which changes from point to point (@sec:anf-conformal). Under $w = z^2$ a small square at $1 + 0.5i$ grows by the factor $2.236$ and one at $0.1$ shrinks by the factor $0.2$. The Joukowski map flattens the circle $|z| = a$, of length $2\pi a$, onto a segment of length $4a$. Where $f' = 0$ it does not even keep angles: $z^2$ opens the right angle of a corner to a straight angle.
:::

::: misconception mis:anf-pushes-cylinder (An ideal flow pushes a cylinder downstream)
In an ideal flow the pressure on the wall is the same at $\theta$ and at $180^\circ - \theta$, so the push on the front and the push on the back cancel (@sec:anf-flows). For the cylinder in water of @ex:anf-cylinder-water the pressure is $p_\infty + \qty{125}{Pa}$ at both stagnation points and $p_\infty - \qty{375}{Pa}$ at the top and the bottom. A circulation adds a lift across the stream, and still no drag. The drag of a real cylinder comes from the viscosity that the ideal flow leaves out: behind the cylinder the flow separates from the wall, and the pressure there stays low.
:::

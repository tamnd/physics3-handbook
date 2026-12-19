---
title: Energy diagrams
---

Conservation of energy gives the speed of a body at each point of its path. For motion along a line it gives more. One graph, the potential energy against the position, shows where the body can go, where it turns back, where it can rest and how fast it oscillates. This section reads that graph.

## The diagram and the turning points

A body moves along the $x$ axis, and only a conservative force with the potential energy $U(x)$ does work on it. Its mechanical energy $E$ is constant, so
$$ \tfrac12 mv^2 = E - U(x) . $$ {#eq:kinetic-from-diagram}
The left side cannot be negative. So the body can be only where $U(x) \le E$.

::: definition def:energy-diagram (Energy diagram)
An **energy diagram** of a body that moves along a line is the graph of its potential energy $U(x)$, with a horizontal line at the height of its mechanical energy $E$.
:::

@fig:energy-diagram-general shows an energy diagram with a [well]{.idx key="potential well"} and a hill. At each $x$ the gap from the curve up to the line is the kinetic energy of @eq:kinetic-from-diagram. Where the curve rises above the line, the kinetic energy would be negative, so the body cannot go there.

::: definition def:turning-point (Turning point)
A **turning point** is a position where $U(x) = E$. There the kinetic energy is zero and the body stops for an instant.
:::

At a turning point the force $F_x = -\mathrm{d}U/\mathrm{d}x$ of @eq:force-from-u points back into the region where the body may move, because $U$ rises out of that region. So the body turns back. Between two turning points the body moves back and forth for ever, and we call the [motion bound]{.idx key="bound motion"}. With only one turning point, or none, the body can move off to infinity.

::: figure fig:energy-diagram-general {fig=m1-06-energy-diagram-general width=1 interactive=energy-diagram-general}
An energy diagram with a wall on the left, a well and a hill. For the energy $E_1$ the body moves back and forth in the well between the turning points $x_1$ and $x_2$. For $E_2$ there are two allowed regions: a body in the well stays there, and a body that comes from the right turns back at $x_4$. For $E_3$, above the hill, the body crosses the hill and turns back only at the wall. The shaded bands are the allowed regions. On the site you drag the line $E$; the turning points follow, and a ball moves in the well.
:::

The diagram also tells which [allowed region]{.idx} a body is in. For $E_2$ in @fig:energy-diagram-general the same energy gives two kinds of motion. The start decides between them, because the body cannot cross the hill between the regions.

## Equilibrium and stability

The force is minus the slope of the curve. Where the curve falls to the right, the force points to the right, so the force always points downhill on the diagram. Where the slope is zero, there is no force, and a body at rest there stays at rest. Such a point $x_0$ is an equilibrium. What happens after a small push depends on the shape of the curve near $x_0$, as @fig:u-second-derivative shows.

::: definition def:stable-equilibrium (Stable equilibrium)
An equilibrium $x_0$, where $U'(x_0) = 0$, is a **stable equilibrium** if after a small push the body stays near $x_0$ for all time. It is [unstable]{.idx key="equilibrium!unstable"} if a small push can take the body far away.
:::

Look at the sign of the second derivative. If $U''(x_0) > 0$, then $U$ has a minimum at $x_0$. On each side the slope points up and away, so the force points back toward $x_0$. A small push gives the body a small kinetic energy, so its energy line lies a little above the bottom of the well. The turning points are close to $x_0$, and the body cannot leave. The equilibrium is stable. If $U''(x_0) < 0$, then $U$ has a maximum, the force points away on each side, and the equilibrium is unstable. If $U''(x_0) = 0$, the test says nothing, and you must look at the shape of $U$ further out. A flat piece of $U$ gives a neutral equilibrium: a body pushed there moves on at constant speed.

::: figure fig:u-second-derivative {fig=m1-06-u-second-derivative width=1}
Three equilibria, where the slope of $U$ is zero. (a) At a minimum, $U'' > 0$: the force points back toward the equilibrium, which is stable. (b) At a maximum, $U'' < 0$: the force points away, and the equilibrium is unstable. (c) On a flat piece, $U'' = 0$: there is no force near the point, and the equilibrium is neutral. The arrows show the force on a body a little to each side.
:::

::: example ex:cubic-equilibria (The equilibria of a cubic potential)
<!-- phb:allow U003 b is a length and s = x/b is a pure number; quantities.yaml gives b and s other meanings -->
A body of mass $m = \qty{0.50}{kg}$ moves along a line with the potential energy $U(x) = U_0\,(s^3 - 3s)$, where $s = x/b$, $U_0 = \qty{1.0}{J}$ and $b = \qty{1.0}{m}$. Find the equilibria and their stability. Which energies give bound motion?

<!-- phb:allow U003 s = x/b is a pure number, b is a length, and U' and U'' are the derivatives of U with respect to x -->
*Solution.* The slope is $U'(x) = (3U_0/b)(s^2 - 1)$. It is zero at $s = \pm 1$, so at $x = -\qty{1.0}{m}$ and at $x = +\qty{1.0}{m}$. The second derivative is $U''(x) = 6U_0 s/b^2$. At $x = +\qty{1.0}{m}$ it is $+\qty{6.0}{J/m^2}$, so that point is a stable equilibrium, with $U = -\qty{2.0}{J}$. At $x = -\qty{1.0}{m}$ it is $-\qty{6.0}{J/m^2}$, so that point is unstable, with $U = +\qty{2.0}{J}$. A body in the well has bound motion if its energy lies between $-\qty{2.0}{J}$ and $+\qty{2.0}{J}$, below the top of the hill on the left. For $E = 0$ the turning points solve $s^3 - 3s = 0$ in the well: $x = 0$ and $x = \sqrt3\,b = \qty{1.7}{m}$.

*Check.* For large positive $x$ the term $s^3$ wins, and $U$ rises without end. For large negative $x$ it falls without end. So a body with $E > \qty{2.0}{J}$ crosses the hill and moves off to the left for ever, as the diagram predicts.
:::

## Small oscillations

Near the bottom of any smooth well, the curve looks like a parabola. [Taylor's theorem]{.idx} (math3:N1, Chapter 9) makes this exact to second order, and the parabola is the potential energy of a spring.

::: derivation der:small-oscillations (Small oscillations about a minimum)
Let $x_0$ be a minimum of $U$, with $U'(x_0) = 0$ and $U''(x_0) > 0$. Taylor's theorem gives
<!-- phb:allow U003 U'' is the second derivative of U with respect to x, not U -->
$$ U(x) = U(x_0) + \tfrac12 U''(x_0)\,(x - x_0)^2 + \dots , $$
<!-- phb:allow U003 U'' is the second derivative of U with respect to x, not U -->
with no term of first order, because the slope is zero. Near $x_0$ the force is $F_x = -U''(x_0)(x - x_0)$, the force of a spring with the constant $k = U''(x_0)$. A body of mass $m$ on a spring oscillates with the angular frequency $\sqrt{k/m}$ (M2). So the body oscillates about $x_0$ with
<!-- phb:allow U003 U'' is the second derivative of U with respect to x, not U -->
$$ \omega = \sqrt{\frac{U''(x_0)}{m}} $$ {#eq:small-oscillation}
when the amplitude is small enough that the terms of higher order do not matter.
:::

@fig:small-oscillation-parabola shows a well and the parabola that fits its bottom. For a small energy the turning points of the two curves agree, and the motion is that of the spring. For a larger energy they differ, and the frequency changes. The body of @ex:cubic-equilibria oscillates about $x = \qty{1.0}{m}$ with $\omega = \sqrt{(\qty{6.0}{J/m^2})/(\qty{0.50}{kg})} = \qty{3.5}{rad/s}$, when the amplitude is small.

::: figure fig:small-oscillation-parabola {fig=m1-06-small-oscillation-parabola width=1 interactive=small-oscillation-parabola}
The well $U(x)$ of @ex:cubic-equilibria (black) and the parabola $U(x_0) + \tfrac12 U''(x_0)(x - x_0)^2$ that fits its bottom (coloured). For the low energy $E_a$ the turning points of the well and of the parabola nearly agree. For the higher energy $E_b$ the well is wider on the left and narrower on the right, so the motion is no longer that of a spring. On the site you set the amplitude and watch a body move in the well and in the parabola side by side.
:::

::: model mod:lennard-jones (The Lennard-Jones potential)
Two atoms of a noble gas at the distance $r$ have the potential energy
$$ U(r) = 4\varepsilon \left[ \left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6} \right] . $$ {#eq:lennard-jones}
The term in $r^{-12}$ is a steep wall: the atoms repel when their electron clouds overlap. The term in $r^{-6}$ is a weak attraction at larger distances. The depth $\varepsilon$ and the size $\sigma$ come from measurements on the gas. For [argon]{.idx} $\varepsilon = \qty{1.66e-21}{J}$, which is $k_B \times \qty{120}{K}$, and $\sigma = \qty{0.34}{nm}$ [@rahman1964].
:::

@fig:lennard-jones shows the potential and its force. The minimum is where $U'(r) = 0$. This gives $r_0 = 2^{1/6}\sigma$, the [length of the bond]{.idx key="bond length"}, with $U(r_0) = -\varepsilon$. For $r < r_0$ the force pushes the atoms apart, and for $r > r_0$ it pulls them together.

::: figure fig:lennard-jones {fig=m1-06-lennard-jones width=1}
(a) The Lennard-Jones potential of two argon atoms, in units of $\varepsilon$, against their distance in units of $\sigma$. The minimum at $r_0 = 2^{1/6}\sigma$ is the bond length, and its depth is $\varepsilon$. The dashed parabola fits the bottom of the well. (b) The force $F_r = -\mathrm{d}U/\mathrm{d}r$ on one atom, in units of $\varepsilon/\sigma$: positive, a push, inside $r_0$, and negative, a pull, outside it.
:::

::: example ex:lennard-jones-frequency (The vibration of an argon molecule)
Two argon atoms, each of mass $m = \qty{6.63e-26}{kg}$, form a weak molecule in the potential of @mod:lennard-jones. Find the bond length, the spring constant $U''(r_0)$ of the bond and the angular frequency of small vibrations.

<!-- phb:allow U003 U'' is the second derivative of U with respect to r, not U -->
*Solution.* The bond length is $r_0 = 2^{1/6} \times \qty{0.34}{nm} = \qty{0.38}{nm}$. Differentiate @eq:lennard-jones twice: $U''(r) = 4\varepsilon\left(156\,\sigma^{12}/r^{14} - 42\,\sigma^6/r^8\right)$. At $r_0$, $(\sigma/r_0)^6 = \tfrac12$ and $(\sigma/r_0)^{12} = \tfrac14$, so $U''(r_0) = (4\varepsilon/r_0^2)(39 - 21) = 72\,\varepsilon/r_0^2$. With $r_0^2 = 2^{1/3}\sigma^2$,
<!-- phb:allow U003,N001 U'' is the second derivative of U with respect to r, not U; epsilon and sigma are the parameters of the model, with their values in the example -->
$$ U''(r_0) = \frac{72\,\varepsilon}{2^{1/3}\sigma^2} = 57.1\,\frac{\varepsilon}{\sigma^2} = \qty{0.82}{N/m} . $$
Both atoms move. Chapter 7 shows that their distance then changes as for one body with half the mass of an atom, $m/2 = \qty{3.32e-26}{kg}$. @eq:small-oscillation gives
$$ \omega = \sqrt{\frac{\qty{0.82}{N/m}}{\qty{3.32e-26}{kg}}} = \qty{5.0e12}{rad/s} , $$
a period of 1.3 ps.

*Check.* The bond is softer than a spring in the lab, but the mass is tiny, so the frequency is high. The well is shallow: at room temperature the energy of the random motion of a molecule, $k_B T$, is about $2.4\,\varepsilon$. So two argon atoms that meet at room temperature fly apart again, and argon is a gas.
:::

## The time from the energy

The energy gives the speed at each point, so it also gives the time. From @eq:kinetic-from-diagram, $\mathrm{d}x/\mathrm{d}t = \pm\sqrt{2(E - U)/m}$. Separate the variables:

::: derivation der:time-from-energy (The time from the energy)
On a piece of the path where the body moves to the right,
$$ t_2 - t_1 = \int_{x_1}^{x_2} \frac{\mathrm{d}x}{\sqrt{2\,(E - U(x))/m}} . $$ {#eq:time-integral}
In a well, the body goes from one turning point to the other and back, so the period is twice the integral between the turning points:
$$ T = 2\int_{x_1}^{x_2} \frac{\mathrm{d}x}{\sqrt{2\,(E - U(x))/m}} . $$ {#eq:period-integral}
:::

At the turning points the denominator is zero, but the integral is finite: near a turning point $E - U$ grows in proportion to the distance from it, and $\int \mathrm{d}u/\sqrt{u}$ converges. A program that computes the integral must still treat the ends with care, for example by a change of variable that removes the square root. For a spring, $U = \tfrac12 kx^2$ and $E = \tfrac12 kA^2$, and @eq:period-integral gives
$$ T = 2\sqrt{\frac{m}{k}}\int_{-A}^{A}\frac{\mathrm{d}x}{\sqrt{A^2 - x^2}} = 2\pi\sqrt{\frac{m}{k}} , $$
the same for every amplitude $A$. In most other wells the period depends on the amplitude. A [pendulum]{.idx sub="period at large amplitude"} of length $L$ is such a case. Its kinetic energy is $\tfrac12 mL^2\dot\theta^2$, so the angle $\theta$ takes the place of $x$, $mL^2$ takes the place of $m$, and $U = mgL(1 - \cos\theta)$. The same steps give
$$ T = 4\sqrt{\frac{L}{2g}}\int_0^{\theta_0}\frac{\mathrm{d}\theta}{\sqrt{\cos\theta - \cos\theta_0}} , $$
where $\theta_0$ is the amplitude. @fig:quadrature-period plots this integral. At $30^\circ$ the period is 1.7 percent longer than $2\pi\sqrt{L/g}$, and at $90^\circ$ it is 18 percent longer.

::: figure fig:quadrature-period {fig=m1-06-quadrature-period width=0.8}
The period of a pendulum, in units of the small-amplitude period $2\pi\sqrt{L/g}$, against its amplitude, from the integral of @eq:period-integral. The horizontal line is the spring, whose period does not depend on the amplitude. The pendulum well is wider than its parabola, so a larger swing takes longer.
:::

The same integral, along the length of a track, answers the first question of "Predict". Both blocks have the speed $v = \sqrt{v_A^2 + 2g(y_A - y)}$ at the height $y$, and the time is $\int \mathrm{d}s/v$ along each track. The curved track is longer, but its block reaches a high speed early. For the dip of @fig:predict-two-tracks the integral is smaller, so its block arrives first. A much deeper dip makes the path so long that the integral grows again.

::: check chk:energy-diagrams
1. In @fig:energy-diagram-general, a body has the energy $E_1$. Where is its speed largest? Where is the force on it largest?
2. A body moves in the potential $U(x) = \tfrac12 kx^2 - \tfrac14 cx^4$ with $k, c > 0$. Find its equilibria and say which are stable.
3. How does the frequency of small oscillations change if the mass doubles? If the well becomes twice as curved at the bottom?
4. Why is the integral of @eq:period-integral finite, although the speed is zero at both ends?
:::

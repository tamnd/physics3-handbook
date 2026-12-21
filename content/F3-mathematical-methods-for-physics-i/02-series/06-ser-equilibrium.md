---
title: Near equilibrium
---

A marble in a bowl, a pendulum, two atoms in a molecule and a bridge in the wind all have a stable equilibrium, and all oscillate about it with a small push. Their forces are different, but near the equilibrium their motion is the same. The reason is the Taylor series of the potential energy.

## The parabola at the bottom

Take a body that moves along one coordinate $x$ in a potential energy $U(x)$, with a minimum at $x_0$. Expand $U$ about the minimum with @eq:ser-taylor:
$$ U(x) = U(x_0) + U'(x_0)\,(x - x_0) + \frac12 U''(x_0)\,(x - x_0)^2 + \frac16 U'''(x_0)\,(x - x_0)^3 + \dots $$
At a minimum the slope is zero, $U'(x_0) = 0$, so the term of first order is missing. The first term that changes with $x$ is the parabola. Close to the minimum, $x - x_0$ is small and the term of third order is small compared with it, so
<!-- phb:allow U003 U''(x_0) is the second derivative, with the units of U divided by a length squared -->
$$ U(x) \approx U(x_0) + \frac12 k\,(x - x_0)^2 , \qquad k = U''(x_0) . $$ {#eq:ser-harmonic}
The force is $F = -\mathrm{d}U/\mathrm{d}x = -k(x - x_0)$, the law of a spring, and a mass $m$ on that spring oscillates with the angular frequency
<!-- phb:allow U003 U''(x_0) is the second derivative, with the units of U divided by a length squared -->
$$ \omega = \sqrt{\frac{k}{m}} = \sqrt{\frac{U''(x_0)}{m}} . $$ {#eq:ser-omega}
This is the **harmonic approximation**: near a minimum, replace the potential energy by the parabola of its Taylor series, and the motion becomes simple harmonic motion with the frequency of @eq:ser-omega. The curvature of the potential at the bottom sets the frequency, and nothing else about the potential matters for small oscillations.

@fig:ser-parabola-minimum shows the idea. For a low energy the body stays in the bottom of the well, where the parabola fits, and the frequency is $\omega$. For a higher energy it goes out to where the curves part, and the frequency changes with the amplitude. That change is the subject of @sec:ser-pendulum.

::: figure fig:ser-parabola-minimum {fig=f3-02-parabola-minimum width=0.85 interactive=parabola-minimum}
A potential energy $U(x)$ with a minimum at $x_0$ (solid) and its parabola $U(x_0) + \tfrac12 k(x - x_0)^2$ (dashed). The two curves agree near the bottom and part farther out. A horizontal line marks an energy $E$; the shaded band is the range of motion, where the parabola is a good model for a low energy. On the site a slider raises $E$, and a readout gives the frequency from the exact potential and from the parabola.
:::

## The pendulum again

For a pendulum the coordinate is the angle $\theta$, and the potential energy is $U = mgL(1 - \cos\theta)$. The series of the cosine, @eq:ser-cos, gives
$$ U = mgL\left(\frac{\theta^2}{2} - \frac{\theta^4}{24} + \dots\right) . $$ {#eq:ser-pendulum-potential}
The parabola is $\tfrac12 mgL\,\theta^2$. The role of the mass is played by the moment of inertia $mL^2$, so the frequency is $\omega = \sqrt{mgL/(mL^2)} = \sqrt{g/L}$, and the period is $T_0 = 2\pi\sqrt{L/g}$. The small-angle rule of the pendulum is the harmonic approximation.

The term $-\theta^4/24$ makes the true well lower than the parabola (@fig:ser-pendulum-potential). The restoring force is weaker than the spring force at large angles, so the pendulum takes longer to come back, and the period grows with the amplitude. At $90^\circ$ the parabola gives $\pi^2/8 = 1.234$ for $U/(mgL)$, against the true value 1. That is the long period of @sec:ser-pendulum, seen in the potential.

::: figure fig:ser-pendulum-potential {fig=f3-02-pendulum-potential width=0.85}
The potential energy of a pendulum, $U/(mgL) = 1 - \cos\theta$ (solid), and the parabola $\theta^2/2$ (dashed), for $\theta$ from $-180^\circ$ to $180^\circ$. The true well is lower than the parabola at large angles, so the restoring force is weaker and the period longer. At $90^\circ$ the parabola is 23 percent too high (accent).
:::

## A marble in a bowl

A bead slides without friction in a round bowl of radius $R$. At the horizontal distance $x$ from the bottom, it is at the height $y = R - \sqrt{R^2 - x^2}$. With the binomial series and the small parameter $x/R$:
$$ y = R\left(1 - \sqrt{1 - x^2/R^2}\right) \approx \frac{x^2}{2R} . $$
The potential energy is $mgy \approx \tfrac12 (mg/R)\,x^2$, so $k = mg/R$, $\omega = \sqrt{g/R}$, and the period is $2\pi\sqrt{R/g}$: the period of a pendulum of length $R$. For a bowl with $R = \qty{0.10}{m}$, the period is \qty{0.63}{s}. A marble that rolls instead of sliding is slower, because part of its energy goes into its spin: for a solid ball the period is $2\pi\sqrt{7R/(5g)} = \qty{0.75}{s}$. A phone video at 240 frames per second can tell the two apart. Try it with a salad bowl.

## Two argon atoms

M1, Chapter 6 models the force between two argon atoms with the Lennard-Jones potential,
$$ U(r) = 4U_0\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right] , $$ {#eq:ser-lennard-jones}
where $r$ is the distance between the atoms, $U_0$ is the depth of the well and $\sigma$ is the distance at which $U = 0$ (@fig:ser-lennard-jones). M1 writes $\varepsilon$ for the depth; this chapter keeps $\varepsilon$ for a small parameter. For argon $U_0/k_B = \qty{120}{K}$ and $\sigma = \qty{0.34}{nm}$ [@rahman1964]. The harmonic approximation gives the frequency at which the pair vibrates.

::: example ex:ser-argon-spring (The spring between two argon atoms)
Find the spring constant of the Lennard-Jones potential at its minimum, and the angular frequency of a pair of argon atoms.

*The minimum.* Set $U'(r) = 0$: $12\sigma^{12}/r^{13} = 6\sigma^6/r^7$, so $r_0 = 2^{1/6}\sigma = \qty{0.382}{nm}$, and $U(r_0) = -U_0$.

<!-- phb:allow U003 U''(x_0) is the second derivative, with the units of U divided by a length squared -->
*The curvature.* Differentiate twice and put in $r_0$: $U''(r_0) = 72U_0/(2^{1/3}\sigma^2) = 57.1\,U_0/\sigma^2$. With $U_0 = \qty{1.66e-21}{J}$ and $\sigma = \qty{0.34}{nm}$, $k = 57.1 \times \qty{1.66e-21}{J}/(\qty{0.34e-9}{m})^2 = \qty{0.82}{N/m}$.

*The frequency.* Two atoms move against each other, so the mass in @eq:ser-omega is the reduced mass, half the mass of one atom: $\mu = \qty{3.32e-26}{kg}$. Then $\omega = \sqrt{k/\mu} = \qty{5.0e12}{rad/s}$, which is the value of M1, Chapter 6. The period is about \qty{1.3}{ps}.

*Check.* Is the vibration small enough for the parabola? The lowest energy that quantum mechanics allows is $\tfrac12\hbar\omega = \qty{2.6e-22}{J}$ above the bottom, 16 percent of the depth $U_0$. So even at rest the pair does not stay near the bottom of the well, and the harmonic frequency is good to tens of percent, not better. A stiff molecule as $\mathrm{N_2}$ sits far lower in its well.
:::

::: figure fig:ser-lennard-jones {fig=f3-02-lennard-jones width=0.85}
The Lennard-Jones potential $U/U_0$ against $r/\sigma$ from 0.95 to 2.5 (solid), and its parabola at the minimum $r_0 = 2^{1/6}\sigma$ (dashed). The horizontal line (accent) is the lowest quantum energy of an argon pair, $0.16\,U_0$ above the bottom. The well is not symmetric: it is steep inside and wide outside.
:::

## When the approximation fails

The harmonic approximation needs two things. The term of third or fourth order must be small in the range of the motion, which limits the amplitude, as the pendulum shows. And $U''(x_0)$ must not be zero. If the bottom of the well is flat, as for $U = cx^4$, there is no parabola, and the period depends on the amplitude even for the smallest swings (@exr:ser-quartic-well). The approximation also needs a minimum. At a maximum $U''(x_0) < 0$, and @eq:ser-omega gives an imaginary $\omega$: the body moves away from the equilibrium at a rate that grows as $e^{\lvert\omega\rvert t}$, like a pencil on its point.

::: check chk:ser-equilibrium
1. A mass $m$ moves in the potential $U(x) = -U_0/(1 + x^2/a^2)$, with $U_0 > 0$. Find the frequency of small oscillations about $x = 0$.
2. Find the period of a bead in a bowl with $R = \qty{0.20}{m}$.
3. A mass hangs on a vertical spring of stiffness $k$. Gravity adds the term $-mgx$ to the potential energy, with $x$ measured down. Show that the frequency of small oscillations is still $\sqrt{k/m}$.
:::

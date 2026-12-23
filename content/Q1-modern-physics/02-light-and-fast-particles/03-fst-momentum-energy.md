---
title: Momentum and energy at high speed
---

The last section left a puzzle. The force on Bertozzi's electrons keeps adding energy, but the speed stays below $c$. So we need a momentum and an energy that grow without limit while the speed does not. Special relativity gives them. Volume R1 derives them from two postulates. The laws of physics are the same in each inertial frame, and light moves at $c$ in each of them. Here we state the results with their conditions and test them on the data. Then Einstein's box shows that energy has mass.

## The Lorentz factor

Every formula of relativity in this chapter contains one function of the speed, so we meet it first. The **Lorentz factor** of a body with the speed $v$ is

$$
\gamma = \frac{1}{\sqrt{1 - v^2/c^2}}.
$$ {#eq:fst-gamma}

It is a pure number, defined for $0 \le v < c$. At rest $\gamma = 1$. It grows slowly at first and then without limit as $v$ nears $c$, @fig:fst-gamma. At $v = 0.5c$, $\gamma = 1.155$; at $0.9c$, 2.294; at $0.99c$, 7.09; at $0.999c$, 22.4. We also write $\beta = v/c$, so that $\gamma = 1/\sqrt{1 - \beta^2}$.

::: figure fig:fst-gamma {fig=q1-02-gamma width=0.8 alt="A plot of the Lorentz factor gamma against v over c from 0 to 1. The curve starts at 1, stays below 1.2 up to 0.5, passes 2.29 at 0.9 and rises steeply toward a dashed vertical line at v over c equal to 1. Points mark the values at 0.5, 0.9 and 0.99."}
The Lorentz factor $\gamma$ against $v/c$. It stays near 1 at low speeds and grows without limit near $c$ (dashed). The points mark $0.5c$, $0.9c$ and $0.99c$.
:::

## Momentum

We need a momentum that stays conserved when bodies move fast. The **relativistic momentum** of a body with the mass $m$ and the velocity $\mathbf{v}$ is

$$
\mathbf{p} = \gamma m\mathbf{v}.
$$ {#eq:fst-momentum}

Here $m$ is the mass of the body, the number that a balance measures when the body is at rest. It is the same at every speed and in every frame. Only $\gamma$ changes with the speed. With this momentum, Newton's second law keeps its form, $\mathbf{F} = \mathrm{d}\mathbf{p}/\mathrm{d}t$, and the total momentum of bodies that collide is conserved in each inertial frame.

Why this form? R1 gives the argument with a glancing collision of two equal balls. One observer sees the balls move apart at a right angle to their first motion, with equal speeds. A second observer moves along the first motion. He measures these sideways speeds with his own clocks, and relativity says that the moving clocks run at different rates. So the sideways speeds differ by a factor $\gamma$. Then the sum of $m\mathbf{v}$ is conserved for one observer but not for the other. The sum of $\gamma m\mathbf{v}$ is conserved for both. Conservation of momentum, the rule of M1 that has never failed, chooses the form of the momentum.

At low speed $\gamma = 1$, and $\mathbf{p} = m\mathbf{v}$ as in M1. Near $c$ the momentum grows without limit, @fig:fst-p-v. This is the answer to Bertozzi's data. The electric force raises the momentum at the steady rate $\mathrm{d}p/\mathrm{d}t = F$. But at large $\gamma$, a large change of $p$ is only a small change of $v$.

::: figure fig:fst-p-v {fig=q1-02-p-v width=0.8 alt="A plot of the momentum in units of m c against v over c from 0 to 1. A straight dashed line from the origin, labelled Newton, reaches 1 at v over c equal to 1. A solid curve, labelled relativity, starts on the line, stays near it up to about 0.3, and then rises above it and grows without limit near v over c equal to 1."}
The momentum $p/(mc)$ against $v/c$. Newton's $p = mv$ (dashed) is a straight line. The momentum of relativity, $\gamma mv$ (solid), agrees with it at low speed and grows without limit as $v$ nears $c$.
:::

## Energy

Bertozzi's calorimeter measured kinetic energy, so we need its formula too. The work-energy theorem did not fail, so we use it with the new momentum.

::: derivation der:fst-kinetic-energy (The kinetic energy of relativity)
A force $\mathbf{F}$ acts on a body that starts at rest. In the time $\mathrm{d}t$ the body moves $\mathbf{v}\,\mathrm{d}t$, and the force does the work $\mathbf{F}\cdot\mathbf{v}\,\mathrm{d}t = \mathbf{v}\cdot\mathrm{d}\mathbf{p}$, with $\mathbf{F} = \mathrm{d}\mathbf{p}/\mathrm{d}t$. The work becomes kinetic energy, so $\mathrm{d}K = \mathbf{v}\cdot\mathrm{d}\mathbf{p}$. With $\mathbf{p} = \gamma m\mathbf{v}$, $\mathrm{d}\mathbf{p} = m(\gamma\,\mathrm{d}\mathbf{v} + \mathbf{v}\,\mathrm{d}\gamma)$. From @eq:fst-gamma, $\mathrm{d}\gamma = \gamma^3\,\mathbf{v}\cdot\mathrm{d}\mathbf{v}/c^2$. So

$$
\mathbf{v}\cdot\mathrm{d}\mathbf{p} = m\gamma\,\mathbf{v}\cdot\mathrm{d}\mathbf{v}\left(1 + \gamma^2\frac{v^2}{c^2}\right) = m\gamma^3\,\mathbf{v}\cdot\mathrm{d}\mathbf{v} = mc^2\,\mathrm{d}\gamma,
$$

because $1 + \gamma^2v^2/c^2 = \gamma^2$. Add up from rest, where $\gamma = 1$, to the speed $v$:

$$
K = (\gamma - 1)mc^2.
$$ {#eq:fst-kinetic}
:::

Write the result as $\gamma mc^2 = K + mc^2$. The **relativistic energy** of a free body of the mass $m$ is

$$
E = \gamma mc^2,
$$ {#eq:fst-energy}

and at rest it is the **rest energy**

$$
E_0 = mc^2.
$$ {#eq:fst-rest-energy}

So the energy of a free body is its rest energy plus its kinetic energy, $E = E_0 + K$. This holds under four conditions. The body is free, so a potential energy is a separate term. The mass $m$ is its mass at rest, and $v < c$. And $E$, $p$ and $K$ are measured in one inertial frame. Unlike a potential energy, the rest energy is not a matter of choice of zero. The next part of this section shows why: a body that loses energy loses mass.

From a kinetic energy, @eq:fst-kinetic gives $\gamma = 1 + K/(mc^2)$, and @eq:fst-gamma then gives the speed,

$$
\frac{v}{c} = \sqrt{1 - \frac{1}{\gamma^2}}, \qquad \gamma = 1 + \frac{K}{mc^2}.
$$ {#eq:fst-speed-from-k}

For an electron, $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$ (@sec:fst-units). The ratio $K/(m_\mathrm{e}c^2)$ sets everything: at $K = m_\mathrm{e}c^2$, $\gamma = 2$ and $v = 0.866c$.

::: example ex:fst-one-mev (An electron of 1 MeV)
Find the speed of an electron with $K = \qty{1.00}{MeV}$, by Newton and by relativity, and compare with Bertozzi's run at that energy.

By Newton, @eq:fst-newton-speed, $v/c = \sqrt{2K/(m_\mathrm{e}c^2)} = \sqrt{2 \times 1.00/0.511} = 1.98$, faster than light. By @eq:fst-speed-from-k, $\gamma = 1 + 1.00/0.511 = 2.957$ and $v/c = \sqrt{1 - 1/2.957^2} = 0.941$. The time for $\qty{8.4}{m}$ is $L/v = \qty{2.98e-8}{s}$. Bertozzi measured $\qty{3.08e-8}{s}$, a speed of $0.910c$. Newton's time, $\qty{1.42e-8}{s}$, is less than half of the measured time.
:::

@fig:fst-bertozzi-beta compares the five runs with both formulas. The time that relativity predicts is $\qty{3.25e-8}{s}$, $\qty{2.98e-8}{s}$, $\qty{2.90e-8}{s}$, $\qty{2.82e-8}{s}$ and $\qty{2.80e-8}{s}$, from the lowest energy to the highest. Four runs agree with it to $\qty{0.03e-8}{s}$ or better. The run at $\qty{1.0}{MeV}$ is $\qty{0.10e-8}{s}$ slow, 3.5 percent. Newton's times are too short by factors from 1.6 to 7.7. The data lab of this chapter (@sec:fst-bertozzi-lab) asks how well the five runs fix $m_\mathrm{e}c^2$.

::: figure fig:fst-bertozzi-beta {fig=q1-02-bertozzi-beta width=0.8 interactive=bertozzi-speed alt="A plot of v over c against K over m e c squared, on a log axis from 0.1 to 100. A dashed curve labelled Newton rises as the square root of 2 K over m c squared and leaves the top of the plot at v over c equal to 2. A solid curve labelled relativity rises and bends over to approach the dashed horizontal line at 1. Five points from Bertozzi's runs lie on or near the solid curve, at 0.87, 0.91, 0.96, 0.99 and 1.00; the point at 0.91 lies a little below the curve."}
The speed $v/c$ of Bertozzi's electrons against $K/(m_\mathrm{e}c^2)$, on a log axis. Newton's rule (dashed) passes $c$ at $K = \frac{1}{2}m_\mathrm{e}c^2$. The curve of relativity, @eq:fst-speed-from-k (solid), approaches $c$ and passes through the data. In the moving version you choose $K$ and a time, and see where the electrons of Newton and of relativity are on the $\qty{8.4}{m}$ path.
:::

## Slow bodies: the Taylor series

Newton's formulas work for cars, planets and molecules. So for $v \ll c$ the formulas of relativity must give those of M1. To see how, we expand the Lorentz factor in a series. The Taylor series of $(1 - x)^{-1/2}$ about $x = 0$ is $1 + \frac{1}{2}x + \frac{3}{8}x^2 + \cdots$ for $|x| < 1$ (math3:N1, Chapter 9). With $x = v^2/c^2$,

::: derivation der:fst-k-series (The kinetic energy at low speed)
$\gamma = 1 + \frac{1}{2}\frac{v^2}{c^2} + \frac{3}{8}\frac{v^4}{c^4} + \cdots$, so by @eq:fst-kinetic

$$
K = (\gamma - 1)mc^2 = \frac{1}{2}mv^2 + \frac{3}{8}\frac{mv^4}{c^2} + \cdots
$$ {#eq:fst-k-series}

The first term is the kinetic energy of M1. The second, divided by the first, is $\frac{3}{4}v^2/c^2$.
:::

So $\frac{1}{2}mv^2$ is the first term of the true kinetic energy, and its error grows as $v^2/c^2$. At $v = 0.1c$ the true $K$ is 1.0076 times $\frac{1}{2}mv^2$, and at $0.3c$ it is 1.073 times. At $0.5c$ it is 1.238 times, and at $0.9c$ it is 3.20 times, @fig:fst-k-v. For a car at $\qty{30}{m/s}$, $\frac{3}{4}v^2/c^2 = 7.5 \times 10^{-15}$, and nobody can see it. @sec:fst-units turns this into a rule for when relativity is necessary.

::: figure fig:fst-k-v {fig=q1-02-k-v width=1 alt="Two plots against v over c from 0 to 1. Left: the kinetic energy in units of m c squared. A dashed curve labelled Newton rises to 0.5 at v over c equal to 1. A solid curve labelled relativity lies on it at low speed, rises above it after about 0.4, and grows without limit near 1. Right: the ratio of the two kinetic energies, relativity over Newton. It starts at 1, is 1.07 at 0.3 and 1.24 at 0.5, and rises steeply near 1; points mark 0.3, 0.5 and 0.9, where it is 3.20."}
The kinetic energy at high speed. (a) $K/(mc^2)$ by Newton (dashed) and by relativity (solid). (b) The ratio $(\gamma - 1)mc^2/(\frac{1}{2}mv^2)$. It is 1.07 at $0.3c$, 1.24 at $0.5c$ and 3.20 at $0.9c$.
:::

## Energy has mass

The rest energy is more than a constant that we add. In 1905 Einstein found that a body that sends out the energy $E$ as light loses the mass $E/c^2$ [@einstein1905e]. In 1906 he gave a simpler argument, with a box [@einstein1906].

::: derivation der:fst-box (Einstein's box)
A closed box of the mass $M$ and the length $L$ is at rest in empty space, @fig:fst-einstein-box. The left wall sends a flash of light with the energy $E$ toward the right wall. By @eq:fst-light-momentum the flash carries the momentum $E/c$ to the right. So, by the conservation of momentum, the box moves to the left with the momentum $E/c$, at the speed $E/(Mc)$. Take $E/c^2 \ll M$, so that the box moves much slower than light. The flash takes the time $L/c$ to reach the right wall, where it is absorbed, and the box stops. In that time the box moves to the left by

$$
\Delta x = \frac{E}{Mc}\cdot\frac{L}{c} = \frac{EL}{Mc^2}.
$$ {#eq:fst-box-shift}

No outside force acts, so the centre of mass of the box and its contents cannot move. The box moved left, so something of mass $m$ moved right, by the length $L$: $mL = M\Delta x$. The only thing that moved right is the energy $E$. So $m = M\Delta x/L = E/c^2$.
:::

The argument needs care. It takes the box as rigid, and it ignores the change of $L/c$ by the motion of the box. Both are small when $\Delta x \ll L$, and R1 removes them. The result is general. A body that gains the energy $E$ gains the mass $E/c^2$. The energy can come as heat, as light or as the energy of a spring. Mass and rest energy are one quantity in two units, joined by @eq:fst-rest-energy.

How large is the effect? For $M = \qty{1}{kg}$, $L = \qty{1}{m}$ and $E = \qty{1}{J}$, the box moves at $\qty{3.3e-9}{m/s}$ for $\qty{3.3e-9}{s}$. Then $\Delta x = \qty{1.1e-17}{m}$, about a hundredth of the radius of a proton. No experiment can see the shift of the box. Instead we see the mass of energy where the energy is a larger part of $mc^2$: in nuclei (Chapter 6) and in stars.

::: figure fig:fst-einstein-box {fig=q1-02-einstein-box width=1 alt="Three drawings of a long closed box, one above the other, with a dashed vertical line through the centre of mass. Top: a flash leaves the left wall, with an arrow E over c to the right, and the box gets an arrow to the left. Middle: the flash is halfway along the box, and the box has moved a little to the left. Bottom: the flash is absorbed at the right wall, the box is at rest, shifted to the left by delta x. The dashed line of the centre of mass stays in the same place in all three drawings."}
Einstein's box. A flash with the energy $E$ crosses the box from the left wall to the right wall, and the box recoils to the left by $\Delta x$ (much larger in the drawing than in fact). The centre of mass of the whole (dashed) does not move, so the energy carried the mass $E/c^2$ to the right.
:::

::: example ex:fst-sun-mass (The Sun loses mass)
The Sun sends out the power $\qty{3.828e26}{W}$ as light [@prsa2016]. How much mass does it lose each second? What part of its mass is that over its age of about $4.6 \times 10^9$ years?

In one second the Sun sends out the energy $\qty{3.828e26}{J}$, so it loses the mass $\qty{3.828e26}{J}/(\const{c})^2 = \qty{4.26e9}{kg}$, four million tonnes each second. The mass of the Sun is $\qty{1.988e30}{kg}$. Over $4.6 \times 10^9$ years, at the same power, it loses $\qty{4.26e9}{kg/s} \times \qty{1.45e17}{s} = \qty{6.2e26}{kg}$, a part $3.1 \times 10^{-4}$ of its mass. The energy comes from the fusion of hydrogen in the core, the subject of Chapter 6.
:::

In chemistry the change of mass is too small to weigh. Burning $\qty{1}{kg}$ of methane gives about $\qty{50}{MJ}$ of heat. So the products are lighter than the fuel and the oxygen by $\qty{50e6}{J}/(\const{c})^2 = \qty{5.6e-10}{kg}$, less than a microgram.

::: check chk:fst-momentum-energy
1. Find $\gamma$ at $v = 0.6c$, and the momentum of a proton at that speed in units of $m_\mathrm{p}c$.
2. An electron has $\gamma = 3$. What is its kinetic energy in units of $m_\mathrm{e}c^2$?
3. In Einstein's box, why must the energy carry mass?
:::

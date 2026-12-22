---
title: Notes
---

## History

::: note {for=history}
In the First Day of his *Two New Sciences* of 1638, Galileo states that a pendulum makes its swings in the same time, whether they are large or small [@galilei1914]. He had tested it with two equal pendulums let go from different heights. The claim holds well for small swings, and the difference that @fig:sho-pendulum-amplitude shows was too small for his clocks to see. Huygens built the first pendulum clock in 1656. In his *Horologium oscillatorium* of 1673 he showed that a bob on a circle is not exactly isochronous and that a bob on a cycloid is. He also found the period of a rigid body of any shape [@huygens1986]. Hooke published his law in 1676 as the anagram "ceiiinosssttuv", and explained it in 1678 as *ut tensio, sic vis*: as the stretch, so the force. Hooke saw that a force of this kind makes the swings of a spring take the same time, and used it in the balance spring of a watch.
:::

## Where it goes

Chapter 2 adds friction. The amplitude then falls, and the quality factor measures how slowly. Chapter 3 drives the oscillator with a periodic force and finds resonance, and the complex amplitude of @sec:sho-complex does most of the work there. Chapter 4 couples two oscillators and finds their normal modes, each of which is a simple harmonic oscillator of this chapter. Chapter 5 puts many oscillators in a row, and Chapter 6 lets their number grow without limit, which gives the wave equation. Chapter 9 writes almost every motion as a sum of harmonic oscillations. Outside this volume, E1 Chapter 11 finds the same equation for the charge in a circuit. The volume on thermal physics gives each oscillator in a solid the mean energy $k_\mathrm{B}T$, and the volume on quantum mechanics finds that the energy of an oscillator comes in steps of $\hbar\omega_0$.

## The exact period of a pendulum

M1 Chapter 6 wrote the period of a pendulum at the amplitude $\theta_0$ as an integral (@eq:period-integral). The integral is a complete elliptic integral, and Gauss found a fast way to compute it. Start with $a_0 = 1$ and $b_0 = \cos(\theta_0/2)$, and repeat the two steps $a_{n+1} = \tfrac12(a_n + b_n)$ and $b_{n+1} = \sqrt{a_n b_n}$. The two numbers meet at a common limit, the arithmetic-geometric mean $M$, and
$$ T = \frac{T_0}{M\left(1, \cos(\theta_0/2)\right)} . $$
For $\theta_0 = 60^\circ$, $b_0 = 0.8660$, and two steps give $M = 0.93181$ and $T = 1.0732\,T_0$, the value of @ex:sho-pendulum-60. Each step doubles the number of correct digits. The figures of @sec:sho-examples use this rule. The first terms of the series of $T$ in powers of $\theta_0$ are $T_0\left(1 + \theta_0^2/16 + 11\theta_0^4/3072 + \dots\right)$, and @eq:sho-pendulum-correction keeps the first two.

## The exact mass of a spring

@der:sho-spring-mass assumes that the spring stretches evenly at each instant. That is true only when the spring is light, because the coils need time to pass on a change of force from one end to the other. Chapter 6 treats the spring as a medium that carries waves, and finds the exact condition for the lowest mode of a spring of mass $m_\mathrm{s}$ that carries the load $m$. Write $\beta = \omega_0\sqrt{m_\mathrm{s}/k}$. Then
$$ \beta\tan\beta = \frac{m_\mathrm{s}}{m} . $$
For a light spring, $\beta$ is small and $\tan\beta \approx \beta + \beta^3/3$, and the condition gives back $\omega_0^2 = k/(m + m_\mathrm{s}/3)$. Define $m_\mathrm{eff}$ by $\omega_0^2 = k/(m + m_\mathrm{eff})$ for every ratio. Then $m_\mathrm{eff}/m_\mathrm{s}$ is 0.3355 for $m_\mathrm{s}/m = 0.1$, 0.338 for 0.22, the first row of the lab, 0.351 for 1 and 0.362 for 2. The rule $m_\mathrm{s}/3$ is good to 1.4 percent in the lab and to 5 percent for a spring as heavy as its load. The rule is known as Rayleigh's value, because it comes from the energy method of Lord Rayleigh [@rayleigh1877], which assumes a shape of the motion as the derivation does.

## Other books

French [@french1971waves] treats the harmonic oscillator, the rotating arrow and the free vibrations of real systems in his first three chapters, at the level of this volume, with many measured examples. Feynman, Leighton and Sands [@feynman1963, Chapter 21] derive the oscillator and its complex form in a few pages, and use it for resonance in the chapters after it. Morin [@morin2008, Chapter 4] has harder problems on oscillators, most with full solutions. Staacks and his colleagues [@staacks2018] describe phyphox, the app that the opening and the lab of this chapter use.

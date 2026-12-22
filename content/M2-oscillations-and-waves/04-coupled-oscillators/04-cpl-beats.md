---
title: Beats and the transfer of energy
---

We can now go back to the two bottles and to the question of the chapter. You pull one bottle aside and leave the other at rest. This start is not a normal mode, so the motion is a sum of the two modes of @sec:cpl-normal-modes, with two different frequencies. In this section we add them, and the sum turns out to be a slow exchange of the motion between the two oscillators.

## Starting one oscillator

Let block 1 start at $x_1 = A$ and block 2 at $x_2 = 0$, both at rest. @sec:cpl-normal-modes found that $q_1 = A\cos\omega_1 t$ and $q_2 = A\cos\omega_2 t$, so by @eq:cpl-general
$$ x_1 = \tfrac12 A(\cos\omega_1 t + \cos\omega_2 t), \qquad x_2 = \tfrac12 A(\cos\omega_1 t - \cos\omega_2 t). $$
A sum of two cosines is a product of two cosines.

::: derivation der:cpl-beat-sum (The sum of two cosines)
Write $\omega_1 t = \bar\omega t - \tfrac12(\omega_2 - \omega_1)t$ and $\omega_2 t = \bar\omega t + \tfrac12(\omega_2 - \omega_1)t$. The formulas $\cos(\theta \mp \phi) = \cos\theta\cos\phi \pm \sin\theta\sin\phi$ for the cosine of a difference and of a sum give
$$ \cos\omega_1 t + \cos\omega_2 t = 2\cos\bar\omega t\,\cos\tfrac12(\omega_2 - \omega_1)t, \qquad \cos\omega_1 t - \cos\omega_2 t = 2\sin\bar\omega t\,\sin\tfrac12(\omega_2 - \omega_1)t. $$
So the motion of the two blocks is
$$ x_1 = A\cos\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big)\cos\bar\omega t, \qquad x_2 = A\sin\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big)\sin\bar\omega t, \qquad \bar\omega = \frac{\omega_1 + \omega_2}{2}. $$ {#eq:cpl-beats}
:::

::: lean der:cpl-beat-sum
Lean checks the two formulas for the sum and the difference of two cosines, for all real $\omega_1$, $\omega_2$ and $t$. For any real $A$, it also checks that $\tfrac12 A(\cos\omega_1 t + \cos\omega_2 t)$ and $\tfrac12 A(\cos\omega_1 t - \cos\omega_2 t)$ are the two products of @eq:cpl-beats. It uses the formulas of Mathlib for the cosine of a sum and of a difference.
:::

When the two normal frequencies are close, each line of @eq:cpl-beats is a fast oscillation at the mean angular frequency $\bar\omega$, multiplied by a slow factor. The slow factor acts as an amplitude that changes with time, the [envelope]{.idx} of the motion. The envelope of block 1 starts at $A$ and falls to zero, while the envelope of block 2 starts at zero and grows to $A$. Then the roles change. This slow exchange of the motion is called **beats**. @fig:cpl-beats shows it for two pendulums.

::: figure fig:cpl-beats {fig=m2-04-beats width=1}
Beats of two pendulums of length \qty{1.00}{m} with the coupling ratio $\varepsilon = 0.05$, when pendulum 1 starts at \qty{5}{cm} and pendulum 2 at rest. The dashed curves are the envelopes $\pm A\cos\frac{(\omega_2 - \omega_1)t}{2}$ and $\pm A\sin\frac{(\omega_2 - \omega_1)t}{2}$. One beat period $T_\mathrm{b}$ is marked.
:::

## The beat period

The envelope of block 1 is $|A\cos\frac12(\omega_2 - \omega_1)t|$. It goes to zero and back to $A$ in the time that $\frac12(\omega_2 - \omega_1)t$ takes to grow by $\pi$. This time is the [beat period]{.idx}:
$$ T_\mathrm{b} = \frac{2\pi}{\omega_2 - \omega_1}, \qquad f_\mathrm{b} = \frac{1}{T_\mathrm{b}} = f_2 - f_1 . $$ {#eq:cpl-beat-period}
The [beat frequency]{.idx} $f_\mathrm{b}$ is the difference of the two frequencies of the modes. Block 1 is at rest, with the whole motion in block 2, at $t = T_\mathrm{b}/2$, and again after each beat period.

Neither block oscillates only at $\omega_1$ or only at $\omega_2$. Each block makes fast swings at $\bar\omega$, and the size of the swings changes slowly. The beat frequency is not a third frequency of the motion. It is the rate at which the two modes go into and out of step. At $t = 0$ the two modes add at block 1 and cancel at block 2. Mode 2 is faster, so it gains on mode 1, and after half a beat period it is half a cycle ahead. Then the modes cancel at block 1 and add at block 2.

::: example ex:cpl-one-block (Starting one block)
The blocks of @ex:cpl-modes have $\omega_1 = \qty{10.0}{rad/s}$ and $\omega_2 = \qty{11.83}{rad/s}$. Block 1 starts at \qty{2.0}{cm} and block 2 at rest. Find the beat period, and the number of fast swings before block 1 first stops.

$T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1) = \qty{3.43}{s}$. The mean angular frequency is $\bar\omega = \qty{10.92}{rad/s}$, so a fast swing takes $2\pi/\bar\omega = \qty{0.575}{s}$. The envelope of block 1 first reaches zero at $T_\mathrm{b}/2 = \qty{1.72}{s}$, after about 3 swings. At that instant $x_1 = 0$, but its velocity is not zero: the derivative of @eq:cpl-beats gives $\dot x_1 = -A\,\frac12(\omega_2 - \omega_1)\cos\bar\omega t \approx \qty{-1.8}{cm/s}$. This is \qty{8}{\%} of the largest speed $A\bar\omega = \qty{22}{cm/s}$. The coupling is strong, so the slow factor changes a little within one swing, and block 1 does not stop fully.
:::

The weaker the coupling, the closer the two frequencies, and the longer the beat period. For weak coupling, $k_\mathrm{c} \ll k$, write the [coupling ratio]{.idx} of two pendulums as $\varepsilon = k_\mathrm{c}/k = k_\mathrm{c}L/(mg)$. Then $\omega_2 = \omega_1\sqrt{1 + 2\varepsilon} \approx \omega_1(1 + \varepsilon)$, and
$$ \omega_2 - \omega_1 \approx \varepsilon\,\omega_1, \qquad T_\mathrm{b} \approx \frac{T_0}{\varepsilon}, $$ {#eq:cpl-weak}
where $T_0 = 2\pi/\omega_1$ is the period of one pendulum by itself. A coupling of one part in a hundred gives a beat period of about a hundred swings. So a weak coupling has a large effect, if you wait long enough. All the energy of pendulum 1 passes to pendulum 2, however weak the coupling is. Only the time of the transfer depends on the coupling.

::: example ex:cpl-pendulums (Two pendulums with a coupling of one percent)
Two equal pendulums of length $L = \qty{1.00}{m}$ are joined by a spring with $\varepsilon = 0.010$. Find the normal frequencies and the beat period, and compare it with @eq:cpl-weak.

$\omega_1 = \sqrt{\const{g}/L} = \qty{3.132}{rad/s}$, and $\omega_2 = \omega_1\sqrt{1 + 2\varepsilon} = \qty{3.163}{rad/s}$. @eq:cpl-beat-period gives $T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1) = \qty{202}{s}$, more than three minutes. The period of one pendulum is $T_0 = 2\pi/\omega_1 = \qty{2.006}{s}$, and @eq:cpl-weak gives $T_0/\varepsilon = \qty{201}{s}$, within \qty{0.5}{\%}. In one beat period each pendulum makes about 100 swings.
:::

@fig:cpl-beat-vs-coupling plots the beat period against the coupling ratio for three lengths. On axes with logarithmic scales the lines are straight with slope $-1$, as @eq:cpl-weak says. The lab of this chapter (@sec:cpl-coupled-pendulums) measures this line for two bottles on a string.

::: figure fig:cpl-beat-vs-coupling {fig=m2-04-beat-vs-coupling width=1}
The beat period $T_\mathrm{b}$ of two equal pendulums against the coupling ratio $\varepsilon$, for the lengths \qty{0.5}{m}, \qty{1}{m} and \qty{2}{m}, on logarithmic scales. The point marks @ex:cpl-pendulums.
:::

::: check chk:cpl-coupling-from-beats
Two equal pendulums with a swing period of \qty{1.5}{s} show a beat period of \qty{60}{s}. Find the coupling ratio $\varepsilon$.
:::

## The energy of each pendulum

Let $E_1$ be the energy of pendulum 1, its kinetic energy and the potential energy of its own swing, and $E_2$ the energy of pendulum 2. For weak coupling the energy of the coupling is small, and $E_1 + E_2 \approx E$, the total energy. Over one fast swing the envelope hardly changes, so pendulum 1 has the energy of an oscillator with the amplitude $A\cos\frac12(\omega_2 - \omega_1)t$, and pendulum 2 has the amplitude $A\sin\frac12(\omega_2 - \omega_1)t$. The energy of an oscillator grows as the square of its amplitude, so
$$ E_1 \approx E\cos^2\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big), \qquad E_2 \approx E\sin^2\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big). $$ {#eq:cpl-beat-energy}
The energy passes from pendulum 1 to pendulum 2 and back once in each beat period (@fig:cpl-beat-energy). The energy of the coupling spring is $\tfrac12 k_\mathrm{c}(x_2 - x_1)^2 = \tfrac12 k_\mathrm{c}q_2^2$. For the start of this section it is largest at $t = 0$, where it is the fraction $k_\mathrm{c}/(k + k_\mathrm{c})$ of the total energy, one percent for @ex:cpl-pendulums.

::: figure fig:cpl-beat-energy {fig=m2-04-beat-energy width=1 interactive=cpl-beats-energy}
The energies $E_1$ and $E_2$ of the two pendulums of @fig:cpl-beats against time, as fractions of the total energy $E$, over two beat periods. The dashed line is the sum $E_1 + E_2$.
:::

How does energy pass from one pendulum to the other, when each one obeys Newton's law at each instant? The coupling spring does work on each pendulum. At the start, pendulum 2 is at rest, and the spring pushes it a little at each swing of pendulum 1, at the right moments to make its swing grow. This is the [resonance]{.idx} of Chapter 3: pendulum 2 is driven at its own frequency. The force of the spring on pendulum 2 is a quarter of a cycle ahead of its displacement, as in a drive at resonance, so the drive does positive work in each swing. Pendulum 2 then pulls back on pendulum 1 and takes energy from it. When the motion of pendulum 2 is large and that of pendulum 1 is zero, the phase of the push has changed by half a cycle, and the transfer goes back.

In the normal coordinates nothing changes. By @eq:cpl-mode-energy, $E_{q_1}$ and $E_{q_2}$ are constant, each half of the total for this start. The energy moves between the pendulums, and it does not move between the modes. The beats come only from the two modes going into and out of step.

## The answers to the prediction

::: example ex:cpl-predict (The bottles of the opening)
Answer the three questions of the prediction in the opening of the chapter.

(a) Bottle 2 starts to swing, with a swing that grows over half a beat period. At $t = T_\mathrm{b}/2$ bottle 2 has all the swing, and bottle 1 hangs almost at rest. Then the motion passes back. (b) No. Bottle 1 swings at the mean angular frequency $\bar\omega$, with an amplitude that rises and falls with the beat period. It never swings only at $\omega_1$ or only at $\omega_2$. (c) Both bottles pulled by the same distance to the same side is the start of mode 1. The string keeps its shape, the bottles swing together with $\omega_1$, and no energy passes between them. Pulled by the same distance to opposite sides, they start mode 2, which has no transfer either.
:::

## Beats in sound

Play the same note on two flutes that are a little out of tune, and the sound grows and fades, though nothing joins the flutes. Beats do not need a coupling. Any sum of two oscillations with close frequencies has them. Two notes of \qty{440}{Hz} and \qty{444}{Hz} played together sound as one note at \qty{442}{Hz}, whose [loudness]{.idx} rises and falls four times per second (@fig:cpl-sound-beats). The ear hears the envelope as a slow throb. For sound, @eq:cpl-beat-period gives the beat frequency $f_\mathrm{b} = |f_2 - f_1|$, with the absolute value because either note can be the higher one.

::: figure fig:cpl-sound-beats {fig=m2-04-sound-beats width=1}
The sum of two tones of equal amplitude at \qty{440}{Hz} and \qty{444}{Hz}. (a) The first \qty{10}{ms}: the sum looks like one tone. (b) The first second: the envelope rises and falls with the beat period $T_\mathrm{b} = \qty{0.25}{s}$.
:::

::: example ex:cpl-guitar (Tuning a guitar by beats)
The A string of a [guitar]{.idx key="guitar!tuning by beats"} must play \qty{110}{Hz}. A [tuner]{.idx} plays a tone at exactly \qty{110}{Hz}, and the two together give a beat frequency of \qty{0.50}{Hz}. Find the possible frequencies of the string, and say how to find which one it is.

The string has $f = \qty{110}{Hz} \pm f_\mathrm{b}$, so \qty{109.5}{Hz} or \qty{110.5}{Hz}. The loudness rises and falls once in $T_\mathrm{b} = 1/f_\mathrm{b} = \qty{2.0}{s}$. The error is $f_\mathrm{b}/(\qty{110}{Hz}) = \qty{0.45}{\%}$ of the frequency. To find the sign, make the string a little tighter, which raises its frequency. If the beats become slower, the string was flat, at \qty{109.5}{Hz}. If they become faster, it was sharp. A guitarist turns the peg until the beats stop.
:::

::: check chk:cpl-sound-beats
Two tuning forks of \qty{256}{Hz} and \qty{259}{Hz} sound together. Find the beat frequency, the beat period and the frequency that you hear.
:::

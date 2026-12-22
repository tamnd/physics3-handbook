---
title: Superposition
---

A bridge feels the wind, the traffic and the footsteps at once, and a radio aerial picks up every station in range. The equation is linear, so the answer to several drives is the sum of the answers to each. This section states the rule, uses it on two drives, points to a drive made of many frequencies, and says where the rule stops.

## Two drives

Let $x_1$ be a solution of @eq:sod-driven with the force $F_1(t)$ on the right and $x_2$ a solution with $F_2(t)$. Add the two equations: the derivatives of the sum are the sums of the derivatives, so $x_1 + x_2$ solves the equation with the force $F_1 + F_2$. This is the *principle of superposition*. It holds for each linear equation, whatever the forces, and it holds for the steady states and the transients alike. With $F_1 = F_{01}\cos\omega_1 t$ and $F_2 = F_{02}\cos\omega_2 t$, each steady state follows from @eq:sod-steady-state with its own frequency, and the steady state of the pair is
$$ x(t) = X(\omega_1)\cos(\omega_1 t - \varphi_1) + X(\omega_2)\cos(\omega_2 t - \varphi_2) . $$
Each part has the amplitude and the lag that the resonance curve gives at its frequency. The oscillator weighs the drives by its curve: a weak drive near $\omega_0$ can give a larger motion than a strong drive far from it (@fig:sod-two-drives). An oscillator with $Q = 10$ driven by \qty{0.2}{N} at $\omega_0$ and by \qty{1.0}{N} at $3\omega_0$, with a spring that a static \qty{1}{N} stretches by \qty{1}{m}, swings \qty{2.0}{m} at the first frequency and \qty{0.125}{m} at the second: the weaker drive gives sixteen times the motion. A tuned circuit picks one station out of the sum of all of them in this way.

::: figure fig:sod-two-drives {fig=f3-13-two-drives width=1}
An oscillator with $\omega_0 = \qty{1}{s^{-1}}$, $k = \qty{1}{N/m}$ and $Q = 10$. (a) The force $0.2\cos t + 1.0\cos 3t$ in newtons (solid) and its two parts (muted). (b) The steady state in metres: the sum (solid) of the response $2.0\cos(t - \pi/2)$ to the first part and the response $0.125\cos(3t - \varphi_2)$ to the second, with $\varphi_2 = \pi - \qty{0.0375}{rad}$ (muted). The motion is almost a pure swing at $\omega_0$.
:::

## A drive with many frequencies

The rule extends to any number of drives. A drive that repeats with the period $T$, such as the push of a motor or the beat of a square wave, can be written as a sum of cosines and sines at the frequencies $2\pi n/T$, its *Fourier series*. Each term gives a steady state by @eq:sod-steady-state, and the sum of these is the steady state for the whole drive. Chapter 14 finds the terms of the series. An oscillator with a high $Q$ driven by a square wave swings almost as a pure cosine at whichever multiple of $2\pi/T$ lies near $\omega_0$, which is how a tuned circuit makes a clean tone out of a rough one.

## The limits of linearity

Superposition is a property of the equation, not of the body, and it fails as soon as the equation stops being linear. The pendulum obeys $\ddot\theta + (g/\ell)\sin\theta = 0$, and only for small angles, where $\sin\theta \approx \theta$, is it the linear equation of @sec:sod-damped. Its period grows with the amplitude: at an amplitude of \qty{10}{\degree} it is 1.0019 times the period of small swings, at \qty{30}{\degree} 1.0174 times and at \qty{90}{\degree} 1.1803 times, from the exact period of @sec:ser-pendulum. A pendulum driven harder does not swing in proportion, and two drives do not add.

A spring stretched beyond its elastic range, a rubber band, the air in a loudspeaker at a high volume and a capacitor with a voltage near its rating all have stiffnesses that change with the size of the motion. For them the resonance curve depends on the drive, the peak leans to one side, and a drive at one frequency produces motions at its multiples. The linear model is the first term of a Taylor series of the force about the rest position, as in Chapter 2, and it is good while the next term is small. That is the condition under which every result of this chapter holds.

::: check chk:sod-superposition
1. An oscillator answers $2\cos(t - 0.1)$ to one drive and $0.5\cos(4t - 3.0)$ to another. What is its steady state when both act?
2. Why does superposition hold for the transient as well as for the steady state?
3. A pendulum swings with an amplitude of \qty{30}{\degree}. By what percent is its period longer than the period of small swings?
4. Name a reason why a loudspeaker at a high volume is not a linear system.
:::

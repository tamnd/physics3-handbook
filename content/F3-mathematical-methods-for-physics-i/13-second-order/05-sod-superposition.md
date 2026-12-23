---
title: Superposition
---

A bridge feels the wind, the traffic and the footsteps at once. A radio aerial picks up every station in range. Must you solve the equation again for each mixture of drives? You need not: the equation is linear, so the answer to several drives is the sum of the answers to each. This section shows why, tries it on two drives and on many, and ends with the bodies for which it fails.

## Two drives

Let $x_1$ be a solution of @eq:sod-driven with the force $F_1(t)$ on the right, and $x_2$ a solution with $F_2(t)$. Add the two equations. The derivatives of a sum are the sums of the derivatives, so $x_1 + x_2$ solves the equation with the force $F_1 + F_2$. This is the *principle of superposition*. It holds for each linear equation and for any forces, for the transients as well as for the steady states. Take $F_1 = F_{01}\cos\omega_1 t$ and $F_2 = F_{02}\cos\omega_2 t$. Each steady state follows from @eq:sod-steady-state with its own frequency, and the steady state of the pair is
$$ x(t) = X(\omega_1)\cos(\omega_1 t - \varphi_1) + X(\omega_2)\cos(\omega_2 t - \varphi_2) . $$
Each part has the amplitude and the lag that the resonance curve gives at its frequency. So the size of a drive does not decide by itself. A weak drive near $\omega_0$ can give a larger motion than a strong drive far from it (@fig:sod-two-drives). Take an oscillator with $Q = 10$ whose spring a static \qty{1}{N} stretches by \qty{1}{m}. Drive it by \qty{0.2}{N} at $\omega_0$ and by \qty{1.0}{N} at $3\omega_0$. It swings \qty{2.0}{m} at the first frequency and \qty{0.125}{m} at the second: the weaker drive gives sixteen times the motion. In this way a tuned circuit picks one station out of the sum of all of them.

::: figure fig:sod-two-drives {fig=f3-13-two-drives width=1}
An oscillator with $\omega_0 = \qty{1}{s^{-1}}$, $k = \qty{1}{N/m}$ and $Q = 10$. (a) The force $0.2\cos t + 1.0\cos 3t$ in newtons (solid) and its two parts (muted). (b) The steady state in metres (solid) and its two parts (muted). They are the response $2.0\cos(t - \pi/2)$ to the first force and the response $0.125\cos(3t - \varphi_2)$ to the second, with $\varphi_2 = \pi - \qty{0.0375}{rad}$. The motion is almost a pure swing at $\omega_0$.
:::

## A drive with many frequencies

The rule holds for any number of drives. That helps even with a single drive, such as the push of a motor or a square wave of voltage. A drive that repeats with the period $T$ is a sum of cosines and sines at the frequencies $2\pi n/T$, its *Fourier series*. Each term gives a steady state by @eq:sod-steady-state, and their sum is the steady state for the whole drive. Chapter 14 finds the terms of the series. Now drive an oscillator with a high $Q$ by a square wave. It swings almost as a pure cosine, at whichever multiple of $2\pi/T$ lies near $\omega_0$. A tuned circuit makes a clean tone out of a rough one in this way.

## The limits of linearity

Superposition belongs to the equation, not to the body, and it fails as soon as the equation stops being linear. The pendulum obeys $\ddot\theta + (g/\ell)\sin\theta = 0$. Only for small angles, where $\sin\theta \approx \theta$, is this the linear equation of @sec:sod-damped. Its exact period, from @sec:ser-pendulum, grows with the amplitude. At an amplitude of \qty{10}{\degree} it is 1.0019 times the period of small swings, at \qty{30}{\degree} 1.0174 times and at \qty{90}{\degree} 1.1803 times. Drive a pendulum twice as hard, and its swing does not double. The answers to two drives do not add.

The pendulum is not a rare case. A spring stretched beyond its elastic range has a stiffness that changes with the size of the motion. So have a rubber band, the air in a loudspeaker at a high volume and a capacitor with a voltage near its rating. For them the resonance curve depends on the size of the drive, and its peak leans to one side. A drive at one frequency also produces motions at its multiples. The linear model is the first term of a Taylor series of the force about the rest position, as in Chapter 2. It is good while the next term is small, and every result of this chapter holds under that condition.

::: check chk:sod-superposition
1. An oscillator answers $2\cos(t - 0.1)$ to one drive and $0.5\cos(4t - 3.0)$ to another. What is its steady state when both act?
2. Why does superposition hold for the transient as well as for the steady state?
3. A pendulum swings with an amplitude of \qty{30}{\degree}. By what percent is its period longer than the period of small swings?
4. Name a reason why a loudspeaker at a high volume is not a linear system.
:::

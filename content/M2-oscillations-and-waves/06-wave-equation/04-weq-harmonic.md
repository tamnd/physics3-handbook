---
title: Harmonic waves
---

Move the end of a long string up and down in simple harmonic motion, and keep doing it. The shape that runs along the string is then a cosine. Waves of this kind are the building blocks of the rest of the volume. Chapter 8 builds standing waves from them, and Chapter 9 builds every other wave as a sum of them. In this section we describe them by a few numbers and find the rule that joins the numbers.

## A cosine that moves

Take for $f$ in @eq:weq-general a cosine. The result is
$$ y(x, t) = A\cos(\omega t - kx - \varphi) . $$ {#eq:weq-harmonic}
This is a **harmonic wave** moving to $+x$. The amplitude $A$, the angular frequency $\omega$ and the phase constant $\varphi$ have the meanings of Chapter 1. The new number is the [wave number]{.idx} $k$ of Chapter 5, in radians per metre.

Look at the wave in two ways, as in @fig:weq-snapshot-history. A [snapshot]{.idx key="snapshot of a wave"} fixes $t$ and draws $y$ against $x$. It is a cosine that repeats when $kx$ grows by $2\pi$. The distance from one crest to the next is the **wavelength**
$$ \lambda = \frac{2\pi}{k} . $$
A [history]{.idx key="history of a wave"} fixes $x$ and draws $y$ against $t$. It is a cosine that repeats when $\omega t$ grows by $2\pi$, after the period $T = 2\pi/\omega$. Each point of the string moves in simple harmonic motion, with the same amplitude and frequency as the hand.

::: figure fig:weq-snapshot-history {fig=m2-06-snapshot-history width=1 interactive=weq-snapshot-history}
(a) A snapshot of a harmonic wave: $y$ against $x$ at one time. (b) A history of the same wave: $y$ against $t$ at one place. The two graphs have the same shape. Read the wavelength from one and the period from the other.
:::

The snapshot and the history look the same, but they answer different questions. A photo of the string shows the wavelength; a sensor at one point records the period. To join them, write the phase as $\omega t - kx = -k(x - (\omega/k)t)$. The cosine is an even function, so @eq:weq-harmonic is $A\cos(k(x - (\omega/k)t) + \varphi)$, a shape $f(x - vt)$ with the speed $\omega/k$. So a harmonic wave solves the wave equation when
$$ \omega = vk , \qquad \text{that is,} \qquad v = f\lambda = \frac{\lambda}{T} , $$ {#eq:weq-omega-vk}
where $f = \omega/(2\pi)$ is the frequency. In one period the wave moves on by one wavelength. On a given string $v$ is fixed, so a higher frequency gives a shorter wavelength.

## The motion of each piece

The velocity of the piece of string at $x$ and its slope are
$$ \frac{\partial y}{\partial t} = -A\omega\sin(\omega t - kx - \varphi) , \qquad \frac{\partial y}{\partial x} = Ak\sin(\omega t - kx - \varphi) . $$
The largest speed of a piece is $A\omega$, and the largest slope of the string is $Ak$. The two are joined: $\partial y/\partial t = -v\,\partial y/\partial x$. This holds for every shape $f(x - vt)$, since $\partial f/\partial t = -vf'$ and $\partial f/\partial x = f'$. Where the string slopes down to the right, the piece moves up, because the crest behind it is coming.

@fig:weq-piece-motion (a) shows these velocities. The pieces that cross the middle line move fastest, and the pieces at the crests and the troughs are at rest for an instant. No piece moves along $x$. @fig:weq-piece-motion (b) shows that the piece at $x$ repeats the motion of the piece at $x = 0$, late by the time $kx/\omega = x/v$ that the wave takes to get there.

::: figure fig:weq-piece-motion {fig=m2-06-piece-motion width=1}
(a) A harmonic wave moving to the right (dark), the same wave an eighth of a period later (grey), and the velocities of twelve pieces of the string at the first time. (b) The histories of the pieces at $x = 0$, $\lambda/4$ and $\lambda/2$. Find the pieces that move fastest in (a), and see how each history in (b) is the one before it, a quarter period later.
:::

The derivation of the wave equation assumed small slopes. For a harmonic wave this means $Ak \ll 1$, or $A \ll \lambda/(2\pi)$. The amplitude must be small compared with the wavelength.

::: example ex:weq-shake (A steady shake)
You move the end of a long rope up and down at \qty{2.0}{Hz} with the amplitude \qty{2.0}{cm}. Waves on the rope move at \qty{4.0}{m/s}. Find the angular frequency, the wavelength, the wave number, the largest speed of a piece of the rope and its largest slope.

*Solution.* The angular frequency is $\omega = 2\pi f = 2\pi \times \qty{2.0}{Hz} = \qty{12.6}{rad/s}$. By @eq:weq-omega-vk the wavelength is $\lambda = v/f = (\qty{4.0}{m/s})/(\qty{2.0}{Hz}) = \qty{2.0}{m}$, and the wave number is $k = 2\pi/\lambda = \qty{3.14}{rad/m}$. The largest speed of a piece is $A\omega = \qty{0.020}{m} \times 2\pi \times \qty{2.0}{Hz} = \qty{0.251}{m/s}$. The largest slope is $Ak = \qty{0.020}{m} \times \qty{3.14}{rad/m} = 0.063$.

*Check.* The ratio of the largest speed to the largest slope is $(\qty{0.251}{m/s})/0.063 = \qty{4.0}{m/s}$, the wave speed, as $\partial y/\partial t = -v\,\partial y/\partial x$ says. The slope 0.063 is small, so the wave equation holds. The pieces move at a quarter of a metre per second at most, while the wave runs at \qty{4.0}{m/s}: the speed of the wave and the speed of the pieces are different things.
:::

## The complex form

Chapter 1 wrote an oscillation as the real part of $\tilde{x}\,e^{i\omega_0 t}$ (@eq:sho-complex). A harmonic wave has the same form, with $kx$ in the phase:
$$ y(x, t) = \operatorname{Re}\left(\tilde{y}\,e^{i(\omega t - kx)}\right) , \qquad \tilde{y} = A\,e^{-i\varphi} . $$ {#eq:weq-complex}
A derivative with respect to $t$ multiplies $e^{i(\omega t - kx)}$ by $i\omega$, and a derivative with respect to $x$ multiplies it by $-ik$. Put this into @eq:weq-wave. The left side becomes $(i\omega)^2 = -\omega^2$ times the wave, and the right side $v^2(-ik)^2 = -v^2k^2$ times it. So
$$ \omega^2 = v^2 k^2 . $$
This is the dispersion relation of the string, found in one line. It is a straight line, $\omega = vk$, for every $k$. So all harmonic waves on an ideal string move at the same speed, and a pulse, which is a sum of them, keeps its shape. The chain of @sec:weq-continuum does not have this property, and Chapter 10 treats media that do not.

Quantum physics (Q1) and optics (E3) write a wave to $+x$ as $e^{i(kx - \omega t)}$. This is the [complex conjugate]{.idx} of $e^{i(\omega t - kx)}$, and the real parts are the same, $\cos(kx - \omega t) = \cos(\omega t - kx)$. The two forms describe the same wave. With the other form, a time derivative multiplies by $-i\omega$, so the signs of some imaginary parts change. Check which form a book uses before you copy a formula with $i$ in it.

::: check chk:weq-harmonic
1. A wave on a string is $y = (\qty{0.030}{m})\cos((\qty{20}{rad/s})\,t - (\qty{5.0}{rad/m})\,x)$. Find its wavelength, its period, its speed and its direction.
2. Which piece of the wave in @fig:weq-piece-motion (a) has the largest acceleration?
3. A shake at a frequency three times as high, on the same rope, gives what wavelength and what speed?
4. Write $y = A\cos(\omega t + kx)$ as a complex wave. Which way does it move?
:::

---
title: The driven oscillator
---

Push a child on a swing once, and the swing dies away. Push at regular times, and after a while the child swings at the rhythm of your pushes, however the ride began. The pushes add a term on the right of the equation, the drive. This section splits the motion into a part that dies and a part that stays. It then finds the part that stays with one division of complex numbers.

## A sum of two solutions

A force $F_0\cos\omega t$ on the body of @eq:sod-damped, with a drive frequency $\omega$ of its own, gives the *driven* equation
$$ \ddot x + 2\gamma\,\dot x + \omega_0^2\,x = \frac{F_0}{m}\cos\omega t . $$ {#eq:sod-driven}
It is linear but not homogeneous, so you can split it as you did the first-order equation in @sec:fod-linear. Suppose that you know one solution $x_\mathrm{p}$ of @eq:sod-driven, and $x$ is another. Subtract the two equations. The drive cancels, so the difference $x - x_\mathrm{p}$ solves the free equation @eq:sod-damped, which you know how to solve. Each solution of the driven equation is therefore
$$ x(t) = x_\mathrm{p}(t) + e^{-\gamma t}\,(A\cos\omega_\mathrm{d} t + B\sin\omega_\mathrm{d} t) , $$ {#eq:sod-general-driven}
for an underdamped body, with the two constants $A$ and $B$ fixed by the initial position and velocity. The free part dies with the rate $\gamma$ and is the **transient response**. What remains is a motion at the drive frequency, the **steady-state response**, and it does not depend on how the motion started. One child is pushed from rest, another while already swinging, and both end up in the same motion. Only the start differs (@fig:sod-driven-start).

::: figure fig:sod-driven-start {fig=f3-13-driven-start width=0.8 interactive=driven-start}
The oscillator of @ex:sod-steady, with $\omega_0 = \qty{20}{s^{-1}}$ and $\gamma = \qty{2}{s^{-1}}$, driven at $\omega = \qty{16}{s^{-1}}$ from rest at $x = 0$. The full motion (solid) starts with beats between the free swing at $\omega_\mathrm{d} = \qty{19.90}{s^{-1}}$ and the drive. The transient dies with the time constant $1/\gamma = \qty{0.5}{s}$, and the motion merges with the steady state (dashed) of amplitude \qty{12.69}{mm}.
:::

## The complex amplitude

One solution $x_\mathrm{p}$ is enough, and complex numbers find it at once. The reason is that a derivative turns a cosine into a sine, but it leaves an exponential an exponential. The drive is the real part of $(F_0/m)\,e^{i\omega t}$, so solve the complex equation $\ddot z + 2\gamma\dot z + \omega_0^2 z = (F_0/m)\,e^{i\omega t}$ first. Guess $z = \tilde x\,e^{i\omega t}$, where the *complex amplitude* $\tilde x$ is a constant. Each derivative brings down $i\omega$, so $(-\omega^2 + 2i\gamma\omega + \omega_0^2)\,\tilde x = F_0/m$, and
$$ \tilde x = \frac{F_0/m}{\omega_0^2 - \omega^2 + 2i\gamma\omega} . $$ {#eq:sod-complex-amplitude}
Since the coefficients are real, the real part of $z$ solves the real equation @eq:sod-driven. Write $\tilde x = X e^{-i\varphi}$ with $X \ge 0$; then the steady state is
$$ x_\mathrm{p}(t) = X\cos(\omega t - \varphi) , \qquad X = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2}} , \qquad \tan\varphi = \frac{2\gamma\omega}{\omega_0^2 - \omega^2} , $$ {#eq:sod-steady-state}
with $\varphi$ between 0 and $\pi$, since the imaginary part $2\gamma\omega$ of the denominator is positive. The body lags behind the drive by the angle $\varphi$. All the work was one division of complex numbers.

You can draw the complex amplitude as the turning arrow of @sec:vec-oscillations (@fig:sod-phasor). The drive $(F_0/m)\,e^{i\omega t}$ is an arrow that turns at the rate $\omega$ in the complex plane. The response $\tilde x\,e^{i\omega t}$ is a shorter or longer arrow that turns with it, always the same angle $\varphi$ behind. What you see in the laboratory are the shadows of the two arrows on the real axis.

::: figure fig:sod-phasor {fig=f3-13-phasor width=1}
(a) The complex amplitude as a turning arrow, for the oscillator of @ex:sod-steady, both arrows divided by $F_0/m$ and drawn at the moment $\omega t = \qty{50}{\degree}$. The drive arrow $e^{i\omega t}$ (muted) has length 1; the response arrow $k\tilde x\,e^{i\omega t}/F_0$ (accent) has length $kX/F_0 = 2.54$. They turn together at the rate $\omega$, and the response stays $\varphi = \qty{23.96}{\degree}$ behind. (b) Their shadows on the real axis against the time: the drive $\cos\omega t$ (muted) and the response $2.54\cos(\omega t - \varphi)$ (accent). The response reaches each peak (dots) $\varphi/\omega = \qty{26.1}{ms}$ later.
:::

::: example ex:sod-steady (The steady state by the complex amplitude)
A body of \qty{0.20}{kg} on a spring of \qty{80}{N/m} with a damper of \qty{0.80}{kg/s} is driven at the angular frequency \qty{16}{s^{-1}}. The force has the amplitude \qty{0.40}{N}. Find the amplitude and the lag of the steady state, and the motion from rest at $x = 0$.

*Estimate.* A steady force of \qty{0.40}{N} would stretch the spring by \qty{5}{mm}. The drive is not far below $\omega_0 = 20$ per second, so the swing should be a few times larger.

*Constants.* $\omega_0 = \sqrt{80/0.20}\,\unit{s^{-1}} = \qty{20}{s^{-1}}$, $\gamma = 0.80/(2 \times 0.20)\,\unit{s^{-1}} = \qty{2.0}{s^{-1}}$, and $F_0/m = \qty{2.0}{m/s^2}$.

*Complex amplitude.* The denominator of @eq:sod-complex-amplitude is $400 - 256 + 2i \times 2 \times 16 = 144 + 64i$ in $\unit{s^{-2}}$, with modulus $157.582$ and angle $\arctan(64/144) = \qty{0.418224}{rad} = \qty{23.962}{\degree}$. So $X = 2.0/157.582\,\unit{m} = \qty{12.692}{mm}$ and $\varphi = \qty{23.962}{\degree}$.

*From rest.* By @eq:sod-general-driven the motion is $X\cos(\omega t - \varphi) + e^{-\gamma t}(A\cos\omega_\mathrm{d}t + B\sin\omega_\mathrm{d}t)$ with $\omega_\mathrm{d} = \sqrt{396}\,\unit{s^{-1}} = \qty{19.8997}{s^{-1}}$. The position at $t = 0$ gives $A = -X\cos\varphi = \qty{-11.598}{mm}$; the velocity gives $X\omega\sin\varphi - \gamma A + \omega_\mathrm{d} B = 0$, so $B = (\gamma A - X\omega\sin\varphi)/\omega_\mathrm{d} = \qty{-5.310}{mm}$. The transient falls by $e^{-6} = 0.0025$ in \qty{3}{s}, and after that the motion is the steady state to within \qty{0.04}{mm}.

*Check.* In the steady state the drive does work on the body at the mean rate $\tfrac{1}{2}F_0 X\omega\sin\varphi = \qty{16.49}{mW}$, and the damper turns energy into heat at the mean rate $\tfrac{1}{2}b(X\omega)^2 = \qty{16.49}{mW}$. The two must agree, because the energy of the swing stays the same, and they do. The amplitude is 2.54 times the static stretch of \qty{5}{mm}, as the estimate expected.
:::

::: check chk:sod-driven
1. Why does the transient not depend on the drive, and the steady state not depend on the start?
2. Find the complex amplitude of $\ddot x + 2\dot x + 25x = 10\cos 3t$ and the lag $\varphi$.
3. In which direction does the response arrow lie when $\omega$ is much below $\omega_0$?
4. A driven oscillator has $\gamma = \qty{0.1}{s^{-1}}$. How long until its transient is below one percent of its start?
:::

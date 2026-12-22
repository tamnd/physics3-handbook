---
title: The driven oscillator
---

Push a child on a swing once and the swing dies away; push it at regular times and it keeps going at the rhythm of the pushes. A drive adds a term on the right of the equation. This section splits the motion into a part that dies and a part that stays, and finds the part that stays with one complex division.

## A sum of two solutions

A force $F_0\cos\omega t$ on the body of @eq:sod-damped, with a drive frequency $\omega$ of its own, gives the *driven* equation
$$ \ddot x + 2\gamma\,\dot x + \omega_0^2\,x = \frac{F_0}{m}\cos\omega t . $$ {#eq:sod-driven}
It is linear but not homogeneous, and the split of @sec:fod-linear for the first-order linear equation works again. If $x_\mathrm{p}$ is one solution of @eq:sod-driven and $x$ is another, their difference has zero on the right, so it solves the free equation @eq:sod-damped. Each solution of the driven equation is therefore
$$ x(t) = x_\mathrm{p}(t) + e^{-\gamma t}\,(A\cos\omega_\mathrm{d} t + B\sin\omega_\mathrm{d} t) , $$ {#eq:sod-general-driven}
for an underdamped body, with the two constants $A$ and $B$ fixed by the initial position and velocity. The free part dies with the rate $\gamma$ and is the **transient response**; what remains after it has died is a motion at the drive frequency, the **steady-state response**, which does not depend on how the motion started. A child pushed from rest and a child pushed while already swinging end up in the same motion; only the start differs (@fig:sod-driven-start).

::: figure fig:sod-driven-start {fig=f3-13-driven-start width=0.8 interactive=driven-start}
The oscillator of @ex:sod-steady, with $\omega_0 = \qty{20}{s^{-1}}$ and $\gamma = \qty{2}{s^{-1}}$, driven at $\omega = \qty{16}{s^{-1}}$ from rest at $x = 0$. The full motion (solid) starts with beats between the free swing at $\omega_\mathrm{d} = \qty{19.90}{s^{-1}}$ and the drive, and merges with the steady state (dashed) of amplitude \qty{12.69}{mm} as the transient dies with the time constant $1/\gamma = \qty{0.5}{s}$.
:::

## The complex amplitude

One particular solution is enough, and complex numbers find it at once. The drive is the real part of $(F_0/m)\,e^{i\omega t}$. Solve the complex equation $\ddot z + 2\gamma\dot z + \omega_0^2 z = (F_0/m)\,e^{i\omega t}$ with the guess $z = \tilde x\,e^{i\omega t}$, where the *complex amplitude* $\tilde x$ is a constant. Each derivative brings down $i\omega$, so $(-\omega^2 + 2i\gamma\omega + \omega_0^2)\,\tilde x = F_0/m$, and
$$ \tilde x = \frac{F_0/m}{\omega_0^2 - \omega^2 + 2i\gamma\omega} . $$ {#eq:sod-complex-amplitude}
Since the coefficients are real, the real part of $z$ solves the real equation @eq:sod-driven. Write $\tilde x = X e^{-i\varphi}$ with $X \ge 0$; then the steady state is
$$ x_\mathrm{p}(t) = X\cos(\omega t - \varphi) , \qquad X = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2}} , \qquad \tan\varphi = \frac{2\gamma\omega}{\omega_0^2 - \omega^2} , $$ {#eq:sod-steady-state}
with $\varphi$ between 0 and $\pi$, since the imaginary part $2\gamma\omega$ of the denominator is positive. The body lags behind the drive by the angle $\varphi$. A derivative has become a product, and the differential equation has become a division of complex numbers.

The complex amplitude has a picture, the turning arrow of @sec:vec-oscillations (@fig:sod-phasor). The drive $(F_0/m)\,e^{i\omega t}$ is an arrow that turns at the rate $\omega$ in the complex plane, and the response $\tilde x\,e^{i\omega t}$ is a shorter or longer arrow that turns with it, a fixed angle $\varphi$ behind. The real quantities are the shadows of the two arrows on the real axis.

::: figure fig:sod-phasor {fig=f3-13-phasor width=1}
(a) The complex amplitude as a turning arrow, for the oscillator of @ex:sod-steady, both arrows divided by $F_0/m$ and drawn at the moment $\omega t = \qty{50}{\degree}$. The drive arrow $e^{i\omega t}$ (muted) has length 1; the response arrow $k\tilde x\,e^{i\omega t}/F_0$ (accent) has length $kX/F_0 = 2.54$. They turn together at the rate $\omega$, and the response stays $\varphi = \qty{23.96}{\degree}$ behind. (b) Their shadows on the real axis against the time: the drive $\cos\omega t$ (muted) and the response $2.54\cos(\omega t - \varphi)$ (accent), which reaches each peak (dots) $\varphi/\omega = \qty{26.1}{ms}$ later.
:::

::: example ex:sod-steady (The steady state by the complex amplitude)
A body of \qty{0.20}{kg} on a spring of \qty{80}{N/m} with a damper of \qty{0.80}{kg/s} is driven by a force of amplitude \qty{0.40}{N} at the angular frequency \qty{16}{s^{-1}}. Find the amplitude and the lag of the steady state, and the motion from rest at $x = 0$.

*Estimate.* A steady force of \qty{0.40}{N} would stretch the spring by \qty{5}{mm}. The drive is not far below $\omega_0 = 20$ per second, so the swing should be a few times larger.

*Constants.* $\omega_0 = \sqrt{80/0.20}\,\unit{s^{-1}} = \qty{20}{s^{-1}}$, $\gamma = 0.80/(2 \times 0.20)\,\unit{s^{-1}} = \qty{2.0}{s^{-1}}$, and $F_0/m = \qty{2.0}{m/s^2}$.

*Complex amplitude.* The denominator of @eq:sod-complex-amplitude is $400 - 256 + 2i \times 2 \times 16 = 144 + 64i$ in $\unit{s^{-2}}$, with modulus $157.582$ and angle $\arctan(64/144) = \qty{0.418224}{rad} = \qty{23.962}{\degree}$. So $X = 2.0/157.582\,\unit{m} = \qty{12.692}{mm}$ and $\varphi = \qty{23.962}{\degree}$.

*From rest.* By @eq:sod-general-driven the motion is $X\cos(\omega t - \varphi) + e^{-\gamma t}(A\cos\omega_\mathrm{d}t + B\sin\omega_\mathrm{d}t)$ with $\omega_\mathrm{d} = \sqrt{396}\,\unit{s^{-1}} = \qty{19.8997}{s^{-1}}$. The position at $t = 0$ gives $A = -X\cos\varphi = \qty{-11.598}{mm}$; the velocity gives $X\omega\sin\varphi - \gamma A + \omega_\mathrm{d} B = 0$, so $B = (\gamma A - X\omega\sin\varphi)/\omega_\mathrm{d} = \qty{-5.310}{mm}$. The transient falls by $e^{-6} = 0.0025$ in \qty{3}{s}, and after that the motion is the steady state to within \qty{0.04}{mm}.

*Check.* In the steady state the drive does work on the body at the mean rate $\tfrac{1}{2}F_0 X\omega\sin\varphi = \qty{16.49}{mW}$, and the damper turns energy into heat at the mean rate $\tfrac{1}{2}b(X\omega)^2 = \qty{16.49}{mW}$. The two agree, as they must when the energy of the swing stays the same. The amplitude is 2.54 times the static stretch of \qty{5}{mm}, as the estimate expected.
:::

::: check chk:sod-driven
1. Why does the transient not depend on the drive, and the steady state not depend on the start?
2. Find the complex amplitude of $\ddot x + 2\dot x + 25x = 10\cos 3t$ and the lag $\varphi$.
3. In which direction does the response arrow lie when $\omega$ is much below $\omega_0$?
4. A driven oscillator has $\gamma = \qty{0.1}{s^{-1}}$. How long until its transient is below one percent of its start?
:::

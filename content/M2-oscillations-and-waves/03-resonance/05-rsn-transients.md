---
title: The start of the motion
---

One push does not send a swing high. It takes many pushes, each at the right moment, before the swing goes as high as it ever will. So far we left this start out and looked at the motion long after the drive began. A real drive is switched on at some moment, and the oscillator needs time to reach its steady state. In this section we follow the start, and find that the time it takes is tied to the width of the resonance.

## The start at resonance

Switch on the drive $F_0\cos\omega_0t$ at $t = 0$ with the block at rest at $x = 0$. By @eq:rsn-general the motion is the steady state plus a free motion. At $\omega_0$ the steady state is $Q(F_0/k)\cos(\omega_0t - \pi/2) = Q(F_0/k)\sin\omega_0t$. It has $x = 0$ at the start, but a velocity $Q\omega_0F_0/k$. The free motion must cancel that velocity and add no position, so it is a decaying sine with the opposite starting velocity:
$$ x(t) = Q\frac{F_0}{k}\left(\sin\omega_0t - \frac{\omega_0}{\omega_\mathrm{d}}e^{-\gamma t/2}\sin\omega_\mathrm{d}t\right) . $$ {#eq:rsn-start}
For weak damping $\omega_\mathrm{d} \approx \omega_0$, and the two sines nearly merge:
$$ x(t) \approx Q\frac{F_0}{k}\left(1 - e^{-\gamma t/2}\right)\sin\omega_0t . $$ {#eq:rsn-buildup}
The motion grows inside the envelope $Q(F_0/k)(1 - e^{-\gamma t/2})$, as @fig:rsn-buildup shows. At first $1 - e^{-\gamma t/2} \approx \gamma t/2$, and the amplitude grows by the same amount in each cycle, $\pi F_0/k$ per period, whatever the damping. The drag is still small, and each push adds to the swing. The growth slows as the drag catches up, and the envelope reaches $1 - 1/e = 63$ percent of the steady amplitude at
$$ t = \frac{2}{\gamma} = \frac{2Q}{\omega_0} , $$ {#eq:rsn-rise-time}
the same time in which the free amplitude falls by $e$ (@eq:dmp-tau). After a few such times the transient is gone.

::: figure fig:rsn-buildup {fig=m2-03-buildup width=1}
An oscillator with $f_0 = \qty{1}{Hz}$ and $Q = 10$, at rest, is driven at $\omega_0$ from $t = 0$. The motion (solid) grows inside the envelope $Q(F_0/k)(1 - e^{-\gamma t/2})$ (dashed) toward the steady amplitude $Q\,F_0/k$ (dotted). The envelope reaches 63 percent of it at $t = 2Q/\omega_0 = \qty{3.18}{s}$. The simulation `driven` finds the turning points at 63 percent at $\qty{3.19}{s}$.
:::

The rule "a [sharp resonance]{.idx key="resonance!sharp, is slow"} is a slow one" comes from here. A small $\gamma$ gives a tall peak, but the oscillator needs a time of order $2/\gamma$ to build it. A tall building with a high $Q$ is safe from a short gust at its own frequency, because the gust ends before the sway has grown. A long series of gusts at that frequency is another matter.

## Beats near resonance

Off resonance, the start has two frequencies. The steady state moves at the drive frequency $\omega$, and the transient moves at $\omega_\mathrm{d}$, close to $\omega_0$. While both last, the two add as the two tones of a pair of tuning forks do: they drift in and out of step with the [beat frequency]{.idx key="beats!near resonance"} $|\omega - \omega_\mathrm{d}|$. When they are in step the motion is larger than the steady state, and when they are out of step it is smaller. Meanwhile the transient dies away, and the beats fade into the steady state.

@fig:rsn-beats shows such a start for $Q = 30$ and $\omega = 0.9\,\omega_0$, with $f_0 = \qty{1}{Hz}$. The beats repeat every $1/(f_\mathrm{d} - f) = \qty{10.0}{s}$, and they fade on the time scale $2Q/\omega_0 = \qty{9.5}{s}$. The largest swing, in the first beat, is 1.6 times the steady amplitude. A system with a high $Q$ that is switched on near its resonance can thus swing well beyond its steady motion for a while. This matters to anyone who designs a machine that starts and stops.

::: figure fig:rsn-beats {fig=m2-03-beats width=1 interactive=rsn-transient}
An oscillator with $f_0 = \qty{1}{Hz}$ and $Q = 30$, at rest, is driven at $0.9\,\omega_0$ from $t = 0$. The steady motion at the drive frequency and the free motion near $\omega_0$ beat with a period of $\qty{10}{s}$. The beats fade as the free motion dies away, and the motion settles at the steady amplitude 5.20 $F_0/k$ (dashed). The largest swing is 8.34 $F_0/k$, 1.6 times the steady amplitude.
:::

## Sharp means slow

The width of the power curve is $\Delta\omega = \gamma$ by @eq:rsn-width. The decay time of the energy is $\tau = 1/\gamma$ by @eq:dmp-tau, and the amplitude builds up or dies away in the time $2\tau$. The product of the width and the time does not depend on the oscillator:
$$ \Delta\omega\,\tau = 1 , \qquad \text{or} \qquad \Delta f\,\tau = \frac{1}{2\pi} . $$ {#eq:rsn-width-time}
@fig:rsn-sharp-slow shows the two sides of this rule for $Q = 5$ and $Q = 20$. The oscillator with four times the $Q$ has a resonance four times as narrow, and it takes four times as long to respond.

::: figure fig:rsn-sharp-slow {fig=m2-03-sharp-slow width=1 interactive=rsn-power}
Sharp means slow. (a) The power curves of two oscillators with the same $\omega_0$ and $Q = 5$ (solid) and $Q = 20$ (dashed). (b) The envelopes of their amplitudes after a drive at $\omega_0$ is switched on, in units of the steady amplitude, against time in periods $T_0$. The narrower resonance reaches 63 percent of its steady amplitude four times later, at $Q/\pi$ periods.
:::

The rule works both ways. An oscillator that answers only to a narrow band $\Delta f$ needs a time of about $1/\Delta f$ to answer. And to find a frequency to within $\Delta f$, you must listen for a time of about $1/\Delta f$. A tuner that must pick one station from stations $\qty{10}{kHz}$ apart cannot respond faster than about $\qty{0.1}{ms}$. This [trade]{.idx key="resonance!width and response time"} between the width in frequency and the time is a property of every wave and every signal. Waves and the Fourier analysis of later chapters of this volume show that it holds for any pulse, not only for the response of an oscillator.

::: example ex:rsn-wine-glass (Setting a wine glass ringing)
Suppose a [wine glass]{.idx} has $f_0 = \qty{800}{Hz}$ and $Q = 1000$. A singer wants to set it ringing with her voice. How close to $f_0$ must she hold the note, and for how long?

The width of the resonance is $\Delta f = f_0/Q = \qty{0.80}{Hz}$, so the note must lie within about $\qty{0.4}{Hz}$ of $\qty{800}{Hz}$, to one part in 2000. The amplitude needs $2Q/\omega_0 = 2000/(2\pi\times\qty{800}{Hz}) = \qty{0.40}{s}$ to reach 63 percent of its steady value, and about four times as long to come within 2 percent of it. So she must hold a pure note at the right pitch for a second or two. A note that wanders by more than the width, or a note held for only a tenth of a second, gives a small response. A phone that plays a steady tone does better, and the lab at the end of this chapter uses one.
:::

::: check chk:rsn-transients
1. An oscillator with $f_0 = \qty{50}{Hz}$ and $Q = 100$ is driven at $f_0$ from rest. How long does its amplitude take to reach 63 percent of the steady value?
2. In a start from rest at $\qty{0.95}{Hz}$, an oscillator with $f_0 = \qty{1.00}{Hz}$ and weak damping beats. What is the beat period?
3. A detector must tell apart two tones $\qty{2}{Hz}$ apart. Roughly how long must it listen?
:::

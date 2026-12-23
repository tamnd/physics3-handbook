---
title: The response curve
---

Take the nut on its rubber band again, and move your hand slowly at first and then faster and faster. The nut follows your hand, then it makes large swings, and in the end it hardly moves at all. The two numbers of the steady state of @sec:rsn-driven, the amplitude $A$ and the lag $\delta$, describe what you see. In this section we sweep $\omega$ from zero to well above $\omega_0$ and follow them. The sweep has three regions, and in each one a different force balances the drive.

## The response curves

@fig:rsn-amplitude draws $A/(F_0/k)$ of @eq:rsn-scaled against $u = \omega/\omega_0$ for five values of $Q$, on a logarithmic scale so that the tall peaks and the small tails both show. @fig:rsn-lag draws the lag. All the curves start at $A = F_0/k$ and $\delta = 0$, all pass $\delta = 90^\circ$ at $\omega_0$, and all fall as $1/u^2$ with $\delta$ near $180^\circ$ at high frequency. Between the two ends, the damping decides how high the amplitude climbs and how fast the lag turns over.

::: figure fig:rsn-amplitude {fig=m2-03-amplitude width=1 interactive=rsn-response}
The amplitude of the steady state, in units of the static stretch $F_0/k$, against $\omega/\omega_0$ for $Q = 1$, 2, 5, 10 and 30, on a logarithmic scale. A hollow dot marks the value $Q$ at $\omega_0$, and a filled dot marks the peak, which lies a little below $\omega_0$. Far above $\omega_0$ every curve follows $(\omega_0/\omega)^2$ (dashed), whatever the damping.
:::

::: figure fig:rsn-lag {fig=m2-03-lag width=1}
The phase lag $\delta$ of the motion behind the force for the same five values of $Q$. Every curve passes $90^\circ$ at $\omega_0$; the larger $Q$, the more sharply the lag turns from $0$ to $180^\circ$. The two dots on the curve for $Q = 5$, at $45^\circ$ and $135^\circ$, are its half-power points of @sec:rsn-power.
:::

## Three regions

The four terms of @eq:rsn-equation are the drive, the spring force, the drag and the mass times the acceleration, which we call the inertia term. In the steady state their sizes are $F_0$, $kA$, $b\omega A$ and $m\omega^2A$. In units of $F_0$ they are 1, $A/(F_0/k)$, $(u/Q)\,A/(F_0/k)$ and $u^2A/(F_0/k)$. @fig:rsn-regions draws them for $Q = 5$ in each region.

::: figure fig:rsn-regions {fig=m2-03-regions width=1}
The sizes of the four terms of the equation of motion in the steady state, in units of the drive amplitude $F_0$, for $Q = 5$. (a) Well below resonance the spring force nearly equals the drive. (b) At resonance the spring and the inertia terms are equal and cancel each other, and the drag by itself balances the drive. (c) Well above resonance the inertia term nearly equals the drive. The terms do not add as plain numbers, because they point in different directions in @fig:rsn-phasor.
:::

*Below resonance*, $\omega \ll \omega_0$. The drive changes so slowly that the block is nearly in equilibrium at each moment, with the spring force equal and opposite to the drive. Then $x = (F_0/k)\cos\omega t$: the amplitude is the static stretch, and the motion keeps step with the force, $\delta \approx 0$. Only the stiffness $k$ matters, and this region is called [stiffness controlled]{.idx key="driven oscillator!stiffness controlled"}. The springs of a car carry it over a long, gentle hill in this way.

*At resonance*, $\omega = \omega_0$. Then $m\omega^2 = k$, and the spring and the inertia terms cancel at every moment. The drag is the only force left to oppose the drive, so $b\omega_0A = F_0$, or
$$ A(\omega_0) = \frac{F_0}{b\omega_0} = Q\,\frac{F_0}{k} . $$ {#eq:rsn-amplitude-at-resonance}
The drag term is in step with the velocity, so the velocity is in step with the force, and the position lags a quarter cycle behind it, $\delta = 90^\circ$. This region is called [damping controlled]{.idx key="driven oscillator!damping controlled"}: the size of the motion is set by the drag only, and an oscillator with $Q = 100$ moves a hundred times as far as the static stretch.

*Above resonance*, $\omega \gg \omega_0$. The drive changes so fast that the spring hardly has time to act, and the block responds as a free mass: $m\ddot{x} \approx F_0\cos\omega t$. Integrating twice gives $x = -(F_0/m\omega^2)\cos\omega t$, an amplitude that falls as $1/\omega^2$ and a motion opposite to the force, $\delta \approx 180^\circ$. Only the mass matters, and this region is called [mass controlled]{.idx key="driven oscillator!mass controlled"}.

@fig:rsn-motion shows the force and the motion over two periods in each region. The lag of $90^\circ$ at resonance means that the force is largest when the block passes through the centre at its largest speed. You push a child on a swing in the same way. The push comes as the swing moves away from you, so it always does positive work.

::: figure fig:rsn-motion {fig=m2-03-motion width=1}
The drive $F/F_0$ (dashed) and the steady motion $x/A$ (solid) over two periods of the drive, for $Q = 5$. (a) Below resonance the motion keeps step with the force. (b) At resonance the motion lags by a quarter period, and the force is largest when the block passes through the centre. (c) Above resonance the motion is almost opposite to the force.
:::

::: example ex:rsn-hand-spring (Shaking a spring by hand)
A mass of $\qty{0.20}{kg}$ hangs on a soft spring of $k = \qty{8.0}{N/m}$, and you move the top of the spring up and down by $X\cos\omega t$ with $X = \qty{1.0}{cm}$. The drag of the air gives $Q = 20$. How does the mass move at $\qty{0.50}{Hz}$, at its natural frequency and at $\qty{2.0}{Hz}$?

Measure $x$ from the equilibrium of the mass when the hand is at its mean position. The spring is stretched by $x - X\cos\omega t$ beyond its equilibrium, and the drag of the air depends only on the velocity of the mass, so
$$ m\ddot{x} + b\dot{x} + kx = kX\cos\omega t . $$
This is @eq:rsn-equation with $F_0 = kX$, so the static stretch $F_0/k$ is $X$. With $k = \qty{8.0}{N/m}$ and $m = \qty{0.20}{kg}$, the natural frequency is $\omega_0 = \sqrt{k/m} = \qty{6.32}{rad/s}$, or $f_0 = \qty{1.01}{Hz}$.

At $\qty{0.50}{Hz}$, $u = 0.497$, and @eq:rsn-scaled gives $A = 1.33X = \qty{1.3}{cm}$ with $\delta = 1.9^\circ$: the mass follows the hand. At $f_0$, $A = QX = \qty{20}{cm}$ with $\delta = 90^\circ$; in practice the spring may hit its limits first. At $\qty{2.0}{Hz}$, $u = 1.99$, $A = 0.34X = \qty{3.4}{mm}$ and $\delta = 178^\circ$: the mass hardly moves, and it moves down when the hand moves up.
:::

## The peak

The amplitude curves of @fig:rsn-amplitude peak a little below $\omega_0$, not at it. To find the peak, write $s = u^2$. The amplitude is largest where the quantity under the root in @eq:rsn-scaled,
$$ D(s) = (1 - s)^2 + \frac{s}{Q^2} , $$
is smallest. Its slope $D'(s) = -2(1 - s) + 1/Q^2$ is zero at $s = 1 - 1/2Q^2$, and there $D = 1/Q^2 - 1/4Q^4$. So the peak lies at
$$ \omega_\mathrm{peak} = \omega_0\sqrt{1 - \frac{1}{2Q^2}} , \qquad A_\mathrm{max} = \frac{Q}{\sqrt{1 - 1/4Q^2}}\,\frac{F_0}{k} . $$ {#eq:rsn-peak}
For $Q = 10$ the peak is at $0.9975\,\omega_0$ and is $1.0013$ times $Q$. For a sharp resonance the shift is too small to see, and "the [resonance frequency]{.idx key="resonance!frequency"}" means $\omega_0$. For $Q = 1$ the peak is at $0.71\,\omega_0$ and is only 1.15 times the static stretch. For $Q < 1/\sqrt{2} = 0.71$ the slope is positive at $s = 0$, and the amplitude falls from the start with no peak at all.

The peak of the amplitude moves down with the damping, but other peaks do not. The velocity amplitude $\omega A$ peaks at exactly $\omega_0$ for every $Q$, because $\omega A = (F_0/m)/\sqrt{(\omega_0^2/\omega - \omega)^2 + \gamma^2}$ and the first term in the root is zero there. The power of @sec:rsn-power peaks at $\omega_0$ for the same reason. The frequency of the free oscillation, $\omega_\mathrm{d} = \omega_0\sqrt{1 - 1/4Q^2}$ of @eq:dmp-omega-d, is a third one. For a sharp resonance all three agree with $\omega_0$ to within the fraction $1/4Q^2$.

::: definition def:rsn-resonance (Resonance)
**Resonance** is the large steady response of a driven oscillator to a drive near its natural frequency $\omega_0$. At $\omega_0$ the amplitude is $Q$ times the static stretch, and the motion lags the force by $90^\circ$. The resonance is sharp when $Q$ is large, and the larger $Q$, the narrower the range of drive frequencies that give a large response.
:::

A child on a [swing]{.idx} shows all of this. Push once per swing, at the right moment, and each push adds a little energy. With no friction at all, the energy would grow without limit: $Q$ is infinite and so is the steady amplitude. With friction, the swing grows until the energy lost in each swing equals the energy that a push gives, and that is the steady state. Push at the wrong rate and the pushes come sometimes with the motion and sometimes against it, and the swing hardly moves.

::: check chk:rsn-response
1. A loudspeaker cone has $f_0 = \qty{50}{Hz}$. Is its motion at $\qty{5}{kHz}$ stiffness, damping or mass controlled? How does the amplitude of the cone change when the frequency doubles?
2. Find the frequency and the height of the amplitude peak for $Q = 2$.
3. A drive at $\omega_0$ is turned up so that $F_0$ doubles, and at the same time the drag constant doubles. What happens to the amplitude?
:::

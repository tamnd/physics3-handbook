---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless a problem says otherwise, the drag is linear and the drive is $F_0\cos\omega t$.

## The driven oscillator

::: exercise exr:rsn-units {level=1 kind=derivation}
(a) Show from @eq:rsn-complex-amplitude that the complex amplitude $\tilde{x}$ has the unit of a length. (b) Show that the mean power of @eq:rsn-power has the unit W. (c) Show that $F_0^2/2b$ has the unit W.
:::

::: exercise exr:rsn-speaker {level=1 kind=computation}
The cone of a loudspeaker has a mass of $\qty{12}{g}$ and rests on a suspension that gives it $f_0 = \qty{40}{Hz}$ and $Q = 1.5$. The coil pushes it with $F_0 = \qty{0.50}{N}$. (a) Find the spring constant of the suspension and the static stretch $F_0/k$. (b) Find the amplitude and the lag of the cone at $\qty{20}{Hz}$, $\qty{40}{Hz}$ and $\qty{400}{Hz}$. (c) In which region of @fig:rsn-regions does the cone work at $\qty{400}{Hz}$?
:::

::: exercise exr:rsn-read-phasor {level=2 kind=computation}
@fig:rsn-exr-phasor shows the three terms of the equation of motion of an oscillator in its steady state, per unit of the amplitude, as in @fig:rsn-phasor, in units of $\omega_0^2$. (a) Read the lengths of the arrows, and find $\omega/\omega_0$ and $Q$. (b) Find the lag $\delta$. (c) Find the amplitude in units of $F_0/k$ from the length of the force arrow.
:::

::: figure fig:rsn-exr-phasor {fig=m2-03-exr-phasor width=0.85}
The spring, inertia and drag terms of an oscillator in its steady state, tip to tail, and the force that closes the triangle, drawn to scale on a grid of $0.1\,\omega_0^2$ (@exr:rsn-read-phasor).
:::

## The response curve

::: exercise exr:rsn-peak-height {level=2 kind=computation}
(a) For what $Q$ is the peak of the amplitude curve 10 % above the static stretch $F_0/k$? (b) At what frequency is the peak then? (c) Show that the amplitude curve has no peak at all for $Q \le 1/\sqrt{2}$.
:::

::: exercise exr:rsn-velocity-peak {level=2 kind=derivation}
(a) Show that the velocity amplitude $\omega A$ of the steady state is largest at exactly $\omega_0$ for every $Q$, and that its largest value is $F_0/b$. (b) Show that the velocity amplitude is $1/\sqrt{2}$ of its peak at exactly the half-power points of @eq:rsn-half-power. So the width of the velocity curve is the width of the power curve.
:::

::: exercise exr:rsn-amplitude-only {level=2 kind=computation}
A sensor on a machine reports only the amplitude of its vibration. With the drive at $\omega_0$ it reads $\qty{12}{mm}$, and with the drive at $1.02\,\omega_0$ it reads $\qty{8.5}{mm}$. Estimate $Q$ with the Lorentzian of @eq:rsn-lorentzian. Recall that the power goes as $\omega^2A^2$.
:::

## Power and width

::: exercise exr:rsn-read-curve {level=1 kind=computation}
@fig:rsn-exr-curve shows the mean power that a drive gives to an oscillator, measured at 21 frequencies. (a) Read the frequency and the height of the peak. (b) Draw the level of half the peak, and read the two frequencies where the points cross it. (c) Find the width $\Delta f$ and $Q$. (d) Find the damping rate $\gamma$.
:::

::: figure fig:rsn-exr-curve {fig=m2-03-exr-curve width=1}
The measured mean power that a drive gives to an oscillator, against the drive frequency. The dashed curve is a model through the points (@exr:rsn-read-curve).
:::

::: exercise exr:rsn-half-power-roots {level=2 kind=derivation}
(a) Show that the mean power of @eq:rsn-power is half of its peak where $\omega^2 \pm \gamma\omega - \omega_0^2 = 0$, and find the positive root of each quadratic. (b) Show that the two roots differ by exactly $\gamma$. (c) Show that their product is exactly $\omega_0^2$, so that $\omega_0$ is the geometric mean of the two half-power points. (d) Check (b) and (c) with the half-power points $0.905\,\omega_0$ and $1.105\,\omega_0$ of @fig:rsn-power.
:::

::: exercise exr:rsn-stored-energy {level=3 kind=derivation}
(a) In the steady state at the drive frequency $\omega$, show that the mean kinetic energy over the mean potential energy is $\omega^2/\omega_0^2$. (b) At $\omega_0$, show that the energy stored, $E = \tfrac12kA^2$, and the energy $\Delta E$ that the drive gives in one period satisfy $2\pi E/\Delta E = Q$. This is the energy form of $Q$, @eq:dmp-q-energy, now for a driven oscillator.
:::

## The start of the motion

::: exercise exr:rsn-buildup-count {level=1 kind=computation}
An oscillator with $f_0 = \qty{2.0}{Hz}$ and $Q = 50$ is at rest. A drive at $f_0$ with $F_0/k = \qty{1.0}{mm}$ is switched on. (a) What is the steady amplitude? (b) How long does the amplitude take to reach 63 % of it, and how many cycles is that? (c) By how much does the amplitude grow in the first cycle?
:::

::: exercise exr:rsn-read-beats {level=2 kind=computation}
@fig:rsn-exr-beats is the record of an oscillator with $f_0 = \qty{1.00}{Hz}$ and $Q = 25$, at rest until a drive is switched on at $t = 0$. (a) Read the beat period, and find how far the drive frequency is from $f_0$. (b) Read the steady amplitude at the end of the record. The drive is either at $\qty{0.80}{Hz}$ or at $\qty{1.20}{Hz}$. Which is it? (c) Count the cycles in the last $\qty{10}{s}$ of the record to check (b).
:::

::: figure fig:rsn-exr-beats {fig=m2-03-exr-beats width=1}
The start of a driven oscillator with $f_0 = \qty{1.00}{Hz}$ and $Q = 25$, at rest until $t = 0$ (@exr:rsn-read-beats).
:::

::: exercise exr:rsn-sweep {level=3 kind=estimation}
To record a resonance curve, you sweep the frequency of a tone slowly through the resonance and record the amplitude. If the sweep is too fast, the oscillator has no time to reach its steady state, and the curve comes out lower and wider than it should. (a) Estimate the fastest sweep rate, in Hz/s, that still gives the steady curve, in terms of $\Delta f$ only. (b) Apply it to a wine glass with $f_0 = \qty{800}{Hz}$ and $Q = 1000$. How long does a sweep from $\qty{790}{Hz}$ to $\qty{810}{Hz}$ take at a safe rate?
:::

## Resonance in use and in failure

::: exercise exr:rsn-seismometer {level=1 kind=computation}
A geophone, a small seismometer for surveys, has $f_0 = \qty{4.5}{Hz}$ and $Q = 0.70$. The ground moves with the amplitude $X_\mathrm{g} = \qty{1.0}{\mu m}$. (a) Find the amplitude $Z$ of the motion in the case at $\qty{20}{Hz}$. (b) Find $Z$ at $\qty{2.0}{Hz}$. (c) At $\qty{2.0}{Hz}$, find the amplitude of the acceleration of the ground, and check $Z$ against $a/\omega_0^2$.
:::

::: exercise exr:rsn-quartz-drift {level=1 kind=computation}
The circuit of a quartz watch has a phase error of $\qty{0.005}{rad}$. (a) For the fork in its can, with $Q = 2.7\times10^4$, by what fraction is the frequency off, and how many seconds does the watch gain or lose in 30 days? (b) Repeat for the fork in room air, with $Q = 7600$.
:::

::: exercise exr:rsn-mount {level=2 kind=computation}
A fan of mass $m = \qty{12}{kg}$ runs at 1500 turns a minute and stands on four equal rubber feet. At most 5 % of its shaking force may reach the floor. (a) The feet have $Q = 10$. What is the highest natural frequency $f_0$ that the fan on its feet may have? (b) Find the stiffness of each foot and the sag of the fan under its weight. (c) Without damping, what $f_0$ would do? (d) As the fan starts, it passes through $f_0$. What fraction of its force reaches the floor then?
:::

::: exercise exr:rsn-read-split {level=2 kind=computation}
@fig:rsn-exr-split shows the response of a floor with $f_\mathrm{s} = \qty{2.00}{Hz}$ to a shaker, on its own and with a tuned mass damper that has no dashpot. (a) Read the frequencies $f_-$ and $f_+$ of the two peaks, and check that $f_-f_+ = f_\mathrm{s}^2$. (b) Use @eq:rsn-tmd-split to find the mass ratio $r$ from $(f_+^2 - f_-^2)/f_\mathrm{s}^2$. (c) The modal mass of the floor is $\qty{20}{t}$. What is the mass of the damper?
:::

::: figure fig:rsn-exr-split {fig=m2-03-exr-split width=1}
The amplitude of a floor driven by a shaker, in units of $F_0/K$, against the frequency of the shaker: on its own (dashed) and with a tuned mass damper that has no dashpot (solid) (@exr:rsn-read-split).
:::

::: exercise exr:rsn-footbridge {level=2 kind=computation}
A new footbridge has a sideways mode at $f = \qty{0.9}{Hz}$ with the modal mass $M = \qty{60}{t}$ and the damping ratio $b/b_\mathrm{c} = 0.005$. Take $b_\mathrm{w} = \qty{300}{N\,s/m}$ for each walker. (a) How many walkers can cross at once before the mode becomes unstable? (b) The bridge must carry 600 walkers. What damping ratio must dampers give it? (c) What is $Q$ then?
:::

::: exercise exr:rsn-flutter {level=3 kind=estimation}
On 7 November 1940 the twist of the Tacoma Narrows bridge, at $\qty{0.20}{Hz}$, grew to $35^\circ$ each way within minutes. Suppose it grew steadily from $1^\circ$ to $35^\circ$ in about $\qty{5}{min}$. (a) Estimate the rate at which the amplitude grew, and the fraction by which it grew in each cycle. (b) Estimate the effective damping rate $\gamma_\mathrm{eff}$ of the twisting mode. (c) How do the answers change if the growth took $\qty{2}{min}$?
:::

## Lab: the resonance of a wine glass

::: exercise exr:rsn-glass-data {level=2 kind=data}
The data set `rsn-glass-resonance` also has the ring of a second glass after a tap, in `second.csv`. Like the rest of the data set, these are simulated readings, not a measurement. The tap gave the spectrum its peak at $\qty{1240}{Hz}$. The table gives the amplitude every $\qty{0.1}{s}$.

| $t$ (s) | 0.0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $a$ | 0.9754 | 0.5685 | 0.3310 | 0.1806 | 0.1064 | 0.0620 | 0.0352 |

(a) Plot $\ln a$ against $t$, and find the slope of the best straight line. (b) Find $Q$ and the full width $\Delta f$ of the resonance of this glass. (c) How fast may a continuous sweep through its resonance go?
:::

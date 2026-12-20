---
title: Solutions
---

## Check yourself

::: answer chk:rsn-ready
1. $Q = \omega_0/\gamma = (\qty{20}{rad/s})/(\qty{0.50}{1/s}) = 40$. The free amplitude falls as $e^{-\gamma t/2}$, so it falls by $e$ in $2/\gamma = \qty{4.0}{s}$.
2. $r = \sqrt{3^2 + 4^2} = 5$ and $\theta = \arctan(4/3) = \qty{0.927}{rad} = 53.1^\circ$, so $3 + 4i = 5e^{0.927i}$.
3. $2e^{-i\pi/2}e^{i\omega t} = 2e^{i(\omega t - \pi/2)}$, whose real part is $2\cos(\omega t - \pi/2) = 2\sin\omega t$.
4. $Fv = F_0v_0\cos\omega t\left(\cos\omega t\cos\varphi + \sin\omega t\sin\varphi\right)$, and its mean is $\tfrac12F_0v_0\cos\varphi$.
:::

::: answer chk:rsn-bridges
1. $X = a/(2\pi f)^2 = (\qty{1.0}{m/s^2})/(2\pi \times \qty{0.49}{Hz})^2 = \qty{0.11}{m}$, about 11 cm each way.
2. The body moves sideways once to the left and once to the right in two steps, so the push repeats at $\qty{0.90}{Hz}$.
3. $Q = 1/(2 \times 0.007) = 71$. The amplitude falls by $e$ in the time $2/\gamma = 2Q/\omega_0$, which is $Q/\pi = 23$ cycles.
:::

::: answer chk:rsn-driven
1. $\dot{z} = \tilde{x}\,i\omega e^{i\omega t} = i\omega z$. In @eq:rsn-complex-amplitude, $F_0/m$ has the unit $\unit{m/s^2}$ and the denominator the unit $\unit{1/s^2}$, so $\tilde{x}$ has the unit m.
2. At $0.5\,\omega_0$: $A = 1.32\,F_0/k$, $\delta = 9.5^\circ$. At $\omega_0$: $A = 4.0\,F_0/k$, $\delta = 90^\circ$. At $2\omega_0$: $A = 0.33\,F_0/k$, $\delta = 170.5^\circ$.
3. No. The start adds only a free motion, which dies away. The steady state is the same for every start.
:::

::: answer chk:rsn-response
1. Mass controlled, since $\qty{5}{kHz}$ is a hundred times $f_0$. The amplitude falls as $1/\omega^2$, so it falls to a quarter when the frequency doubles.
2. The peak is at $\omega_0\sqrt{1 - 1/8} = 0.935\,\omega_0$, and its height is $2/\sqrt{1 - 1/16} = 2.07$ times $F_0/k$.
3. Nothing. At $\omega_0$ the amplitude is $F_0/b\omega_0$, and both $F_0$ and $b$ doubled.
:::

::: answer chk:rsn-power
1. $P_\mathrm{max} = F_0^2/2b$, so it halves to $\qty{1.0}{W}$.
2. $\Delta f = f_0/Q = \qty{2.2}{Hz}$, so from about $\qty{438.9}{Hz}$ to $\qty{441.1}{Hz}$.
3. The power goes as $\omega^2A^2$, and $\omega$ hardly changes across a sharp peak. So $A$ is $1/\sqrt{2} = 0.71$ of its value at $\omega_0$.
:::

::: answer chk:rsn-transients
1. $2Q/\omega_0 = 200/(2\pi \times \qty{50}{Hz}) = \qty{0.64}{s}$.
2. $1/(\qty{1.00}{Hz} - \qty{0.95}{Hz}) = \qty{20}{s}$.
3. About $1/\Delta f = \qty{0.5}{s}$.
:::

::: answer chk:rsn-applications
1. The displacement: $u = 5$, and @eq:rsn-seismometer gives $Z/X_\mathrm{g} = 0.9995$.
2. No. With $u = \qty{25}{Hz}/\qty{20}{Hz} = 1.25$, below $\sqrt2$, @eq:rsn-transmissibility gives $T > 1$: 1.78 for weak damping, 1.17 even for $Q = 1$. The mounts pass on more force than the pump makes.
3. It splits the resonance into two peaks on either side of $\omega_0$, as tall as the old one (@eq:rsn-tmd-split). A drive a few percent off $\omega_0$ finds one of them. A dashpot in the damper is needed to make both peaks low.
:::

## Problems

::: answer exr:rsn-units
(a) m. (b) W. (c) W.
:::

::: solution exr:rsn-units
(a) In @eq:rsn-complex-amplitude the numerator $F_0/m$ has the unit $\unit{N/kg} = \unit{m/s^2}$. Each term of the denominator, $\omega_0^2$, $\omega^2$ and $\gamma\omega$, has the unit $\unit{1/s^2}$. The quotient has the unit m.

(b) In @eq:rsn-power, $F_0^2/m$ has the unit $\unit{N^2/kg} = \unit{kg\,m^2/s^4}$. The fraction has $\unit{1/s^3}$ over $\unit{1/s^4}$, the unit s. The product has the unit $\unit{kg\,m^2/s^3} = \unit{J/s} = \unit{W}$.

(c) $b$ has the unit kg/s, so $F_0^2/b$ has the unit $\unit{kg^2\,m^2/s^4}$ divided by $\unit{kg/s}$, which is $\unit{kg\,m^2/s^3} = \unit{W}$.
:::

::: answer exr:rsn-speaker
(a) $k = \qty{758}{N/m}$, $F_0/k = \qty{0.66}{mm}$. (b) $\qty{0.80}{mm}$ at $24^\circ$; $\qty{0.99}{mm}$ at $90^\circ$; $\qty{6.6}{\mu m}$ at $176^\circ$. (c) The mass-controlled region.
:::

::: solution exr:rsn-speaker
(a) $\omega_0 = 2\pi \times \qty{40}{Hz} = \qty{251}{rad/s}$, so $k = m\omega_0^2 = \qty{0.012}{kg} \times (\qty{251}{rad/s})^2 = \qty{758}{N/m}$, and $F_0/k = \qty{0.50}{N}/\qty{758}{N/m} = \qty{0.66}{mm}$.

(b) By @eq:rsn-scaled with $Q = 1.5$. At $\qty{20}{Hz}$, $u = 0.5$: $A/(F_0/k) = 1/\sqrt{0.5625 + 0.111} = 1.22$, so $A = \qty{0.80}{mm}$, and $\tan\delta = 0.333/0.75$, $\delta = 24^\circ$. At $\qty{40}{Hz}$, $u = 1$: $A = Q\,F_0/k = \qty{0.99}{mm}$ and $\delta = 90^\circ$. At $\qty{400}{Hz}$, $u = 10$: $A/(F_0/k) = 1/\sqrt{99^2 + 44} = 0.0101$, so $A = \qty{6.6}{\mu m}$, and $\tan\delta = 6.67/(-99)$, $\delta = 176^\circ$.

(c) At ten times $f_0$ the inertia term is $u^2 = 100$ times the spring term. The cone moves as a free mass, in the mass-controlled region.
:::

::: answer exr:rsn-read-phasor
(a) $\omega = 1.2\,\omega_0$, $Q = 5.0$. (b) $\delta = 151^\circ$. (c) $A = 2.0\,F_0/k$.
:::

::: solution exr:rsn-read-phasor
(a) The spring arrow has the length 1.00 and the inertia arrow 1.44, so $\omega^2/\omega_0^2 = 1.44$ and $\omega = 1.2\,\omega_0$. The drag arrow has the length 0.24, which is $\gamma\omega/\omega_0^2 = u/Q$. So $Q = 1.2/0.24 = 5.0$.

(b) The force arrow ends at $(-0.44, 0.24)$. Its angle from the real axis, which is the direction of $\tilde{x}$, is $180^\circ - \arctan(0.24/0.44) = 180^\circ - 28.6^\circ = 151^\circ$. This is the lag. Check: $\tan\delta = (u/Q)/(1 - u^2) = 0.24/(-0.44)$.

(c) The force arrow has the length $\sqrt{0.44^2 + 0.24^2} = 0.50$, so $F_0/(mA) = 0.50\,\omega_0^2$ and $A = F_0/(0.50\,m\omega_0^2) = 2.0\,F_0/k$.
:::

::: answer exr:rsn-peak-height
(a) $Q = 0.93$. (b) At $0.65\,\omega_0$. (c) See the solution.
:::

::: solution exr:rsn-peak-height
(a) By @eq:rsn-peak the peak is $Q/\sqrt{1 - 1/4Q^2}$ times $F_0/k$. Set it equal to 1.1 and square: $Q^2 = 1.21(1 - 1/4Q^2)$, or $Q^4 - 1.21Q^2 + 0.3025 = 0$. The roots are $Q^2 = 0.857$ and $0.353$. The second gives $Q < 1/\sqrt{2}$, where there is no peak, so $Q = \sqrt{0.857} = 0.93$.

(b) $\omega_\mathrm{peak} = \omega_0\sqrt{1 - 1/(2 \times 0.857)} = 0.65\,\omega_0$.

(c) With $s = u^2$, $D(s) = (1 - s)^2 + s/Q^2$ has the slope $D'(s) = -2(1 - s) + 1/Q^2$, which grows with $s$. At $s = 0$ it is $1/Q^2 - 2$, which is zero or positive for $Q \le 1/\sqrt{2}$. Then $D$ grows for all $s > 0$, and the amplitude falls from its value $F_0/k$ at $\omega = 0$, with no peak.
:::

::: answer exr:rsn-velocity-peak
(a) The largest velocity amplitude is $F_0/b$, at $\omega_0$. (b) See the solution.
:::

::: solution exr:rsn-velocity-peak
(a) By @eq:rsn-amplitude,
$$ \omega A = \frac{(F_0/m)\,\omega}{\sqrt{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}} = \frac{F_0/m}{\sqrt{(\omega_0^2/\omega - \omega)^2 + \gamma^2}} . $$
The first term under the root is zero at $\omega = \omega_0$ and positive elsewhere, so $\omega A$ is largest there, with the value $F_0/(m\gamma) = F_0/b$.

(b) The velocity amplitude is $1/\sqrt{2}$ of its peak where the root is $\sqrt{2}\,\gamma$, that is where $(\omega_0^2/\omega - \omega)^2 = \gamma^2$. Multiply by $\omega^2$: $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$. This is the condition for the half-power points. It must be, since $\langle P\rangle = \tfrac12b(\omega A)^2$.
:::

::: answer exr:rsn-amplitude-only
$Q \approx 24$.
:::

::: solution exr:rsn-amplitude-only
The power goes as $\omega^2A^2$, so its ratio to the peak is $1.02^2 \times (8.5/12)^2 = 0.522$. By @eq:rsn-lorentzian,
$$ \frac{(\gamma/2)^2}{(0.02\,\omega_0)^2 + (\gamma/2)^2} = 0.522 , $$
so $(\gamma/2)^2 \times 0.478 = 0.522 \times (0.02\,\omega_0)^2$, and $\gamma/2 = 1.045 \times 0.02\,\omega_0 = 0.0209\,\omega_0$. Then $\gamma = 0.042\,\omega_0$ and $Q = \omega_0/\gamma = 24$. The exact @eq:rsn-scaled gives $Q = 24.2$.
:::

::: answer exr:rsn-read-curve
(a) About $\qty{40}{mW}$ at $\qty{3.00}{Hz}$. (b) About $\qty{2.88}{Hz}$ and $\qty{3.13}{Hz}$. (c) $\Delta f = \qty{0.25}{Hz}$, $Q = 12$. (d) $\gamma = \qty{1.6}{1/s}$.
:::

::: solution exr:rsn-read-curve
(a) The points peak at about $\qty{40}{mW}$, at $\qty{3.00}{Hz}$.

(b) Half the peak is $\qty{20}{mW}$. The curve through the points crosses this level at about $\qty{2.88}{Hz}$ and $\qty{3.13}{Hz}$.

(c) $\Delta f = \qty{3.13}{Hz} - \qty{2.88}{Hz} = \qty{0.25}{Hz}$, and by @eq:rsn-q-width $Q = f_0/\Delta f = 3.00/0.25 = 12$.

(d) $\gamma = \Delta\omega = 2\pi\Delta f = 2\pi \times \qty{0.25}{Hz} = \qty{1.6}{1/s}$.
:::

::: answer exr:rsn-half-power-roots
(a) $\omega_\pm = \sqrt{\omega_0^2 + \gamma^2/4} \pm \gamma/2$. (b), (c) See the solution. (d) $1.105 - 0.905 = 0.200 = 1/Q$ and $0.905 \times 1.105 = 1.000$.
:::

::: solution exr:rsn-half-power-roots
(a) By @eq:rsn-power, $\langle P\rangle/P_\mathrm{max} = \gamma^2\omega^2/((\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2)$. It is $\tfrac12$ where $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$, so $\omega_0^2 - \omega^2 = \mp\gamma\omega$ and $\omega^2 \mp \gamma\omega - \omega_0^2 = 0$. The product of the two roots of each quadratic is $-\omega_0^2 < 0$, so each has one positive root:
$$ \omega_\pm = \pm\frac{\gamma}{2} + \sqrt{\frac{\gamma^2}{4} + \omega_0^2} . $$

(b) $\omega_+ - \omega_- = \gamma/2 + \gamma/2 = \gamma$. The square roots cancel.

(c) $\omega_+\omega_- = \left(\sqrt{\omega_0^2 + \gamma^2/4}\right)^2 - (\gamma/2)^2 = \omega_0^2$.

(d) For $Q = 5$, $\gamma = 0.2\,\omega_0$. The points of @fig:rsn-power differ by $0.200\,\omega_0$, and their product is $0.905 \times 1.105 = 1.000$ in units of $\omega_0^2$.
:::

::: answer exr:rsn-stored-energy
(a) $\langle K\rangle/\langle U\rangle = \omega^2/\omega_0^2$. (b) $2\pi E/\Delta E = k/(b\omega_0) = Q$.
:::

::: hint exr:rsn-stored-energy
Write $x = A\cos(\omega t - \delta)$ and $v = -\omega A\sin(\omega t - \delta)$, and use $\langle\cos^2\rangle = \langle\sin^2\rangle = \tfrac12$. For (b), the drive gives the mean power $\tfrac12b\omega_0^2A^2$ for one period $2\pi/\omega_0$.
:::

::: answer exr:rsn-buildup-count
(a) $\qty{50}{mm}$. (b) $\qty{8.0}{s}$, 16 cycles. (c) $\qty{3.1}{mm}$.
:::

::: solution exr:rsn-buildup-count
(a) At $\omega_0$ the steady amplitude is $Q\,F_0/k = 50 \times \qty{1.0}{mm} = \qty{50}{mm}$.

(b) By @eq:rsn-rise-time, $t = 2Q/\omega_0 = 100/(2\pi \times \qty{2.0}{Hz}) = \qty{8.0}{s}$. That is $8.0 \times 2.0 = 16$ cycles, or $Q/\pi$.

(c) At first the envelope of @eq:rsn-buildup grows as $Q(F_0/k)\gamma t/2$. In one period $2\pi/\omega_0$ this is $Q(F_0/k)\pi\gamma/\omega_0 = \pi F_0/k = \qty{3.1}{mm}$.
:::

::: answer exr:rsn-read-beats
(a) $\qty{5.0}{s}$, so the drive is $\qty{0.20}{Hz}$ from $f_0$. (b) About $2.8\,F_0/k$, so the drive is at $\qty{0.80}{Hz}$. (c) 8 cycles in $\qty{10}{s}$.
:::

::: solution exr:rsn-read-beats
(a) The swings are largest near 2.5, 7.5 and $\qty{12.5}{s}$, so the beat period is $\qty{5.0}{s}$. The beat frequency is $|f - f_\mathrm{d}| = \qty{0.20}{Hz}$, and $f_\mathrm{d} \approx f_0$ for $Q = 25$. So the drive is at $\qty{0.80}{Hz}$ or $\qty{1.20}{Hz}$.

(b) The steady amplitude at the end is about 2.8. By @eq:rsn-scaled with $Q = 25$, $u = 0.8$ gives $1/\sqrt{0.36^2 + 0.032^2} = 2.77$, and $u = 1.2$ gives $1/\sqrt{0.44^2 + 0.048^2} = 2.26$. So the drive is at $\qty{0.80}{Hz}$.

(c) From 20 to $\qty{30}{s}$ the record has 8 maxima, so the steady motion has the frequency $\qty{0.80}{Hz}$.
:::

::: answer exr:rsn-sweep
(a) The rate must be well below $\pi\Delta f^2$. (b) $\pi\Delta f^2 = \qty{2.0}{Hz/s}$; at a safe $\qty{0.2}{Hz/s}$, the sweep takes $\qty{100}{s}$.
:::

::: hint exr:rsn-sweep
The sweep at the rate $r$ spends the time $\Delta f/r$ inside the width of the resonance. Compare it with the time $2Q/\omega_0 = 1/(\pi\Delta f)$ that the amplitude needs to build up, @eq:rsn-rise-time.
:::

::: answer exr:rsn-seismometer
(a) $Z = \qty{1.00}{\mu m}$. (b) $Z = \qty{0.193}{\mu m}$. (c) $\qty{1.58e-4}{m/s^2}$; $a/\omega_0^2 = \qty{0.198}{\mu m}$.
:::

::: solution exr:rsn-seismometer
(a) $u = \qty{20}{Hz}/\qty{4.5}{Hz} = 4.44$. By @eq:rsn-seismometer with $Q = 0.70$, $Z/X_\mathrm{g} = 19.75/\sqrt{18.75^2 + 40.3} = 0.998$, so $Z = \qty{1.00}{\mu m}$. The geophone records the displacement of the ground.

(b) $u = \qty{2.0}{Hz}/\qty{4.5}{Hz} = 0.444$, so $u^2 = 0.198$, and $Z/X_\mathrm{g} = 0.198/\sqrt{0.802^2 + 0.403} = 0.193$. So $Z = \qty{0.193}{\mu m}$.

(c) The ground has the acceleration $\omega^2X_\mathrm{g} = (2\pi\times\qty{2.0}{Hz})^2\times\qty{1.0e-6}{m} = \qty{1.58e-4}{m/s^2}$. Divided by $\omega_0^2 = (2\pi\times\qty{4.5}{Hz})^2 = \qty{799}{1/s^2}$ it gives $\qty{0.198}{\mu m}$, within 3 % of (b). Below resonance the geophone works as an accelerometer.
:::

::: answer exr:rsn-quartz-drift
(a) $9.26\times10^{-8}$; $\qty{0.24}{s}$. (b) $3.29\times10^{-7}$; $\qty{0.85}{s}$.
:::

::: solution exr:rsn-quartz-drift
(a) By @eq:rsn-quartz-phase the fraction is $u - 1 = 0.005/(2\times2.7\times10^4) = 9.26\times10^{-8}$. In 30 days, $\qty{2.59e6}{s}$, the watch is off by $9.26\times10^{-8}\times\qty{2.59e6}{s} = \qty{0.24}{s}$.

(b) With $Q = 7600$ the fraction is $0.005/(2\times7600) = 3.29\times10^{-7}$, and the watch is off by $\qty{0.85}{s}$ in 30 days, three and a half times as much. A watch in air would need a better circuit.
:::

::: answer exr:rsn-mount
(a) $u = 4.82$, so $f_0 = \qty{5.19}{Hz}$. (b) $\qty{3.19e3}{N/m}$ per foot; a sag of $\qty{0.92}{cm}$. (c) $u = \sqrt{21}$, so $f_0 = \qty{5.46}{Hz}$. (d) $T = 10.05$, ten times the force.
:::

::: solution exr:rsn-mount
(a) The fan runs at $\qty{25}{Hz}$. We need $T \le 0.05$ in @eq:rsn-transmissibility with $Q = 10$. $T$ falls as $u$ grows, and solving $T = 0.05$ by trial gives $u = 4.82$. So $f_0 \le \qty{25}{Hz}/4.82 = \qty{5.19}{Hz}$.

(b) The total stiffness is $k = m(2\pi f_0)^2 = \qty{12}{kg}\times(2\pi\times\qty{5.19}{Hz})^2 = \qty{1.28e4}{N/m}$, or $\qty{3.19e3}{N/m}$ for each of four feet. The sag is $m\const{g}/k = \qty{0.92}{cm}$.

(c) With no damping $T = 1/(u^2 - 1) = 0.05$ gives $u^2 = 21$, $u = 4.58$ and $f_0 = \qty{5.46}{Hz}$. The damping of the rubber asks for a slightly softer mount.

(d) At $u = 1$, @eq:rsn-transmissibility gives $T = Q\sqrt{1 + 1/Q^2} = 10.05$. While the fan passes through $\qty{5.19}{Hz}$ the floor feels ten times its force, but the force of an unbalance at that low speed is only $(5.19/25)^2 = 4$ % of the force at full speed.
:::

::: answer exr:rsn-read-split
(a) $f_- = \qty{1.79}{Hz}$, $f_+ = \qty{2.24}{Hz}$; $f_-f_+ = \qty{4.01}{Hz^2}$. (b) $r = 0.05$. (c) $\qty{1.0}{t}$.
:::

::: solution exr:rsn-read-split
(a) The peaks are at $\qty{1.79}{Hz}$ and $\qty{2.24}{Hz}$. Their product is $\qty{4.01}{Hz^2}$, against $f_\mathrm{s}^2 = \qty{4.00}{Hz^2}$. This is $u_+^2u_-^2 = 1$ of @eq:rsn-tmd-split.

(b) By @eq:rsn-tmd-split, $u_+^2 - u_-^2 = 2\sqrt{r + r^2/4}$. From the readings, $(2.24^2 - 1.79^2)/2.00^2 = 0.453$, so $\sqrt{r + r^2/4} = 0.227$ and $r + r^2/4 = 0.0514$. Since $r^2/4$ is small, $r \approx 0.051$, about 0.05. The figure was drawn with $r = 0.05$, which gives peaks at 1.789 and $\qty{2.236}{Hz}$.

(c) $m_\mathrm{d} = rM = 0.05\times\qty{20}{t} = \qty{1.0}{t}$.
:::

::: answer exr:rsn-footbridge
(a) 22 walkers. (b) $b/b_\mathrm{c} = 0.13$. (c) $Q = 3.8$.
:::

::: solution exr:rsn-footbridge
(a) The damping rate is $\gamma = 4\pi f(b/b_\mathrm{c}) = 4\pi\times\qty{0.9}{Hz}\times0.005 = \qty{0.0565}{1/s}$. By @eq:rsn-walkers-limit, $N_\mathrm{L} = 2M\gamma/b_\mathrm{w} = 2\times\qty{6.0e4}{kg}\times\qty{0.0565}{1/s}/\qty{300}{N\,s/m} = 22.6$. So 22 walkers are safe, and the 23rd tips the mode over.

(b) Solve @eq:rsn-walkers-limit for the damping ratio with $N_\mathrm{L} = 600$: $b/b_\mathrm{c} = N_\mathrm{L}b_\mathrm{w}/8\pi fM = 600\times\qty{300}{N\,s/m}/(8\pi\times\qty{0.9}{Hz}\times\qty{6.0e4}{kg}) = 0.133$, 13 % of critical damping, 27 times the bare bridge.

(c) $Q = 1/(2\times0.133) = 3.8$. The bridge must become a poor oscillator, as the Millennium Bridge did with its dampers.
:::

::: answer exr:rsn-flutter
(a) About $\qty{0.012}{1/s}$, 6 % per cycle. (b) $\gamma_\mathrm{eff} \approx \qty{-0.024}{1/s}$. (c) $\qty{0.030}{1/s}$, 16 % per cycle, $\gamma_\mathrm{eff} \approx \qty{-0.06}{1/s}$.
:::

::: hint exr:rsn-flutter
A free motion has the amplitude $e^{-\gamma_\mathrm{eff}t/2}$, so a growing one has a negative $\gamma_\mathrm{eff}$. Its growth from $1^\circ$ to $35^\circ$ in the time $t$ gives the rate $\ln35/t$. One cycle at $\qty{0.20}{Hz}$ lasts $\qty{5}{s}$.
:::

::: answer exr:rsn-glass-data
(a) The slope is about $\qty{-5.5}{1/s}$. (b) $Q \approx 700$ and $\Delta f \approx \qty{1.8}{Hz}$. (c) Well below $\pi\Delta f^2 \approx \qty{10}{Hz/s}$.
:::

::: solution exr:rsn-glass-data
(a) The values of $\ln a$ are $-0.025$, $-0.565$, $-1.106$, $-1.711$, $-2.241$, $-2.781$ and $-3.347$, and they lie on a straight line. The best line through these seven points has the slope $\qty{-5.55}{1/s}$. The two end points by themselves give $(-3.347 + 0.025)/\qty{0.6}{s} = \qty{-5.54}{1/s}$.

(b) The slope is $-\gamma/2$, so, as in the lab, $Q = \pi f_0/|\text{slope}| = \pi\times\qty{1240}{Hz}/\qty{5.55}{1/s} = 702$. The width is $\Delta f = f_0/Q = \qty{1.77}{Hz}$. The 13 readings of the data set give the slope $\qty{-5.53}{1/s}$ and $Q = 704$. The model that made the readings put in $Q = 700$.

(c) By @exr:rsn-sweep the sweep must be well below $\pi\Delta f^2 = \pi\times(\qty{1.77}{Hz})^2 = \qty{9.8}{Hz/s}$. This glass has a wider resonance than the glass of the lab and may be swept four times as fast.
:::

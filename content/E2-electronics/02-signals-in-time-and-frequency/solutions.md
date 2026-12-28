---
title: Solutions
---

## Check yourself

::: answer chk:sig-ready
1. $X_C = 1/(2\pi \times 1590 \times 10^{-8}) = \qty{10.0}{kΩ}$, and $X_L = 2\pi \times 5030 \times 0.010 = \qty{316}{Ω}$.
2. $X_L = 2\pi \times 1590 \times 0.010 = \qty{99.9}{Ω}$, so $\lvert Z\rvert = \sqrt{100^2 + 99.9^2} = \qty{141}{Ω}$, at the angle $\arctan(99.9/100) = 45.0^\circ$.
3. $RC = 10^4 \times 10^{-8} = \qty{100}{\mu s}$. After one time constant the capacitor has $5.0 \times (1 - \mathrm{e}^{-1}) = \qty{3.16}{V}$.
4. $1.0/\sqrt{2} = \qty{0.707}{V}$.
5. $3$, $0.301$, $-0.301$ and $0.0316$.
:::

::: answer chk:sig-signals
1. The amplitude is $220\sqrt{2} = \qty{311}{V}$ and the peak-to-peak value $\qty{622}{V}$. The period is $1/50 = \qty{20}{ms}$, and $\omega = 2\pi \times 50 = \qty{314}{rad/s}$.
2. The delay is $0.1$ of the period of $\qty{0.5}{ms}$, so the phase is $-0.1 \times 360^\circ = -36^\circ$. At $\qty{20}{kHz}$ the delay is one whole period, $-360^\circ$, and the sine looks exactly as if it had no delay at all.
3. The mean is $\qty{1.0}{V}$. The changing part is a square wave of amplitude $\qty{1.0}{V}$, with sines at $\qty{500}{Hz}$, $\qty{1500}{Hz}$ and $\qty{2500}{Hz}$ of amplitudes $4/\pi = \qty{1.27}{V}$, $4/(3\pi) = \qty{0.424}{V}$ and $4/(5\pi) = \qty{0.255}{V}$.
4. The mean square is $1.0^2 + 1.0^2/2 = \qty{1.5}{V^2}$, so the rms value is $\qty{1.22}{V}$.
:::

::: answer chk:sig-response
1. $f_\mathrm{c} = 1/(2\pi \times 4700 \times 22 \times 10^{-9}) = \qty{1.54}{kHz}$.
2. Low-pass at $x = 2$: $1/\sqrt{5} = 0.447$ and $-\arctan 2 = -63.4^\circ$. High-pass at $x = 0.5$: $0.5/\sqrt{1.25} = 0.447$ and $90^\circ - 26.6^\circ = +63.4^\circ$.
3. At the corner each part has $1/\sqrt{2}$ of the input, so the oscilloscope shows the amplitude $\qty{0.707}{V}$ across each, and a meter on AC volts reads $\qty{0.500}{V}$ rms across each, with $\qty{0.707}{V}$ rms at the input. The two voltages are $90^\circ$ apart, so their phasors add as the sides of a right triangle, $\sqrt{0.707^2 + 0.707^2} = 1.0$, and not as numbers.
4. By one time constant, $RC = 1/(2\pi \times 1000) = \qty{159}{\mu s}$.
:::

::: answer chk:sig-bode
1. $20\log_{10}5 = 14.0$ dB, $20\log_{10}0.2 = -14.0$ dB, and $20\log_{10}3000 = 69.5$ dB. $-12$ dB is the ratio $10^{-0.6} = 0.251$, about a quarter: two factors of 2, $6$ dB each.
2. The chain has $+57$ dB, a factor $10^{57/20} = 708$, so the output is $\qty{3.54}{V}$ rms.
3. The sketch gives $-20\log_{10}30 = -29.5$ dB. The true gain is $-10\log_{10}901 = -29.55$ dB, a ratio of $0.0333$: one and a half decades above the corner, the sketch is off by $0.005$ dB.
4. $12800/50 = 256$, which is $\log_{10}256 = 2.41$ decades and, since $256 = 2^8$, exactly 8 octaves.
:::

::: answer chk:sig-second-order
1. $f_0 = 1/(2\pi\sqrt{10^{-3} \times 10^{-8}}) = \qty{50.3}{kHz}$. $Q = \omega_0L/R = \qty{316}{Ω}/\qty{50}{Ω} = 6.32$, and $\Delta f = R/(2\pi L) = \qty{7.96}{kHz}$.
2. At $f_0$ the gain is $Q = 6.32$, or $+16.0$ dB. Far above it falls at $40$ dB per decade.
3. $R = 2\sqrt{L/C} = 2\sqrt{10^5}\,\unit{Ω} = \qty{632}{Ω}$, with $Q = 0.5$.
4. The period of $\qty{0.10}{ms}$ gives $f_0 \approx \qty{10}{kHz}$. The ringing falls to a few percent in about $Q$ periods, so $Q \approx 10$.
:::

::: answer chk:sig-time-frequency
1. The upper corner is $\qty{20}{kHz}$, so $t_\mathrm{r} \approx 0.35/\qty{20}{kHz} = \qty{17.5}{\mu s}$. The lower corner does not matter for the edge.
2. $f_\mathrm{c} \approx 0.35/\qty{2.0}{\mu s} = \qty{175}{kHz}$.
3. The half period is $\qty{0.25}{ms} = RC$, so $a = \mathrm{e}^{-1} = 0.368$, and by @eq:sig-square-levels the output swings between $1/1.368 = \qty{0.731}{V}$ and $0.368/1.368 = \qty{0.269}{V}$.
4. By @eq:sig-tilt, $\pi f_\mathrm{L}/\qty{50}{Hz} < 0.02$, so $f_\mathrm{L} < \qty{0.318}{Hz}$.
:::

::: answer chk:sig-lumped
1. $\ell < v/(10f)$ gives $f < v/(10\ell) = \qty{2.0e8}{m/s}/\qty{10}{m} = \qty{20}{MHz}$.
2. No, but it is close. The delay of $\qty{30}{cm}$ is $\qty{1.5}{ns}$, more than $t_\mathrm{r}/3.5 = \qty{1.43}{ns}$; in the same way $0.35/\qty{5}{ns} = \qty{70}{MHz}$ has $\lambda/10 = \qty{0.286}{m}$, a little less than the cable. The cable is on the border, and its edges will show small waves.
3. $Z_0 = \sqrt{L'/C'} = \sqrt{2500}\,\unit{Ω} = \qty{50}{Ω}$, and $v = 1/\sqrt{L'C'} = \qty{2.0e8}{m/s}$.
4. The loop has $\qty{20}{m}$ of copper, so $R = 1.68 \times 10^{-8} \times 20/(1.5 \times 10^{-6}) = \qty{0.224}{Ω}$. The speaker gets $4/4.224 = 0.947$ of the voltage, a loss of $0.47$ dB.
:::

::: answer chk:sig-sound-card
1. $f_\mathrm{L} = 1/(2\pi \times 47000 \times 2.2 \times 10^{-6}) = \qty{1.54}{Hz}$, and by @eq:sig-tilt the sag is $\pi \times 1.54/50 = 0.097$ of the amplitude, about 10 percent.
2. Up to half the rate of samples, $\qty{22.05}{kHz}$, as Chapter 9 shows.
3. The amplitude may be $\qty{0.90}{V}$, so the rms value is $0.90/\sqrt{2} = \qty{0.636}{V}$.
4. One end of every input of the card is its ground, and it is joined to the ground of the output. In the band-pass neither end of the coil is at ground: it sits between the source and the capacitor. A channel across it would join one of its ends to ground and short out part of the circuit.
:::

## Exercises

::: answer exr:sig-rms-sum
(a) $\qty{2.92}{V}$. (b) $\qty{0.791}{V}$. (c) For different frequencies the cross terms have the mean zero; for one frequency the phasors add, $\qty{1.06}{V}$ in step and $\qty{0.354}{V}$ in opposite phase.
:::

::: solution exr:sig-rms-sum
(a) The mean square is $2.0^2 + 3.0^2/2 = \qty{8.5}{V^2}$, so the rms value is $\qty{2.92}{V}$.

(b) $1.0^2/2 + 0.50^2/2 = \qty{0.625}{V^2}$, so the rms value is $\qty{0.791}{V}$.

(c) The square of the sum has a cross term, twice the product of the two sines. Over a long time the product of two sines of different frequencies is as often positive as negative, and its mean is zero; so is the product of a sine with a steady voltage. For two sines of the same frequency the cross term does not vanish: in step their amplitudes add, $\qty{1.5}{V}$, with the rms value $\qty{1.06}{V}$; in opposite phase they give $\qty{0.50}{V}$, with $\qty{0.354}{V}$. Then the phasors add, not the squares.
:::

::: answer exr:sig-delay
(a) $\qty{25.3}{ns}$. (b) $910^\circ$ at $\qty{100}{MHz}$, $0.18^\circ$ at $\qty{20}{kHz}$. (c) The speaker cable.
:::

::: solution exr:sig-delay
(a) $t = 5.0/(0.66 \times 2.998 \times 10^8) = \qty{25.3}{ns}$.

(b) At $\qty{100}{MHz}$: $360^\circ \times 10^8 \times 25.27 \times 10^{-9} = 910^\circ$, about two and a half turns. At $\qty{20}{kHz}$: $360^\circ \times 2 \times 10^4 \times 25.27 \times 10^{-9} = 0.18^\circ$.

(c) The speaker cable. A phase of $0.18^\circ$ is far below anything one can hear or measure: the two ends move together, and the cable is two wires with a little resistance. Along the antenna cable the phase turns more than twice, and the voltage at one end says little about the voltage at the other at the same moment.
:::

::: answer exr:sig-triangle
(a) $A^2/3$. (b) $0.9855$ of it, against $0.811$ for the square wave.
:::

::: solution exr:sig-triangle
(a) In a quarter period the wave goes in a straight line from $0$ to $A$, $v = As$ with $s$ from 0 to 1, and the other quarters repeat it with signs. The mean of $v^2$ is $A^2\int_0^1 s^2\,\mathrm{d}s = A^2/3$.

(b) The fundamental has the amplitude $8A/\pi^2$ and the mean square $(8A/\pi^2)^2/2 = 32A^2/\pi^4$. Its fraction is $96/\pi^4 = 0.9855$, against $0.811$ for the square wave. The triangle wave has no jumps, only corners, so its harmonics fall as $1/n^2$ and carry little: it is close to a sine already. All the terms give $(32A^2/\pi^4) \times \pi^4/96 = A^2/3$.
:::

::: answer exr:sig-corner-design
(a) $\qty{4681}{Ω}$. (b) $\qty{4.7}{kΩ}$, with $f_\mathrm{c} = \qty{3386}{Hz}$. (c) $0.321$, or $-9.9$ dB.
:::

::: solution exr:sig-corner-design
(a) $R = 1/(2\pi \times 3400 \times 10^{-8}) = \qty{4681}{Ω}$.

(b) $\qty{4.7}{kΩ}$, with $f_\mathrm{c} = 1/(2\pi \times 4700 \times 10^{-8}) = \qty{3386}{Hz}$.

(c) $x = 10000/3386 = 2.953$, so the gain is $1/\sqrt{1 + 8.72} = 0.321$, or $-9.9$ dB.
:::

::: answer exr:sig-coupling
(a) At most $\qty{6.99}{Hz}$. (b) $\qty{2.28}{\mu F}$. (c) Not $\qty{2.2}{\mu F}$ ($-0.53$ dB at $\qty{20}{Hz}$); $\qty{4.7}{\mu F}$ ($-0.12$ dB).
:::

::: solution exr:sig-coupling
(a) $-0.5$ dB is the ratio $10^{-0.025} = 0.9441$. The high-pass gain $x/\sqrt{1 + x^2}$ reaches it at $x^2 = 0.8913/0.1087 = 8.20$, $x = 2.86$. So the corner must be at most $20/2.86 = \qty{6.99}{Hz}$.

(b) $C = 1/(2\pi \times 10^4 \times 6.99) = \qty{2.28}{\mu F}$.

(c) $\qty{2.2}{\mu F}$ is just too small: its corner is $\qty{7.23}{Hz}$, $x = 20/7.234 = 2.765$ at $\qty{20}{Hz}$, and the gain is $0.940$, or $-0.53$ dB. Take $\qty{4.7}{\mu F}$: the corner is $\qty{3.39}{Hz}$ and the loss at $\qty{20}{Hz}$ is $0.12$ dB. Electrolytic capacitors are also made to about $\pm20$ percent, another reason to keep a margin.
:::

::: answer exr:sig-loaded-filter
(a) $H = 1/(2 + \mathrm{i}\omega RC)$. (b) $0.5$, or $-6.02$ dB. (c) $\qty{3.18}{kHz}$. (d) $V_\mathrm{Th} = V_\mathrm{in}/2$ and $R_\mathrm{Th} = \qty{5}{kΩ}$.
:::

::: solution exr:sig-loaded-filter
(a) The capacitor and the load in parallel have $Z_\mathrm{p} = R/(1 + \mathrm{i}\omega RC)$. The divider gives
$$ H = \frac{Z_\mathrm{p}}{R + Z_\mathrm{p}} = \frac{1}{(1 + \mathrm{i}\omega RC) + 1} = \frac{1}{2 + \mathrm{i}\omega RC} . $$

(b) At low frequency $H = 0.5$, or $-6.02$ dB.

(c) The gain is $0.5/\sqrt{2}$ where $\omega RC = 2$, so the corner is $2/(2\pi RC) = \qty{3.18}{kHz}$, twice the corner without the load.

(d) The source and the two resistors form a divider with $V_\mathrm{Th} = V_\mathrm{in}/2$ and $R_\mathrm{Th} = R/2 = \qty{5}{kΩ}$, and this source drives the capacitor. The output is half as large, and the corner $1/(2\pi R_\mathrm{Th}C)$ is twice as high.
:::

::: answer exr:sig-db-chain
(a) $40$ dB, so $\qty{1.0}{mV}$ rms. (b) $60$ dB. (c) $40$ dB.
:::

::: solution exr:sig-db-chain
(a) $20 - 6 + 26 = 40$ dB, a ratio of $100$, so the output is $\qty{1.0}{mV}$ rms.

(b) The signal must grow by $1000$ more, which is $60$ dB.

(c) The power grows as the square of the voltage, by $100^2 = 10^4$, which is $40$ dB in the power form $10\log_{10}10^4$, the same number of decibels.
:::

::: answer exr:sig-rlc-design
(a) $\qty{2.53}{\mu F}$. (b) $\qty{12.6}{Ω}$ and $\qty{200}{Hz}$. (c) $\qty{8.6}{Ω}$; the peak gain is $0.68$, or $-3.3$ dB.
:::

::: solution exr:sig-rlc-design
(a) $C = 1/(\omega_0^2L) = 1/((2\pi \times 1000)^2 \times 0.010) = \qty{2.53}{\mu F}$.

(b) $R = \omega_0L/Q = \qty{62.8}{Ω}/5 = \qty{12.6}{Ω}$, and $\Delta f = f_0/Q = \qty{200}{Hz}$.

(c) The loop must have $\qty{12.6}{Ω}$ in all, so the resistor is $\qty{8.6}{Ω}$ (a standard $\qty{8.2}{Ω}$ gives $Q = 5.2$). At the centre the current is $V_\mathrm{in}/\qty{12.6}{Ω}$, and only the resistor's share of the voltage is the output: the peak gain is $8.6/12.6 = 0.68$, or $-3.3$ dB, not 1. The shape and the width stay as in (b).
:::

::: answer exr:sig-ringing
(a) $f_0 = \qty{5033}{Hz}$, $Q = 15.8$. (b) $+24.0$ dB. (c) $\qty{1.91}{V}$; about $\qty{3}{ms}$.
:::

::: solution exr:sig-ringing
(a) $f_0 = \qty{5033}{Hz}$ as in @ex:sig-bandpass, and $Q = \qty{316.2}{Ω}/\qty{20}{Ω} = 15.8$.

(b) By @eq:sig-peak the peak is $15.8/\sqrt{1 - 0.001} = 15.8$, or $+24.0$ dB, at nearly $f_0$.

(c) $\gamma = R/(2L) = \qty{1000}{s^{-1}}$ and $\omega_\mathrm{d} = \qty{31607}{rad/s}$, so the overshoot is $\mathrm{e}^{-\pi \times 1000/31607} = \mathrm{e}^{-0.0994} = 0.905$, and the first top is $\qty{1.91}{V}$. The ringing falls to about 4 percent in $Q \approx 16$ periods, about $\qty{3}{ms}$. A coil with no added resistor makes a poor low-pass: it rings, and it boosts the band near $f_0$ sixteen times.
:::

::: answer exr:sig-scope-rise
(a) $\qty{17.5}{ns}$. (b) $\qty{20.2}{ns}$. (c) At least $\qty{109}{MHz}$.
:::

::: solution exr:sig-scope-rise
(a) $t_\mathrm{r} = 0.35/\qty{20}{MHz} = \qty{17.5}{ns}$.

(b) The squares add: $\sqrt{10^2 + 17.5^2}\ \mathrm{ns} = \qty{20.2}{ns}$. The screen shows twice the true rise time, and most of what it shows is the oscilloscope.

(c) $\sqrt{1 + (t_\mathrm{s}/\qty{10}{ns})^2} \le 1.05$ gives $t_\mathrm{s} \le 0.320 \times \qty{10}{ns} = \qty{3.20}{ns}$, so the bandwidth must be at least $0.35/\qty{3.20}{ns} = \qty{109}{MHz}$. The rule of thumb that follows: the oscilloscope should be about three times faster than the edge.
:::

::: answer exr:sig-square-design
(a) $RC \le \qty{109}{\mu s}$ and $f_\mathrm{c} \ge \qty{1.46}{kHz}$. (b) $\qty{240}{\mu s}$. (c) $1.46$ times.
:::

::: solution exr:sig-square-design
(a) The output reaches $V_\text{max} = 1/(1 + a)$, and $V_\text{max} \ge 0.99$ needs $a \le 0.0101$. So $T/(2RC) = \pi f_\mathrm{c}/f \ge -\ln 0.0101 = 4.60$. With $T/2 = \qty{0.50}{ms}$ this gives $RC \le \qty{109}{\mu s}$ and $f_\mathrm{c} \ge 4.60 \times \qty{1.0}{kHz}/\pi = \qty{1.46}{kHz}$. The lowest level is $a/(1 + a) \le 0.01$ by the same number.

(b) $t_\mathrm{r} = RC\ln 9 = 2.20 \times \qty{109}{\mu s} = \qty{240}{\mu s}$, about half of the half period.

(c) The corner is only $1.46$ times the frequency of the wave: the third harmonic is above it and is cut to $0.44$ of its size. Yet each top reaches 99 percent of the step. The wave is not square at its edges, which take a quarter of a millisecond, but it reaches its levels. How square a wave must stay depends on what is asked of it, and a filter that keeps only the fundamental and a weakened third harmonic is enough for a digital signal that is read only in the middle of each bit.
:::

::: answer exr:sig-card-square
(a) $1.26$ of the amplitude. (b) $\qty{1.09}{V}$ at the start and $\qty{0.31}{V}$ at the end. (c) Yes, for about $\qty{1.7}{ms}$ at the start of each top. (d) $\qty{251}{Hz}$.
:::

::: solution exr:sig-card-square
(a) $\pi f_\mathrm{L}/f = \pi \times 8/20 = 1.26$: a sag larger than the whole amplitude, which cannot be. The formula assumes that the output decays only a little in each half period, $f_\mathrm{L} \ll f$, and here it decays to less than a third.

(b) The time constant is $RC = 1/(2\pi \times \qty{8.0}{Hz}) = \qty{19.9}{ms}$, and in the half period of $\qty{25}{ms}$ the output decays by $a = \mathrm{e}^{-\pi f_\mathrm{L}/f} = \mathrm{e}^{-1.257} = 0.285$. If a top starts at $V_1$, it ends at $aV_1$; the edge takes it down by $\qty{1.40}{V}$, to $aV_1 - \qty{1.40}{V}$, and by symmetry that is $-V_1$. So $V_1 = \qty{1.40}{V}/(1 + a) = \qty{1.09}{V}$, and the top ends at $\qty{0.31}{V}$.

(c) Each top starts at $\qty{1.09}{V}$, above the full scale of $\qty{1.0}{V}$, so it clips until it has decayed to $\qty{1.0}{V}$, after $RC\ln 1.09 = \qty{1.7}{ms}$. The wave at the jack never goes beyond $\qty{0.70}{V}$: the high-pass made it larger, by moving each top so that its mean is zero. This is one more step of the lab in thought: a square wave of low frequency needs more room below the full scale than a sine of the same amplitude.

(d) $\pi \times 8/f \le 0.10$ gives $f \ge \qty{251}{Hz}$. There the decay in each half period is small, and the formula holds: the exact sag, $2(1 - a)/(1 + a)$, is $0.0999$.
:::

::: answer exr:sig-guitar-cable
(a) Yes, by a factor of about 170. (b) $\qty{5.3}{kHz}$; a duller sound. (c) $\qty{159}{kHz}$.
:::

::: solution exr:sig-guitar-cable
(a) At $\qty{20}{kHz}$, $\lambda = \qty{2.0e8}{m/s}/\qty{2.0e4}{Hz} = \qty{10}{km}$, and $\lambda/10 = \qty{1}{km}$, about 170 times the length of the cable.

(b) The cable is $C = 6.0 \times \qty{100}{pF} = \qty{600}{pF}$, across the input of the amplifier, and with the pickup it makes an RC low-pass with $f_\mathrm{c} = 1/(2\pi \times 50000 \times 6.0 \times 10^{-10}) = \qty{5.3}{kHz}$. The harmonics above it are cut, and the guitar sounds duller with a long cable than with a short one, though the cable is lumped and its resistance is tiny.

(c) $C = \qty{5.0}{nF}$ and $f_\mathrm{c} = 1/(2\pi \times 200 \times 5.0 \times 10^{-9}) = \qty{159}{kHz}$, far above the band. The capacitance of a cable matters in proportion to the resistance of the source that charges it: $\qty{50}{kΩ}$ notices $\qty{600}{pF}$ in the band of sound, and $\qty{200}{Ω}$ does not notice $\qty{5}{nF}$.
:::

::: answer exr:sig-twin-lead
(a) $Z_0 = \qty{301}{Ω}$, $v = \qty{2.46e8}{m/s} = 0.82c$. (b) $\qty{0.25}{m}$. (c) $438^\circ$.
:::

::: solution exr:sig-twin-lead
(a) $Z_0 = \sqrt{L'/C'} = \sqrt{1.22 \times 10^{-6}/1.35 \times 10^{-11}}\,\unit{Ω} = \qty{301}{Ω}$, the "$\qty{300}{Ω}$" printed on the lead. $v = 1/\sqrt{L'C'} = 1/\sqrt{1.647 \times 10^{-17}}\,\unit{m/s} = \qty{2.46e8}{m/s}$, which is $0.82c$.

(b) $\lambda = v/f = \qty{2.46}{m}$, so $\ell < \lambda/10 = \qty{0.25}{m}$.

(c) $\qty{3.0}{m}$ holds $3.0/2.46 = 1.22$ wavelengths, so the lag is $1.22 \times 360^\circ = 438^\circ$. The lead from an antenna on a roof is a path for waves, not a pair of nodes.
:::

::: answer exr:sig-lab-loading
(a) $-0.42$ dB and $\qty{1.67}{kHz}$. (b) At least $\qty{86}{kΩ}$. (c) $-15.6$ dB and $\qty{9.5}{kHz}$.
:::

::: solution exr:sig-lab-loading
(a) At low frequency $H = 1/(1 + 1/20) = 0.952$, or $-0.42$ dB. The size of $H$ is $1/\sqrt2$ of this where $\omega RC = 1 + R/R_\mathrm{in} = 1.05$, at $f = 1.05/(2\pi \times \qty{100}{\mu s}) = \qty{1.67}{kHz}$.

(b) $20\log_{10}(1 + R/R_\mathrm{in}) < 0.1$ needs $R/R_\mathrm{in} < 10^{0.005} - 1 = 0.0116$, so $R_\mathrm{in} > \qty{86}{kΩ}$. A sound card does not have it, and that is why the lab puts the load into its model.

(c) Now $R/R_\mathrm{in} = 5$, so the gain at low frequency is $1/6 = 0.167$, or $-15.6$ dB, and the corner is at $\omega RC = 6$, six times higher, $\qty{9.5}{kHz}$. The card records a different filter. The resistor of a filter that a sound card reads must be small against $\qty{20}{kΩ}$, and the capacitor large to match, which is why the lab uses $\qty{1.0}{kΩ}$ and $\qty{100}{nF}$.
:::

::: answer exr:sig-lab-q
(a) $\qty{5.04}{kHz}$. (b) $\qty{4.11}{kHz}$ and $\qty{6.18}{kHz}$; $\Delta f = \qty{2.07}{kHz}$, $Q = 2.43$. (c) $2.43$. (d) $+44^\circ$ and $-44^\circ$; the model says $\pm45^\circ$.
:::

::: hint exr:sig-lab-q
Between two points $(f_1, y_1)$ and $(f_2, y_2)$ of the table, a level $y$ is reached at $f = f_1 + (f_2 - f_1)(y - y_1)/(y_2 - y_1)$. In (a) the level is a phase of $0^\circ$; in (b) it is a gain of $-2.3 - 3 = -5.3$ dB, once on each side of the top. In (d) interpolate the phase in the same way.
:::

::: solution exr:sig-lab-q
(a) The phase falls from $2^\circ$ at $\qty{5.0}{kHz}$ to $-24^\circ$ at $\qty{5.5}{kHz}$, and passes zero a fraction $2/26$ of the way: $f_0 = \qty{5.04}{kHz}$.

(b) The level $3$ dB below the top is $-5.3$ dB. On the low side it lies between $-5.8$ dB at $\qty{4}{kHz}$ and $-3.5$ dB at $\qty{4.5}{kHz}$, a fraction $0.5/2.3 = 0.22$ of the way, at $\qty{4.11}{kHz}$. On the high side it lies between $-4.7$ dB at $\qty{6}{kHz}$ and $-8.0$ dB at $\qty{7}{kHz}$, a fraction $0.6/3.3 = 0.18$ of the way, at $\qty{6.18}{kHz}$. So $\Delta f = \qty{2.07}{kHz}$ and $Q = f_0/\Delta f = 5.04/2.07 = 2.43$.

(c) $\omega_0L = 2\pi \times 5030 \times 0.010 = \qty{316}{Ω}$, and $Q = 316/130 = 2.43$, the value read from the record. The ideal model, with $R = \qty{100}{Ω}$ and no coil resistance, would give $3.16$ and a bandwidth of $\qty{1.59}{kHz}$.

(d) Interpolated in the same way, the phase is $48^\circ - 0.22 \times 19^\circ = 44^\circ$ at $\qty{4.11}{kHz}$, and $-41^\circ - 0.18 \times 18^\circ = -44^\circ$ at $\qty{6.18}{kHz}$. At the half-power points the phase of the band-pass is $\pm45^\circ$, where $Q(x - 1/x) = \pm1$, so the gain and the phase tell the same story. The two frequencies also have the product $4.11 \times 6.18 = 25.4$, close to $f_0^2 = 25.3$, as the two half-power points of a series RLC should.
:::

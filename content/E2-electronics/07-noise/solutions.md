---
title: Solutions
---

## Check yourself

::: answer chk:nse-ready
1. The rms value is $\qty{1.0}{V}/\sqrt{2} = \qty{0.71}{V}$, and the mean power is $(\qty{0.71}{V})^2/\qty{10}{kΩ} = \qty{50}{\mu W}$.
2. $f_\mathrm{c} = 1/(2\pi \times \qty{10}{kΩ} \times \qty{10}{nF}) = \qty{1.59}{kHz}$. At ten times the corner the size falls to $1/\sqrt{101} = 0.0995$, about a tenth.
3. Up to half the rate, $\qty{24}{kHz}$. A record of $\qty{2}{s}$ holds 96 000 samples.
4. The gain is $1 + R_2/R_1 = 101$, and the output is $101 \times \qty{18}{\mu V} = \qty{1.8}{mV}$.
:::

::: answer chk:nse-describing
1. The trace is about $6\sigma$ tall, so $\sigma \approx \qty{30}{mV}/6 = \qty{5}{mV}$.
2. The mean squares add to $4 + 9 + 36 = 49$ in squared microvolts, so the sum is $\qty{7.0}{\mu V}$. Without the $\qty{6}{\mu V}$ source, $\sqrt{13} = 3.6$ gives $\qty{3.6}{\mu V}$.
3. The noise bandwidth is $(\pi/2) \times \qty{1}{kHz} = \qty{1.57}{kHz}$, so the noise is $\qty{20}{nV/\sqrt{Hz}} \times \sqrt{\qty{1571}{Hz}} = \qty{0.79}{\mu V}$.
:::

::: answer chk:nse-johnson
1. $\sqrt{\qty{1.62e-20}{J} \times \qty{4700}{Ω}} = \qty{8.7}{nV/\sqrt{Hz}}$, and in $\qty{20}{kHz}$ it gives $\qty{1.23}{\mu V}$.
2. The pair is $\qty{50}{kΩ}$, and $\sqrt{4k_\mathrm{B}T/R} = \qty{0.57}{pA/\sqrt{Hz}}$.
3. $\sqrt{k_\mathrm{B}T/C} = \sqrt{\qty{4.05e-21}{J}/\qty{1}{pF}} = \qty{64}{\mu V}$.
:::

::: answer chk:nse-shot
1. $\sqrt{2e \times \qty{10}{nA} \times \qty{1}{kHz}} = \qty{1.8}{pA}$, a share of 0.018 % of the current.
2. Above $2k_\mathrm{B}T/(eR) = \qty{50.5}{mV}/\qty{100}{kΩ} = \qty{0.51}{\mu A}$.
3. The mean square doubles, so the rms noise grows by $\sqrt{2} = 1.41$.
:::

::: answer chk:nse-flicker
1. By @eq:nse-flicker, $\qty{10}{nV/\sqrt{Hz}} \times \sqrt{11} = \qty{33}{nV/\sqrt{Hz}}$ at $\qty{1}{Hz}$, and $\qty{10}{nV/\sqrt{Hz}} \times \sqrt{1.01} = \qty{10.05}{nV/\sqrt{Hz}}$ at $\qty{1}{kHz}$.
2. It stays the same. A mean over a time $T$ cuts what changes faster than about $1/T$, and the comparison of neighbouring means cuts what changes far more slowly. That band has a fixed ratio of edges, so it holds the same share of $1/f$ noise for $\qty{10}{s}$ and for $\qty{100}{s}$. What grows is the spread of the values within the longer record.
3. Hum. A noise in each bin would fall to half its mean square, and its root by $\sqrt{2}$.
:::


## Exercises

::: answer exr:nse-budget
(a) 12.7, 8.0 and $\qty{10.0}{nV/\sqrt{Hz}}$; the sum is $\qty{18.1}{nV/\sqrt{Hz}}$. (b) $\qty{2.55}{\mu V}$. (c) The resistor: $\qty{14.3}{nV/\sqrt{Hz}}$.
:::

::: solution exr:nse-budget
(a) The resistor gives $\sqrt{\qty{1.62e-20}{J} \times \qty{10}{kΩ}} = \qty{12.7}{nV/\sqrt{Hz}}$. The current noise gives $\qty{1.0}{pA/\sqrt{Hz}} \times \qty{10}{kΩ} = \qty{10.0}{nV/\sqrt{Hz}}$. The three are independent, so their densities add: $12.7^2 + 8.0^2 + 10.0^2 = 326$, and the root is $\qty{18.1}{nV/\sqrt{Hz}}$.

(b) $\qty{18.1}{nV/\sqrt{Hz}} \times \sqrt{\qty{20000}{Hz}} = \qty{2.55}{\mu V}$.

(c) Halving the largest source helps most. With the resistor noise halved, the sum is $\qty{14.3}{nV/\sqrt{Hz}}$. Halving the current noise gives 15.8, and halving the voltage noise 16.7. Halving the resistor noise needs a source of a quarter of the resistance, which also quarters the share of the current noise.
:::

::: answer exr:nse-two-rc
(a) See the solution. (b) $f_3 = 0.644f_\mathrm{c}$. (c) $B_\mathrm{n}/f_3 = 1.22$, against 1.57 for one stage.
:::

::: solution exr:nse-two-rc
(a) The top of $|H|^2$ is 1 at $f = 0$. With $x = f/f_\mathrm{c}$, @eq:nse-bandwidth gives $B_\mathrm{n} = f_\mathrm{c}\int_0^\infty \mathrm{d}x/(1 + x^2)^2 = (\pi/4)f_\mathrm{c} = 0.785f_\mathrm{c}$.

(b) $(1 + x^2)^2 = 2$ gives $x^2 = \sqrt{2} - 1$, so $f_3 = f_\mathrm{c}\sqrt{\sqrt{2} - 1} = 0.644f_\mathrm{c}$.

(c) $B_\mathrm{n}/f_3 = 0.785/0.644 = 1.22$. One stage has $f_3 = f_\mathrm{c}$ and $B_\mathrm{n}/f_3 = \pi/2 = 1.57$. The pair falls faster above its corner, so less of its tail passes noise. A filter with steeper sides has a noise bandwidth closer to its corner.
:::

::: answer exr:nse-welch-time
(a) 2500 segments, $\qty{250}{s}$. (b) $\qty{2500}{s}$. (c) See the solution.
:::

::: solution exr:nse-welch-time
(a) $1/\sqrt{M} = 0.02$ gives $M = 2500$. With segments of $\qty{0.1}{s}$ the record lasts $\qty{250}{s}$, about four minutes.

(b) Bins of $\qty{1}{Hz}$ need segments of $\qty{1}{s}$. The same 2500 segments then last $\qty{2500}{s}$, about 42 minutes.

(c) A segment of length $1/\delta f$ gives bins of width $\delta f$. A record of length $T$ holds $M = T\,\delta f$ of them, and the scatter is $1/\sqrt{M} = 1/\sqrt{T\,\delta f}$. A bin ten times narrower needs a record ten times longer for the same scatter.
:::

::: answer exr:nse-snr-band
(a) 1, or $\qty{0}{dB}$. (b) $\qty{200}{Hz}$.
:::

::: solution exr:nse-snr-band
(a) The sine has $\qty{10}{\mu V}/\sqrt{2} = \qty{7.07}{\mu V}$ rms. The noise in $\qty{20}{kHz}$ is $\qty{50}{nV/\sqrt{Hz}} \times 141 = \qty{7.07}{\mu V}$. The ratio of the mean squares is 1, or $\qty{0}{dB}$.

(b) A ratio of 100 needs a noise ten times smaller, $\qty{0.707}{\mu V}$. That is $\qty{50}{nV/\sqrt{Hz}} \times \sqrt{\Delta f}$ for $\Delta f = (0.707/0.050)^2 = \qty{200}{Hz}$, a band a hundred times narrower.
:::

::: answer exr:nse-ice
(a) $\qty{40.2}{nV/\sqrt{Hz}}$ and $\qty{5.69}{\mu V}$; $\qty{38.8}{nV/\sqrt{Hz}}$ and $\qty{5.49}{\mu V}$. (b) 6.8 %. (c) 0.7 %; yes.
:::

::: solution exr:nse-ice
(a) At $\qty{293.15}{K}$, $S_V = 4k_\mathrm{B}TR = \qty{1.62e-15}{V^2/Hz}$, with the root $\qty{40.2}{nV/\sqrt{Hz}}$. In $\qty{20}{kHz}$ it gives $\qty{5.69}{\mu V}$. At $\qty{273.15}{K}$ the root is $\qty{38.8}{nV/\sqrt{Hz}}$, and the noise $\qty{5.49}{\mu V}$.

(b) The mean square goes with $T$, so it falls by the ratio $273.15/293.15 = 0.932$, a fall of 6.8 %.

(c) The bins of one spectrum scatter independently, so the mean of 1000 bins scatters by $22\,\%/\sqrt{1000} = 0.7\,\%$. The fall of 6.8 % is ten times larger, and two such spectra show it.
:::

::: answer exr:nse-divider
(a) $\qty{1.16}{nV/\sqrt{Hz}}$ from $R_1$ and $\qty{3.66}{nV/\sqrt{Hz}}$ from $R_2$. (b) See the solution. (c) $\qty{3.84}{nV/\sqrt{Hz}}$, mostly from $R_2$.
:::

::: solution exr:nse-divider
(a) The source of $R_1$, $\qty{12.7}{nV/\sqrt{Hz}}$, reaches the output through the divider with the factor $R_2/(R_1 + R_2) = 1/11$, which gives $\qty{1.16}{nV/\sqrt{Hz}}$. The source of $R_2$, $\qty{4.02}{nV/\sqrt{Hz}}$, comes with the factor $R_1/(R_1 + R_2) = 10/11$, which gives $\qty{3.66}{nV/\sqrt{Hz}}$.

(b) The mean squares add:
$$ \frac{4k_\mathrm{B}T\,R_1R_2^2 + 4k_\mathrm{B}T\,R_2R_1^2}{(R_1 + R_2)^2} = \frac{4k_\mathrm{B}T\,R_1R_2(R_2 + R_1)}{(R_1 + R_2)^2} = 4k_\mathrm{B}T\,\frac{R_1R_2}{R_1 + R_2} . $$

(c) $\sqrt{1.16^2 + 3.66^2} = \qty{3.84}{nV/\sqrt{Hz}}$, the noise of $\qty{909}{Ω}$. Most comes from $R_2$, since the divider shrinks the noise of $R_1$ eleven times. Only the resistance seen from the output counts.
:::

::: answer exr:nse-receiver
(a) $\qty{4.0e-17}{W}$ or $\qty{-134}{dBm}$; $\qty{8.0e-14}{W}$ or $\qty{-101}{dBm}$. (b) $\qty{89}{nV}$. (c) $\qty{45}{nV}$ and $\qty{4.0e-17}{W}$, the power of (a).
:::

::: solution exr:nse-receiver
(a) $k_\mathrm{B}T = \qty{4.0e-21}{J}$ at $\qty{290}{K}$. In $\qty{10}{kHz}$ the power is $\qty{4.0e-17}{W}$, which is $10\log_{10}(\qty{4.0e-17}{W}/\qty{1}{mW}) = \qty{-134}{dBm}$. In $\qty{20}{MHz}$ it is $\qty{8.0e-14}{W}$, or $\qty{-101}{dBm}$. A signal must exceed this floor to be received.

(b) $\sqrt{4k_\mathrm{B}TR\,\Delta f} = \sqrt{4 \times \qty{4.0e-21}{J} \times \qty{50}{Ω} \times \qty{10}{kHz}} = \qty{89}{nV}$.

(c) The source and the load form a divider of one half, so the load gets $\qty{45}{nV}$. Its power is $(\qty{45}{nV})^2/\qty{50}{Ω} = \qty{4.0e-17}{W}$, the power $k_\mathrm{B}T\,\Delta f$ of (a). A matched load takes the most power a source can give.
:::

::: answer exr:nse-ktc-adc
(a) $\qty{32}{\mu V}$. (b) A step is $\qty{30.5}{\mu V}$. (c) $\qty{70}{pF}$. (d) $\qty{0.28}{\mu F}$.
:::

::: solution exr:nse-ktc-adc
(a) $k_\mathrm{B}T = \qty{4.05e-21}{J}$, so $\sqrt{k_\mathrm{B}T/C} = \sqrt{\qty{4.05e-21}{J}/\qty{4}{pF}} = \qty{32}{\mu V}$.

(b) A step is $\qty{2}{V}/65\,536 = \qty{30.5}{\mu V}$, about the same as the noise.

(c) A quarter step is $\qty{7.6}{\mu V}$, so $C = k_\mathrm{B}T/(\qty{7.6}{\mu V})^2 = \qty{70}{pF}$.

(d) A step of 24 bits is $\qty{2}{V}/2^{24} = \qty{0.12}{\mu V}$, and $C = k_\mathrm{B}T/(\qty{0.12}{\mu V})^2 = \qty{0.28}{\mu F}$. A capacitor on a chip holds some picofarads, thousands of times less. The last bits of such a converter hold noise, whatever their number. A converter of 24 bits averages many samples for each number instead.
:::

::: answer exr:nse-average-band
(a) and (b) See the solution. (c) At $f = 1/\tau$, $2/\tau$, $3/\tau$ and so on.
:::

::: hint exr:nse-average-band
For (a), integrate the cosine and write the difference of two sines as a product. For (b), the top of the power gain is 1 at $f = 0$; set $x = \pi f\tau$.
:::

::: solution exr:nse-average-band
(a) The average is
$$ \frac{1}{\tau}\int_t^{t + \tau}\cos 2\pi ft'\,\mathrm{d}t' = \frac{\sin 2\pi f(t + \tau) - \sin 2\pi ft}{2\pi f\tau} = \frac{\sin \pi f\tau}{\pi f\tau}\cos 2\pi f\left(t + \frac{\tau}{2}\right) . $$
It is a sine of the same frequency, of size $\lvert\sin(\pi f\tau)/(\pi f\tau)\rvert$.

(b) The power gain is $(\sin x/x)^2$ with $x = \pi f\tau$, and its top is 1 at $f = 0$. With $\mathrm{d}f = \mathrm{d}x/(\pi\tau)$,
$$ B_\mathrm{n} = \frac{1}{\pi\tau}\int_0^\infty \left(\frac{\sin x}{x}\right)^2\mathrm{d}x = \frac{1}{\pi\tau}\cdot\frac{\pi}{2} = \frac{1}{2\tau} . $$
An average over $\qty{1}{ms}$ has a noise bandwidth of $\qty{500}{Hz}$.

(c) Where $\sin \pi f\tau = 0$ and $f \neq 0$: $f = 1/\tau$, $2/\tau$ and so on. A whole number of periods fits in the window, and the positive and negative halves cancel.
:::

::: answer exr:nse-photons
(a) $3.3 \times 10^9$ photons and $2.5 \times 10^9$ electrons each second. (b) $2.5 \times 10^6$, scattering by 1580, a share of $6.3 \times 10^{-4}$. (c) $\qty{0.25}{pA}$, a share of $6.3 \times 10^{-4}$.
:::

::: solution exr:nse-photons
(a) A photon of $\qty{650}{nm}$ carries $hc/\lambda = \qty{3.06e-19}{J}$, so $\qty{1.0}{nW}$ is $3.3 \times 10^9$ photons each second. The current is $\qty{0.40}{nA}$, and $I/e = 2.5 \times 10^9$ electrons cross each second. About three photons in four free an electron.

(b) In $\qty{1}{ms}$, $N = 2.5 \times 10^6$. By Poisson statistics it scatters by $\sqrt{N} = 1580$, a share of $1/\sqrt{N} = 6.3 \times 10^{-4}$.

(c) $\sqrt{2eI\,\Delta f} = \sqrt{2 \times \qty{1.602e-19}{C} \times \qty{0.40}{nA} \times \qty{500}{Hz}} = \qty{0.25}{pA}$. As a share of $\qty{0.40}{nA}$ that is $6.3 \times 10^{-4}$, the same as the count of (b). The formula and the count are the same statement.
:::

::: answer exr:nse-shot-tia
(a) The shot noise, by a ratio of 40 in mean square. (b) $\qty{5.1}{nA}$.
:::

::: solution exr:nse-shot-tia
(a) The current is $\qty{2.0}{V}/\qty{1.0}{MΩ} = \qty{2.0}{\mu A}$. The ratio of the mean squares is $2eI/(4k_\mathrm{B}T/R) = IR/(2k_\mathrm{B}T/e) = \qty{2.0}{V}/\qty{50.5}{mV} = 40$, or 6.3 in rms. The shot noise rules, as it does whenever the output exceeds $\qty{50}{mV}$.

(b) The crossing is where $IR = \qty{50.5}{mV}$: $I = \qty{50.5}{mV}/\qty{10}{MΩ} = \qty{5.1}{nA}$. Below that the resistor takes over.
:::

::: answer exr:nse-flicker-band
(a) $\qty{16}{nV}$ and $\qty{152}{nV}$; the sum is $\qty{153}{nV}$. (b) About $\qty{0.9}{\mu V}$. (c) $\qty{215}{nV}$, 41 % more.
:::

::: solution exr:nse-flicker-band
(a) The white part is $\qty{5.0}{nV/\sqrt{Hz}} \times \sqrt{\qty{9.9}{Hz}} = \qty{16}{nV}$. The $1/f$ part is $\sqrt{S_\mathrm{w}f_\mathrm{c}\ln(f_2/f_1)} = \qty{5.0}{nV/\sqrt{Hz}} \times \sqrt{\qty{200}{Hz} \times \ln 100} = \qty{152}{nV}$. In quadrature the sum is $\qty{153}{nV}$, almost all of it $1/f$ noise.

(b) A trace is about $6\sigma$ tall, so $6 \times \qty{153}{nV} = \qty{0.9}{\mu V}$ from top to bottom.

(c) The $1/f$ part now has $\ln 10^4$ in place of $\ln 100$, twice as much mean square, and gives $\qty{215}{nV}$. The white part hardly changes. The sum is $\qty{215}{nV}$: a record a hundred times longer is 41 % noisier.
:::

::: answer exr:nse-hum-loop
(a) $\qty{1.57}{\mu V}$ in peak, $\qty{1.11}{\mu V}$ rms. (b) $\qty{0.016}{\mu V}$ in peak. (c) $\qty{7.2}{mV}$; no.
:::

::: solution exr:nse-hum-loop
(a) The loop has $A = \qty{100}{cm^2} = \qty{0.01}{m^2}$. The emf has the peak $2\pi fBA = 2\pi \times \qty{50}{Hz} \times \qty{0.5}{\mu T} \times \qty{0.01}{m^2} = \qty{1.57}{\mu V}$, or $\qty{1.11}{\mu V}$ rms. The resistor gives $\qty{1.80}{\mu V}$ over all of $\qty{20}{kHz}$. The hum sits in one line, though, 87 times the noise of a bin of $\qty{1}{Hz}$.

(b) The emf goes with the area: $\qty{1}{cm^2}$ is a hundredth, so $\qty{0.016}{\mu V}$ in peak.

(c) The current is $2\pi fCV = 2\pi \times \qty{50}{Hz} \times \qty{0.1}{pF} \times \qty{230}{V} = \qty{7.2}{nA}$, and into $\qty{1}{MΩ}$ it gives $\qty{7.2}{mV}$. Twisting does not help, since this path needs no loop. A shield or a lower impedance does.
:::

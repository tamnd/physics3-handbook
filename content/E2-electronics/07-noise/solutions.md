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
3. The noise bandwidth is $(\pi/2) \times \qty{1}{kHz} = \qty{1.57}{kHz}$, so the noise is $\qty{20}{nV/Hz^{1/2}} \times \sqrt{\qty{1571}{Hz}} = \qty{0.79}{\mu V}$.
:::

::: answer chk:nse-johnson
1. $\sqrt{\qty{1.62e-20}{J} \times \qty{4700}{Ω}} = \qty{8.7}{nV/Hz^{1/2}}$, and in $\qty{20}{kHz}$ it gives $\qty{1.23}{\mu V}$.
2. The pair is $\qty{50}{kΩ}$, and $\sqrt{4k_\mathrm{B}T/R} = \qty{0.57}{pA/Hz^{1/2}}$.
3. $\sqrt{k_\mathrm{B}T/C} = \sqrt{\qty{4.05e-21}{J}/\qty{1}{pF}} = \qty{64}{\mu V}$.
:::

::: answer chk:nse-shot
1. $\sqrt{2e \times \qty{10}{nA} \times \qty{1}{kHz}} = \qty{1.8}{pA}$, a share of 0.018 % of the current.
2. Above $2k_\mathrm{B}T/(eR) = \qty{50.5}{mV}/\qty{100}{kΩ} = \qty{0.51}{\mu A}$.
3. The mean square doubles, so the rms noise grows by $\sqrt{2} = 1.41$.
:::

::: answer chk:nse-flicker
1. By @eq:nse-flicker, $\qty{10}{nV/Hz^{1/2}} \times \sqrt{11} = \qty{33}{nV/Hz^{1/2}}$ at $\qty{1}{Hz}$, and $\qty{10}{nV/Hz^{1/2}} \times \sqrt{1.01} = \qty{10.05}{nV/Hz^{1/2}}$ at $\qty{1}{kHz}$.
2. It stays the same. A mean over a time $T$ cuts what changes faster than about $1/T$, and the comparison of neighbouring means cuts what changes far more slowly. That band has a fixed ratio of edges, so it holds the same share of $1/f$ noise for $\qty{10}{s}$ and for $\qty{100}{s}$. What grows is the spread of the values within the longer record.
3. Hum. A noise in each bin would fall to half its mean square, and its root to $1/\sqrt{2}$.
:::


## Exercises

::: answer exr:nse-budget
(a) 12.7, 8.0 and $\qty{10.0}{nV/Hz^{1/2}}$; the sum is $\qty{18.1}{nV/Hz^{1/2}}$. (b) $\qty{2.55}{\mu V}$. (c) The resistor: $\qty{14.3}{nV/Hz^{1/2}}$.
:::

::: solution exr:nse-budget
(a) The resistor gives $\sqrt{\qty{1.62e-20}{J} \times \qty{10}{kΩ}} = \qty{12.7}{nV/Hz^{1/2}}$. The current noise gives $\qty{1.0}{pA/Hz^{1/2}} \times \qty{10}{kΩ} = \qty{10.0}{nV/Hz^{1/2}}$. The three are independent, so their densities add: $12.7^2 + 8.0^2 + 10.0^2 = 326$, and the root is $\qty{18.1}{nV/Hz^{1/2}}$.

(b) $\qty{18.1}{nV/Hz^{1/2}} \times \sqrt{\qty{20000}{Hz}} = \qty{2.55}{\mu V}$.

(c) Halving the largest source helps most. With the resistor noise halved, the sum is $\qty{14.3}{nV/Hz^{1/2}}$. Halving the current noise gives 15.8, and halving the voltage noise 16.7. Halving the resistor noise needs a source of a quarter of the resistance, which also quarters the share of the current noise.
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

(c) A segment of length $1/\delta f$ gives bins of width $\delta f$. A record of length $T$ holds $M = T\,\delta f$ of them, and the scatter is $1/\sqrt{M} = 1/\sqrt{T\,\delta f}$. A bin a tenth as wide needs a record ten times longer for the same scatter.
:::

::: answer exr:nse-snr-band
(a) 1, or 0 dB. (b) $\qty{200}{Hz}$.
:::

::: solution exr:nse-snr-band
(a) The sine has $\qty{10}{\mu V}/\sqrt{2} = \qty{7.07}{\mu V}$ rms. The noise in $\qty{20}{kHz}$ is $\qty{50}{nV/Hz^{1/2}} \times 141 = \qty{7.07}{\mu V}$. The ratio of the mean squares is 1, or 0 dB.

(b) A ratio of 100 needs a noise a tenth as large, $\qty{0.707}{\mu V}$. That is $\qty{50}{nV/Hz^{1/2}} \times \sqrt{\Delta f}$ for $\Delta f = (0.707/0.050)^2 = \qty{200}{Hz}$, a band a hundredth as wide.
:::

::: answer exr:nse-ice
(a) $\qty{40.2}{nV/Hz^{1/2}}$ and $\qty{5.69}{\mu V}$; $\qty{38.8}{nV/Hz^{1/2}}$ and $\qty{5.49}{\mu V}$. (b) 6.8 %. (c) 0.7 %; yes.
:::

::: solution exr:nse-ice
(a) At $\qty{293.15}{K}$, $S_V = 4k_\mathrm{B}TR = \qty{1.62e-15}{V^2/Hz}$, with the root $\qty{40.2}{nV/Hz^{1/2}}$. In $\qty{20}{kHz}$ it gives $\qty{5.69}{\mu V}$. At $\qty{273.15}{K}$ the root is $\qty{38.8}{nV/Hz^{1/2}}$, and the noise $\qty{5.49}{\mu V}$.

(b) The mean square goes with $T$, so it falls by the ratio $273.15/293.15 = 0.932$, a fall of 6.8 %.

(c) The bins of one spectrum scatter independently, so the mean of 1000 bins scatters by $22\,\%/\sqrt{1000} = 0.7\,\%$. The fall of 6.8 % is ten times larger, and two such spectra show it.
:::

::: answer exr:nse-divider
(a) $\qty{1.16}{nV/Hz^{1/2}}$ from $R_1$ and $\qty{3.66}{nV/Hz^{1/2}}$ from $R_2$. (b) See the solution. (c) $\qty{3.84}{nV/Hz^{1/2}}$, mostly from $R_2$.
:::

::: solution exr:nse-divider
(a) The source of $R_1$, $\qty{12.7}{nV/Hz^{1/2}}$, reaches the output through the divider with the factor $R_2/(R_1 + R_2) = 1/11$, which gives $\qty{1.16}{nV/Hz^{1/2}}$. The source of $R_2$, $\qty{4.02}{nV/Hz^{1/2}}$, comes with the factor $R_1/(R_1 + R_2) = 10/11$, which gives $\qty{3.66}{nV/Hz^{1/2}}$.

(b) The mean squares add:
$$ \frac{4k_\mathrm{B}T\,R_1R_2^2 + 4k_\mathrm{B}T\,R_2R_1^2}{(R_1 + R_2)^2} = \frac{4k_\mathrm{B}T\,R_1R_2(R_2 + R_1)}{(R_1 + R_2)^2} = 4k_\mathrm{B}T\,\frac{R_1R_2}{R_1 + R_2} . $$

(c) $\sqrt{1.16^2 + 3.66^2} = \qty{3.84}{nV/Hz^{1/2}}$, the noise of $\qty{909}{Ω}$. Most comes from $R_2$, since the divider shrinks the noise of $R_1$ to 1/11. Only the resistance seen from the output counts.
:::

::: answer exr:nse-receiver
(a) $\qty{4.0e-17}{W}$ or $-134$ dBm; $\qty{8.0e-14}{W}$ or $-101$ dBm. (b) $\qty{89}{nV}$. (c) $\qty{45}{nV}$ and $\qty{4.0e-17}{W}$, the power of (a).
:::

::: solution exr:nse-receiver
(a) $k_\mathrm{B}T = \qty{4.0e-21}{J}$ at $\qty{290}{K}$. In $\qty{10}{kHz}$ the power is $\qty{4.0e-17}{W}$, which is $10\log_{10}(\qty{4.0e-17}{W}/\qty{1}{mW}) = -134$ dBm. In $\qty{20}{MHz}$ it is $\qty{8.0e-14}{W}$, or $-101$ dBm. A signal must exceed this floor to be received.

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

(d) A step of 24 bits is $\qty{2}{V}/2^{24} = \qty{0.12}{\mu V}$, and $C = k_\mathrm{B}T/(\qty{0.12}{\mu V})^2 = \qty{0.28}{\mu F}$. A capacitor on a chip holds some picofarads, about a hundred-thousandth of that. The last bits of such a converter hold noise, whatever their number. A converter of 24 bits averages many samples for each number instead.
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
(a) The white part is $\qty{5.0}{nV/Hz^{1/2}} \times \sqrt{\qty{9.9}{Hz}} = \qty{16}{nV}$. The $1/f$ part is $\sqrt{S_\mathrm{w}f_\mathrm{c}\ln(f_2/f_1)} = \qty{5.0}{nV/Hz^{1/2}} \times \sqrt{\qty{200}{Hz} \times \ln 100} = \qty{152}{nV}$. In quadrature the sum is $\qty{153}{nV}$, almost all of it $1/f$ noise.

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

::: answer exr:nse-feedback-noise
(a), (b) and (c) See the solution. (d) $\qty{8.0}{nV/Hz^{1/2}}$ from the chip, $\qty{4.0}{nV/Hz^{1/2}}$ from the resistors, $\qty{3.0}{pV/Hz^{1/2}}$ from the current noise; $\qty{8.9}{nV/Hz^{1/2}}$ in all.
:::

::: solution exr:nse-feedback-noise
(a) With the input grounded, the feedback holds the inverting input at 0 V. Both ends of $R_\mathrm{g}$ then sit at 0 V, so no current flows in it. No current flows in $R_\mathrm{f}$ either, since the input takes none. A source in series with $R_\mathrm{f}$ then appears whole at the output: the gain is 1.

(b) The source $e_\mathrm{g}$ in series with $R_\mathrm{g}$ drives a current $e_\mathrm{g}/R_\mathrm{g}$ through it. That current goes on through $R_\mathrm{f}$, and the output moves by $e_\mathrm{g}R_\mathrm{f}/R_\mathrm{g}$.

(c) At the input the two become $e_\mathrm{f}/G = e_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$ and $e_\mathrm{g}R_\mathrm{f}/(R_\mathrm{g}G) = e_\mathrm{g}R_\mathrm{f}/(R_\mathrm{f} + R_\mathrm{g})$. With $e_\mathrm{f}^2 = 4k_\mathrm{B}TR_\mathrm{f}$ and $e_\mathrm{g}^2 = 4k_\mathrm{B}TR_\mathrm{g}$ in each hertz, the mean squares add to
$$ 4k_\mathrm{B}T\,\frac{R_\mathrm{f}R_\mathrm{g}^2 + R_\mathrm{g}R_\mathrm{f}^2}{(R_\mathrm{f} + R_\mathrm{g})^2} = 4k_\mathrm{B}T\,\frac{R_\mathrm{f}R_\mathrm{g}}{R_\mathrm{f} + R_\mathrm{g}} , $$
the Johnson noise of the two in parallel.

(d) The current $i_\mathrm{n}$ cannot flow in $R_\mathrm{g}$, which has 0 V across it, so it flows in $R_\mathrm{f}$. The output moves by $i_\mathrm{n}R_\mathrm{f}$, and at the input that is $i_\mathrm{n}R_\mathrm{f}/G = i_\mathrm{n}R_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$. For the stage, $R_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g}) = \qty{990}{Ω}$. The resistors give $\sqrt{\qty{1.62e-20}{J} \times \qty{990}{Ω}} = \qty{4.0}{nV/Hz^{1/2}}$, and the current noise $\qty{3}{fA/Hz^{1/2}} \times \qty{990}{Ω} = \qty{3.0}{pV/Hz^{1/2}}$, far too small to count. With the $\qty{8.0}{nV/Hz^{1/2}}$ of the chip, $\sqrt{64 + 16} = \qty{8.9}{nV/Hz^{1/2}}$.
:::

::: answer exr:nse-ropt-chip
(a) $\qty{667}{Ω}$; $F_\mathrm{min} = 1.19$, or 0.75 dB. (b) 1.27 dB at $\qty{200}{Ω}$, 2.34 dB at $\qty{5}{kΩ}$. (c) 5.5 dB better.
:::

::: solution exr:nse-ropt-chip
(a) By @eq:nse-ropt, $R_\mathrm{opt} = \qty{1.0}{nV/Hz^{1/2}}/\qty{1.5}{pA/Hz^{1/2}} = \qty{667}{Ω}$. With $2k_\mathrm{B}T_0 = \qty{8.01e-21}{J}$, $F_\mathrm{min} = 1 + \qty{1.5e-21}{W/Hz}/\qty{8.01e-21}{J} = 1.19$, and $10\log_{10}1.19 = 0.75$ dB.

(b) At $\qty{200}{Ω}$, $4k_\mathrm{B}T_0R_\mathrm{s} = \qty{3.20}{nV^2/Hz}$. The chip gives $1.0^2 + 0.30^2 = 1.09$ in the same units, so $F = 1 + 1.09/3.20 = 1.34$, or 1.27 dB. At $\qty{5}{kΩ}$, the source gives $\qty{80.1}{nV^2/Hz}$, and the chip $1.0 + 7.5^2 = 57.3$. So $F = 1.72$, or 2.34 dB.

(c) The NE5534A has a voltage noise of $\qty{3.5}{nV/Hz^{1/2}}$, far above the $\qty{1.8}{nV/Hz^{1/2}}$ of the source. The new chip, with $\qty{1.0}{nV/Hz^{1/2}}$, is 5.5 dB better there. It pays for that in current noise, and at $\qty{5}{kΩ}$ it is the worse of the two: the NE5534A has 0.80 dB there.
:::

::: answer exr:nse-microphone
(a) $\qty{8.20}{nV/Hz^{1/2}}$ and $\qty{1.16}{\mu V}$ for the OPA2134; $\qty{3.94}{nV/Hz^{1/2}}$ and $\qty{0.56}{\mu V}$ for the NE5534A. (b) 13.2 dB and 6.8 dB. (c) $n = 6.6$; 0.70 dB.
:::

::: solution exr:nse-microphone
(a) The source gives $\qty{1.62e-20}{J} \times \qty{200}{Ω} = \qty{3.24}{nV^2/Hz}$, or $\qty{1.80}{nV/Hz^{1/2}}$. For the OPA2134, $64 + 3.24 = 67.2$, whose root is $\qty{8.20}{nV/Hz^{1/2}}$; its current noise gives less than a picovolt. In $\qty{20}{kHz}$ that is $\qty{8.20}{nV/Hz^{1/2}} \times 141 = \qty{1.16}{\mu V}$. For the NE5534A, $i_\mathrm{n}R_\mathrm{s} = \qty{0.08}{nV/Hz^{1/2}}$, and $12.25 + 0.01 + 3.24 = 15.5$ gives $\qty{3.94}{nV/Hz^{1/2}}$ and $\qty{0.56}{\mu V}$.

(b) At $T_0$ the source gives $\qty{3.20}{nV^2/Hz}$. So $F = 1 + 64/3.20 = 21.0$ for the OPA2134, or 13.2 dB. For the NE5534A, $F = 1 + 12.26/3.20 = 4.83$, or 6.8 dB.

(c) The best source is $R_\mathrm{opt} = \qty{8.75}{kΩ}$, so $n^2 = 8750/200 = 43.75$ and $n = 6.6$. The transformer raises the signal and the Johnson noise of the source by the same factor, so the signal-to-noise ratio of the source stays the same. But the amplifier now sees its best source, and @eq:nse-ropt gives $F_\mathrm{min} = 1.175$, or 0.70 dB. A real transformer adds some loss and some noise of its own.
:::

::: answer exr:nse-friis
(a) 1.18 dB. (b) 8.0 dB. (c) 2.53 dB.
:::

::: solution exr:nse-friis
(a) In ratios, $F_1 = 10^{0.1} = 1.259$, $G_1 = 100$ and $F_2 = 10^{0.8} = 6.31$. So $F = 1.259 + 5.31/100 = 1.312$, or 1.18 dB.

(b) Now $F = 6.31 + 0.259/100 = 6.31$, or 8.0 dB. The quiet stage comes too late to help.

(c) $F = 1.259 + 5.31/10 = 1.79$, or 2.53 dB. The first stage sets the noise of the chain only if it is quiet and its gain is large. With 20 dB, the receiver adds 0.18 dB; with 10 dB, it adds 1.5 dB.
:::

::: answer exr:nse-record-length
(a) $\qty{242}{s}$, about 4 minutes. (b) 0.70 %; $\qty{180}{s}$. (c) See the solution.
:::

::: solution exr:nse-record-length
(a) A record of length $T$ has $T/\qty{1}{s}$ segments. The band mean scatters by $1/\sqrt{(T/\qty{1}{s}) \times 1032}$. Setting that to 0.0020 gives $T/\qty{1}{s} = 1/(0.0020^2 \times 1032) = 242$.

(b) $12.9\,\%/\sqrt{344} = 0.70$ %. The band has a third of the bins, so the record must be three times as long, $\qty{180}{s}$.

(c) Below about $\qty{100}{Hz}$ the $1/f$ noise of the chip raises the floor, and the lines of hum stand close together. Above some kilohertz the capacitance at the input cuts the noise of the large resistors: for $\qty{1}{MΩ}$ it falls to half near $\qty{9.4}{kHz}$. A wider band would need a correction for each. The whole band, some 20 000 bins, would cut the scatter of a record to about a quarter, near 0.1 %. But that gain would be of no use: the calibration already gives 3.5 % on $k_\mathrm{B}$, far above the 0.40 % of a record.
:::

::: answer exr:nse-capacitance
(a) $f_\mathrm{c} = \qty{10.6}{kHz}$; the mean is 0.990. (b) $f_\mathrm{c} = \qty{1.06}{kHz}$; the mean is 0.552. (c) About 0.4 % for $\qty{1}{MΩ}$; from 15 % low to 17 % high for $\qty{10}{MΩ}$.
:::

::: solution exr:nse-capacitance
(a) The mean is $\int_{f_1}^{f_2}\mathrm{d}f/(1 + f^2/f_\mathrm{c}^2)$ divided by $f_2 - f_1$. With $x = f/f_\mathrm{c}$ the integral is $f_\mathrm{c}\int\mathrm{d}x/(1 + x^2) = f_\mathrm{c}\arctan x$ between its limits. For $\qty{1}{MΩ}$ and $\qty{15}{pF}$, $f_\mathrm{c} = 1/(2\pi RC) = \qty{10.6}{kHz}$. Then $\arctan 0.1508 - \arctan 0.0377 = 0.1120$, and the mean is $0.1120 \times 10\,610/1200 = 0.990$.

(b) Now $f_\mathrm{c} = \qty{1.06}{kHz}$, and the band lies across the corner. The mean is $(\arctan 1.508 - \arctan 0.377) \times 1061/1200 = 0.552$.

(c) Each value of $k_\mathrm{B}$ is the excess divided by the mean. For $\qty{1}{MΩ}$, $\qty{12}{pF}$ gives 0.994 and $\qty{18}{pF}$ gives 0.986, so $k_\mathrm{B}$ moves by about 0.4 % either way. For $\qty{10}{MΩ}$ the means are 0.647 and 0.472. So $k_\mathrm{B}$ would be 15 % low or 17 % high. A resistor of $\qty{10}{MΩ}$ would need the capacitance known far better than the lab can know it.
:::

::: answer exr:nse-hidden-errors
(a) $\qty{1.374e-23}{J/K}$, then 1.373 and 1.377 in the same unit. (b) 0.25 % below the exact value; yes.
:::

::: solution exr:nse-hidden-errors
(a) A meter that reads 0.6 % high makes $K$ 0.6 % too large. Each density goes as $K^2$, so it comes out 1.2 % high, and so does $k_\mathrm{B}$: $1.391/1.012 = 1.374$. The true temperature is $\qty{294.45}{K}$, and $k_\mathrm{B}$ is the slope divided by $4T$. That takes off 0.1 %, to 1.373. The capacitance of $\qty{17}{pF}$ raises the slope by 0.3 %, to 1.377, all in units of $10^{-23}\ \mathrm{J/K}$.

(b) The exact value is $\qty{1.3806e-23}{J/K}$, so 0.25 % remains. That is within the scatter of the slope. The largest of the three errors was the meter, as the error budget of the lab expected.
:::

::: answer exr:nse-shot-load
(a) See the solution. (b) $\qty{500}{\mu A}$, 1.8 times, $\qty{4.0}{MHz}$; $\qty{50}{\mu A}$, 18 times, $\qty{400}{kHz}$; $\qty{0.50}{\mu A}$, 1800 times, $\qty{4.0}{kHz}$. (c) See the solution.
:::

::: solution exr:nse-shot-load
(a) The shot noise adds $2eIR_\mathrm{L}^2 = 2eVR_\mathrm{L}$ to the density at the input, and the Johnson noise is $4k_\mathrm{B}TR_\mathrm{L}$. Their ratio is $eV/(2k_\mathrm{B}T)$, in which $R_\mathrm{L}$ does not appear. At $\qty{0.50}{V}$ it is 9.9.

(b) The shot noise is $2eVR_\mathrm{L}$, with $2eV = \qty{1.60e-19}{J}$. For $\qty{1}{kΩ}$ that is $\qty{160}{nV^2/Hz}$, 1.8 times the floor, at a current of $\qty{500}{\mu A}$. For $\qty{10}{kΩ}$ it is $\qty{1600}{nV^2/Hz}$, 18 times the floor, at $\qty{50}{\mu A}$. For $\qty{1}{MΩ}$ it is 1800 times the floor, at $\qty{0.50}{\mu A}$. The corner $1/(2\pi R_\mathrm{L} \times \qty{40}{pF})$ is $\qty{4.0}{MHz}$, $\qty{400}{kHz}$ and $\qty{4.0}{kHz}$.

(c) With $\qty{1}{kΩ}$ the shot noise stands less than twice above the floor, so the scatter of the floor enters the slope. The LED would also need to give ten times the light. With $\qty{1}{MΩ}$ the corner of $\qty{4.0}{kHz}$ lies close to the band: the mean of $|H|^2$ is 0.94, and a capacitance known to $\pm\qty{5}{pF}$ moves the slope by about 1.6 %. With $\qty{10}{kΩ}$ the shot noise is well above the floor, and the corner far above the band.
:::

::: answer exr:nse-ek-ratio
(a) See the solution. (b) $\qty{1.168e4}{K/V}$. (c) Both make it low: 0.5 % for the meter, 0.34 % for the thermometer.
:::

::: solution exr:nse-ek-ratio
(a) The card records $\bar{S}/K^2$, with $\bar{S} = S_0 + 4k_\mathrm{B}TR_\mathrm{L} + 2eR_\mathrm{L}V$. The slope against $V$ is $2eR_\mathrm{L}/K^2$, and the dark run less the floor is $4k_\mathrm{B}TR_\mathrm{L}/K^2$. In their ratio, $e/(2k_\mathrm{B}T)$, both $K^2$ and $R_\mathrm{L}$ cancel. The floor $S_0$ comes from a record with the same setting of the card.

(b) $e/k_\mathrm{B} = 2T \times (\mathrm{d}\bar{S}/\mathrm{d}V)/S_\mathrm{J} = 2 \times \qty{294.15}{K} \times \qty{3.247e-15}{V/Hz}/\qty{1.636e-16}{V^2/Hz} = \qty{1.168e4}{K/V}$.

(c) A meter that reads 0.5 % high stretches each $V$, so the slope against $V$ comes out 0.5 % low, and so does $e/k_\mathrm{B}$. A thermometer that reads $\qty{1}{K}$ low puts $T$ too low by $1/294$, so $e/k_\mathrm{B}$ comes out 0.34 % low.
:::

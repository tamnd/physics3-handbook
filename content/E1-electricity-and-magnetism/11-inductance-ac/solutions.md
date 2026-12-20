---
title: Solutions
---

## Check yourself

::: answer chk:lac-ready
1. The flux is $BA$, and only $B$ changes, so the emf has the size $A\,\mathrm{d}B/\mathrm{d}t = \qty{20e-4}{m^2} \times \qty{0.50}{T/s} = \qty{1.0e-3}{V}$, or $\qty{1.0}{mV}$.
2. $B = \mu_0NI/\ell = \const[4]{mu_0} \times 1000 \times \qty{2.0}{A}/\qty{0.50}{m} = \qty{5.0e-3}{T}$.
3. $RC = \qty{1.0e4}{\Omega} \times \qty{1.0e-4}{F} = \qty{1.0}{s}$. After one time constant the fraction $e^{-1} = 0.37$ of the charge is left.
4. $\dot{x} = -\omega x_0\sin(\omega t)$ and $\ddot{x} = -\omega^2x_0\cos(\omega t) = -\omega^2x$. At $t = 0$, $x = x_0$ and $\dot{x} = 0$.
:::

::: answer chk:lac-inductance
1. By @eq:lac-inductor-voltage the voltage is $\qty{25e-3}{H} \times \qty{40}{A/s} = \qty{1.0}{V}$. The current grows, so the end where it goes in is at the higher potential.
2. By @eq:lac-solenoid, $L$ grows as $N^2$, so by a factor of 4.
3. The field of the long solenoid is uniform over the small coil, so its flux through the small coil is a product. The field of the small coil spreads out and changes from point to point over the turns of the solenoid. By @sec:lac-energy the two are equal, so we compute the easy one.
:::

::: answer chk:lac-lr
1. $\tau = L/R = \qty{2.0e-3}{H}/\qty{100}{\Omega} = \qty{2.0e-5}{s}$, or $\qty{20}{\mu s}$.
2. $1 - e^{-t/\tau} = 0.95$ gives $t/\tau = \ln 20 = 3.0$.
3. The coil stores the energy $\tfrac12 LI^2$ in its field, and the current cannot stop until this energy has gone somewhere. A lamp has almost no inductance, so its current can stop at once with no energy left over.
:::

::: answer chk:lac-energy
1. $U = \tfrac12 LI^2 = \tfrac12 \times \qty{0.20}{H} \times (\qty{3.0}{A})^2 = \qty{0.90}{J}$.
2. The energy grows as $I^2$, so by a factor of 4.
3. $u_B = B^2/(2\mu_0) = (\qty{0.10}{T})^2/(2 \times \const[4]{mu_0}) = \qty{4.0e3}{J/m^3}$.
:::

::: answer chk:lac-lc
1. The energy of the capacitor is half of $q_0^2/(2C)$, so $q^2 = q_0^2/2$ and $q = q_0/\sqrt2 = 0.71\,q_0$.
2. All of it is in the magnetic field of the coil. The current is largest at that moment.
3. $R = 2\sqrt{L/C} = 2\sqrt{\qty{0.050}{H}/\qty{2.0e-6}{F}} = \qty{316}{\Omega}$.
:::

::: answer chk:lac-ac
1. The reactance of a coil is proportional to $\omega$, so it is $4 \times \qty{40}{\Omega} = \qty{160}{\Omega}$. The reactance of a capacitor is proportional to $1/\omega$, so it is $\qty{40}{\Omega}/4 = \qty{10}{\Omega}$.
2. Below resonance $1/(\omega C) > \omega L$, so $X < 0$ and $\varphi < 0$: the current leads the source.
3. The resonance frequency $1/\sqrt{LC}$ has no $R$ in it, so it stays the same. The bandwidth $R/L$ doubles, and the peak current $V_0/R$ falls to one half.
:::

::: answer chk:lac-power
1. $I_\mathrm{rms} = P/V_\mathrm{rms} = \qty{2000}{W}/\qty{230}{V} = \qty{8.7}{A}$, and the amplitude is $\sqrt{2}$ times as large, $\qty{12}{A}$.
2. The voltage of the coil is a quarter of a period ahead of the current, so $p = VI$ is positive for a quarter of a period and negative for the next. The coil stores energy in its field and then gives it back, and the mean of $p$ is zero.
3. $P = V_\mathrm{rms}I_\mathrm{rms}\cos\varphi = \qty{120}{V}\times\qty{2.0}{A}\times0.50 = \qty{120}{W}$. With $\cos\varphi = 0.50$, $\varphi = 60^\circ$, and the reactive power is $\qty{240}{V.A}\times\sin 60^\circ = \qty{210}{V.A}$.
:::

::: answer chk:lac-lab
1. The current of the primary sets both voltages: $V_1$ and $V_2$ are each proportional to it. Their ratio depends on the turns, the coupling and the parts of $Z_1$, not on the current.
2. Smaller. The field of a nail spreads out of its sides, so less of the flux of the primary reaches turns that sit beside it than turns wound over it. A smaller $k$ gives a smaller slope.
3. The voltage across the pair is the fraction $Z/(Z + R_\mathrm{f})$ of the voltage of the phone. If $R_\mathrm{f}$ were small compared with $|Z|$, the fraction would be near 1 at every frequency, and there would be no peak to see. With $\qty{10}{\mu F}$ at $\qty{200}{Hz}$, $|Z|$ is about $\qty{6}{\Omega}$, so $\qty{1.0}{k\Omega}$ is large.
:::

## Problems

::: answer exr:lac-coil-design
(a) 368 turns. (b) 387 turns.
:::

::: solution exr:lac-coil-design
(a) The area of a turn is $A = \pi d^2/4 = \qty{7.07e-4}{m^2}$. Solve @eq:lac-solenoid for $N$:
$$ N = \sqrt{\frac{L\ell}{\mu_0A}} = \sqrt{\frac{\qty{1.0e-3}{H} \times \qty{0.12}{m}}{\const[4]{mu_0} \times \qty{7.07e-4}{m^2}}} = 368 . $$
(b) The short coil has only 0.90 of the inductance of @eq:lac-solenoid. The inductance grows as $N^2$, so the number of turns must grow by $1/\sqrt{0.90}$, to 387. Wind about 390 turns, measure, and take off turns until the meter reads $\qty{1.0}{mH}$.
:::

::: answer exr:lac-coax
(a) $B = \mu_0I/(2\pi r)$ between the wire and the tube, and $B = 0$ outside the tube. (b) $\Phi_B = (\mu_0I\ell/2\pi)\ln(b/a)$. (c) $\qty{2.51e-7}{H/m}$, or $\qty{0.251}{\mu H/m}$.
:::

::: solution exr:lac-coax
(a) By symmetry the field lines are circles round the axis. A circle of radius $r$ between $a$ and $b$ encloses the current $I$ of the wire, so Ampère's law gives $2\pi rB = \mu_0I$ and $B = \mu_0I/(2\pi r)$. A circle outside the tube encloses $I$ and $-I$, so $B = 0$ there.

(b) Cut the strip into thin strips of width $\mathrm{d}r$ and length $\ell$. The field is at a right angle to each thin strip, so
$$ \Phi_B = \int_a^b \frac{\mu_0I}{2\pi r}\,\ell\,\mathrm{d}r = \frac{\mu_0I\ell}{2\pi}\ln\frac{b}{a} . $$
(c) The current goes along the wire and back along the tube, so the circuit is one loop, and the strip is the surface of the loop. By @eq:lac-inductance, $L/\ell = (\mu_0/2\pi)\ln(b/a)$. With $\mu_0/2\pi = \qty{2.0e-7}{H/m}$ and $\ln 3.5 = 1.253$, $L/\ell = \qty{2.51e-7}{H/m}$.
:::

::: answer exr:lac-series-coils
(a) See the solution. (b) $M = \qty{3.0}{mH}$ and $L_1 + L_2 = \qty{12.0}{mH}$.
:::

::: solution exr:lac-series-coils
(a) The emf of coil 1 has a part from its own current and a part from the current of coil 2: $-L_1\,\mathrm{d}I/\mathrm{d}t - M\,\mathrm{d}I/\mathrm{d}t$ when the fluxes add. Coil 2 has $-L_2\,\mathrm{d}I/\mathrm{d}t - M\,\mathrm{d}I/\mathrm{d}t$. The sum is $-(L_1 + L_2 + 2M)\,\mathrm{d}I/\mathrm{d}t$, the emf of one coil of $L_1 + L_2 + 2M$. When coil 2 is turned round, the flux of each coil through the other changes sign, and both $M$ terms change sign.

(b) $L_1 + L_2 + 2M = \qty{18.0}{mH}$ and $L_1 + L_2 - 2M = \qty{6.0}{mH}$. The difference is $4M = \qty{12.0}{mH}$, so $M = \qty{3.0}{mH}$. The mean is $L_1 + L_2 = \qty{12.0}{mH}$. This is a common way to measure $M$ with a meter that reads only $L$.
:::

::: answer exr:lac-toroid-ratio
(a) $\qty{15.25}{\mu H}$. (b) $\qty{15.24}{\mu H}$. (c) 0.08 %, when $b - a$ is much less than $a$.
:::

::: solution exr:lac-toroid-ratio
(a) $\ln(b/a) = \ln 1.1 = 0.0953$, and
$$ L = \frac{\mu_0N^2h}{2\pi}\ln\frac{b}{a} = \qty{2.0e-7}{H/m} \times 400^2 \times \qty{0.0050}{m} \times 0.0953 = \qty{1.525e-5}{H} . $$
(b) The cross-section is $A = h(b - a) = \qty{2.5e-5}{m^2}$ and the length is $2\pi r = \qty{0.330}{m}$, so $L = \mu_0N^2A/(2\pi r) = \qty{1.524e-5}{H}$.

(c) They differ by 0.08 %. For a thin ring, $\ln(b/a)$ is close to $(b - a)/r$, and the field is almost uniform over the cut. The simple formula is good when the width $b - a$ of the ring is small next to its radius.
:::

::: answer exr:lac-lr-basic
(a) $\qty{3.0}{ms}$. (b) $\qty{0.30}{A}$. (c) $\qty{0.26}{A}$. (d) $\qty{1.6}{V}$.
:::

::: solution exr:lac-lr-basic
(a) $\tau = L/R = \qty{0.12}{H}/\qty{40}{\Omega} = \qty{3.0e-3}{s}$.

(b) $I_\mathrm{f} = \mathcal{E}/R = \qty{12}{V}/\qty{40}{\Omega} = \qty{0.30}{A}$.

(c) $t/\tau = 2$, so by @eq:lac-lr-rise $I = \qty{0.30}{A} \times (1 - e^{-2}) = \qty{0.30}{A} \times 0.865 = \qty{0.26}{A}$.

(d) The resistance takes $IR = \qty{0.259}{A} \times \qty{40}{\Omega} = \qty{10.4}{V}$, so the inductance has $\qty{12}{V} - \qty{10.4}{V} = \qty{1.6}{V}$. Another way: $L\,\mathrm{d}I/\mathrm{d}t = \mathcal{E}e^{-t/\tau} = \qty{12}{V} \times e^{-2} = \qty{1.6}{V}$.
:::

::: answer exr:lac-lr-record
(a) Yes, within the scatter of the data. (b) $\tau = \qty{6.0}{ms}$. (c) $L = \qty{0.30}{H}$.
:::

::: solution exr:lac-lr-record
(a) By @eq:lac-lr-fall, $\ln(I/\mathrm{mA}) = \ln(I_0/\mathrm{mA}) - t/\tau$, a straight line in $t$. The values of $\ln(I/\mathrm{mA})$ go from 4.62 at $t = 0$ to 1.28 at $t = \qty{20}{ms}$, and they lie on a straight line within about 0.02.

(b) A fit of a straight line to the eleven points gives the slope $-0.1666$ per millisecond, so $\tau = \qty{6.0}{ms}$. Two points of the line give nearly the same: from $t = 0$ to $t = \qty{12}{ms}$, $\tau = \qty{12}{ms}/\ln(101.4/13.7) = \qty{6.0}{ms}$.

(c) $\tau = L/R$, so $L = R\tau = \qty{50}{\Omega} \times \qty{6.0e-3}{s} = \qty{0.30}{H}$.
:::

::: answer exr:lac-switch
(a) $\qty{0.225}{A}$ immediately after, $\qty{0.90}{A}$ a long time later. (b) $\qty{26.7}{ms}$. (c) $\qty{27}{V}$, with $\tau = \qty{6.7}{ms}$.
:::

::: solution exr:lac-switch
(a) Immediately after $S$ closes, the coil still has no current, so the battery current goes through $R_1$ and $R_2$ in series: $I = \qty{9.0}{V}/\qty{40}{\Omega} = \qty{0.225}{A}$. A long time later the current of the coil is steady, so the coil has no voltage and it shorts $R_2$: $I = \qty{9.0}{V}/\qty{10}{\Omega} = \qty{0.90}{A}$, and all of it goes through the coil.

(b) Seen from the coil, the rest of the circuit has the resistance $R_1R_2/(R_1 + R_2) = \qty{7.5}{\Omega}$, so $\tau = \qty{0.20}{H}/\qty{7.5}{\Omega} = \qty{26.7}{ms}$.

(c) When $S$ opens, the current of the coil, $\qty{0.90}{A}$, cannot jump. Its only path is round through $R_2$, so $R_2$ has $\qty{0.90}{A} \times \qty{30}{\Omega} = \qty{27}{V}$ across it, three times the battery voltage. The loop of $L$ and $R_2$ has $\tau = L/R_2 = \qty{6.7}{ms}$. The voltage can be larger than $\mathcal{E}$ because the coil now acts as the source: it keeps its current, whatever the resistance in its path.
:::

::: answer exr:lac-lamps-open
(a) The loop of the coil, lamp A, lamp B and the resistor. (b) $\qty{0.30}{A}$, in the direction opposite to its current before. (c) $\qty{0.25}{s}$. No: lamp B fades over a fraction of a second.
:::

::: solution exr:lac-lamps-open
(a) The open switch cuts off the battery. Branch A and branch B now form one closed loop.

(b) The current of the coil cannot jump, so it stays at $\qty{0.30}{A}$ for a moment. It goes round the loop and comes back through branch B. In branch B it flows in the direction opposite to the current that the battery drove, with the same size.

(c) The loop has $L = \qty{15}{H}$ and the resistance $\qty{30}{\Omega} + \qty{30}{\Omega} = \qty{60}{\Omega}$, so $\tau = L/R = \qty{0.25}{s}$. Lamp B does not go out at once. It glows as brightly as before for a moment and then fades over a time of the order of $\qty{0.25}{s}$. Henry saw the same effect as the spark when he broke his circuit [@henry1832].
:::

::: answer exr:lac-relay-spark
(a) About $\qty{2e3}{V}$. (b) $\tau = \qty{0.42}{ms}$, so the current dies away in a few milliseconds.
:::

::: hint exr:lac-relay-spark
(a) Use the method of @est:lac-spark: the energy $\tfrac12 LI^2$ of the coil goes into the capacitance, $\tfrac12 CV^2$. (b) With the diode, the current goes round through the diode and the coil, and the resistance of the loop is the resistance of the coil. Use @eq:lac-lr-fall.
:::

::: answer exr:lac-energy-compare
The capacitor: $\qty{0.13}{J}$ against $\qty{0.10}{J}$.
:::

::: solution exr:lac-energy-compare
The coil stores $\tfrac12 LI^2 = \tfrac12 \times \qty{0.20}{H} \times (\qty{1.0}{A})^2 = \qty{0.10}{J}$, by @eq:lac-inductor-energy. The capacitor stores $\tfrac12 CV^2 = \tfrac12 \times \qty{1.0e-4}{F} \times (\qty{50}{V})^2 = \qty{0.125}{J}$ (Chapter 5). The capacitor stores a little more.
:::

::: answer exr:lac-energy-coax
(a) $U = (\mu_0I^2\ell/4\pi)\ln(b/a)$. (b) $L/\ell = (\mu_0/2\pi)\ln(b/a)$, the same as in @exr:lac-coax. (c) $\qty{1.25e-5}{J/m}$.
:::

::: hint exr:lac-energy-coax
(a) Use the field of @exr:lac-coax. Cut the space between $a$ and $b$ into thin tubes of radius $r$, thickness $\mathrm{d}r$ and length $\ell$. Each has the volume $2\pi r\ell\,\mathrm{d}r$, and $u_B$ is the same over it. (c) $\mu_0/4\pi = \qty{1.0e-7}{H/m}$.
:::

::: answer exr:lac-m-bound
(a) $\qty{6.0}{mH}$. (b) $\qty{14}{mJ}$. (c) Yes, by $\qty{6.0}{mJ}$.
:::

::: solution exr:lac-m-bound
(a) By @eq:lac-m-bound, $M \le \sqrt{L_1L_2} = \sqrt{\qty{4.0}{mH} \times \qty{9.0}{mH}} = \qty{6.0}{mH}$.

(b) $\tfrac12 L_1I_1^2 = \qty{2.0}{mJ}$, $\tfrac12 L_2I_2^2 = \qty{18}{mJ}$, and $MI_1I_2 = \qty{3.0}{mH} \times \qty{1.0}{A} \times (\qty{-2.0}{A}) = \qty{-6.0}{mJ}$. The sum is $\qty{14}{mJ}$.

(c) Each coil with no current in the other stores $\tfrac12 LI^2$, and the two together give $\qty{20}{mJ}$. The currents have opposite signs, so the fields of the two coils point in opposite directions where they overlap. There the total field is weaker, and $u_B$ grows as $B^2$, so the total energy is less than the sum.
:::

::: answer exr:lac-lc-basic
(a) $\qty{15.9}{kHz}$. (b) $\qty{50}{mA}$. (c) $\qty{2.5}{\mu J}$.
:::

::: solution exr:lac-lc-basic
<!-- phb:allow U008 1.0e5 is an angular frequency in rad/s, not the standard atmosphere -->
(a) $LC = \qty{2.0e-3}{H} \times \qty{5.0e-8}{F} = \qty{1.0e-10}{s^2}$, so $\omega_0 = 1/\sqrt{LC} = \qty{1.0e5}{rad/s}$ and $f = \omega_0/2\pi = \qty{15.9}{kHz}$.

(b) The charge is $q_0 = CV = \qty{5.0e-7}{C}$, and the largest current is $q_0\omega_0 = \qty{5.0e-2}{A}$.

(c) $U = \tfrac12 CV^2 = \qty{2.5e-6}{J}$. Check with the coil: $\tfrac12 LI_\mathrm{max}^2 = \tfrac12 \times \qty{2.0e-3}{H} \times (\qty{0.050}{A})^2 = \qty{2.5e-6}{J}$.
:::

::: answer exr:lac-ring
(a) $\qty{446}{s^-1}$. (b) 14.1. (c) $\qty{13.5}{mH}$. (d) $\qty{12.0}{\Omega}$.
:::

::: solution exr:lac-ring
(a) The peaks are one period $T = \qty{0.50}{ms}$ apart, and the amplitude falls as $e^{-\gamma t}$. So $e^{-\gamma T} = 0.80$, and $\gamma = \ln(1.25)/T = 0.2231/\qty{5.0e-4}{s} = \qty{446}{s^-1}$.

(b) The angular frequency of the swing is $\omega_\mathrm{d} = 2\pi/T = \qty{1.257e4}{rad/s}$. Then $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \qty{1.257e4}{rad/s}$: the damping changes it by less than 0.1 %. $Q = \omega_0/(2\gamma) = 14.1$.

(c) $L = 1/(\omega_0^2C) = 1/((\qty{1.257e4}{rad/s})^2 \times \qty{4.7e-7}{F}) = \qty{1.35e-2}{H}$.

(d) $R = 2\gamma L = 2 \times \qty{446}{s^-1} \times \qty{1.35e-2}{H} = \qty{12.0}{\Omega}$.
:::

::: answer exr:lac-critical
(a) See the hint. (b) $A = q_0$ and $B = \omega_0q_0$. (c) $\qty{0.66}{ms}$, against $\qty{46}{ms}$ for the envelope with $R = \qty{2.0}{\Omega}$.
:::

::: hint exr:lac-critical
(a) Divide @eq:lac-rlc-ode by $L$ and set $\gamma = \omega_0$: $\ddot{q} + 2\omega_0\dot{q} + \omega_0^2q = 0$. Compute $\dot{q}$ and $\ddot{q}$, and collect the terms without $t$ and the terms with $t$. Each group must give zero. (b) At $t = 0$, $q = A$ and $\dot{q} = B - \omega_0A$. (c) Solve $(1 + x)e^{-x} = 0.01$ for $x = \omega_0t$ by trial: $x$ is between 6 and 7. The envelope falls to 1 percent when $\gamma t = \ln 100$.
:::

::: answer exr:lac-reactance-match
(a) $\qty{318}{Hz}$, where both are $\qty{50}{\Omega}$. (b) $X_L = \qty{100}{\Omega}$ and $X_C = \qty{25}{\Omega}$: the pair acts as a coil.
:::

::: solution exr:lac-reactance-match
(a) $\omega L = 1/(\omega C)$ gives $\omega = 1/\sqrt{LC} = 1/\sqrt{\qty{25e-3}{H}\times\qty{1.0e-5}{F}} = \qty{2000}{rad/s}$, so $f = \qty{318}{Hz}$. There $X_L = \omega L = \qty{2000}{rad/s}\times\qty{25e-3}{H} = \qty{50}{\Omega}$, and $X_C$ is the same.

(b) At twice the frequency $X_L$ doubles to $\qty{100}{\Omega}$ and $X_C$ halves to $\qty{25}{\Omega}$. The total reactance $X = X_L - X_C = \qty{75}{\Omega}$ is positive, so the pair acts as a coil of $X/\omega = \qty{18.8}{mH}$.
:::

::: answer exr:lac-voltmeters
(a) $\qty{10}{V}$. (b) 0.60. (c) Above.
:::

::: solution exr:lac-voltmeters
(a) The voltage of the resistor is in step with the current, and the voltages of the coil and the capacitor are a quarter period ahead and behind. So the phasors of the coil and the capacitor point in opposite directions, at right angles to the phasor of the resistor. The RMS values add in the same way: $V = \sqrt{(\qty{6.0}{V})^2 + (\qty{15}{V} - \qty{7.0}{V})^2} = \qty{10}{V}$.

(b) $\cos\varphi = V_R/V = 6.0/10 = 0.60$.

(c) $V_L = I X_L$ and $V_C = I X_C$ with the same current, so $X_L > X_C$. The reactance of the coil wins above the resonance frequency.
:::

::: answer exr:lac-scope
(a) $\qty{2.0}{V}$ and $\qty{40}{mA}$, so $|Z| = \qty{50}{\Omega}$. (b) $45^\circ$, and the current lags. (c) $R = \qty{35}{\Omega}$ and $L = \qty{11}{mH}$.
:::

::: solution exr:lac-scope
(a) The voltage swings between $\pm\qty{2.0}{V}$ and the current between $\pm\qty{40}{mA}$, so $|Z| = V_0/I_0 = \qty{2.0}{V}/\qty{0.040}{A} = \qty{50}{\Omega}$.

(b) The period at $\qty{500}{Hz}$ is $\qty{2.0}{ms}$. The current peaks $\qty{0.25}{ms}$ after the voltage, an eighth of a period, so $\varphi = 360^\circ/8 = 45^\circ$. The current comes later, so it lags, as it must in a coil.

(c) $R = |Z|\cos\varphi = \qty{35.4}{\Omega}$ and $X_L = |Z|\sin\varphi = \qty{35.4}{\Omega}$. Then $L = X_L/\omega = \qty{35.4}{\Omega}/(2\pi\times\qty{500}{Hz}) = \qty{11}{mH}$.
:::

::: answer exr:lac-filter
(a) See the solution. (b) $\qty{995}{Hz}$. (c) 0.099: the filter passes low frequencies and cuts high ones.
:::

::: solution exr:lac-filter
(a) The same current flows through $R$ and $C$, so $\hat{V}_\mathrm{in} = \hat{I}(R + 1/(i\omega C))$ and $\hat{V}_\mathrm{out} = \hat{I}/(i\omega C)$. The ratio is $1/(1 + i\omega RC)$, and its size is $1/\sqrt{1 + (\omega RC)^2}$.

(b) The ratio is $1/\sqrt{2}$ when $\omega RC = 1$, so $f = 1/(2\pi RC) = 1/(2\pi\times\qty{1600}{\Omega}\times\qty{1.0e-7}{F}) = \qty{995}{Hz}$.

(c) At $\qty{10}{kHz}$, $\omega RC = 10.05$, and the ratio is $1/\sqrt{1 + 101} = 0.099$. The filter passes signals well below $\qty{1}{kHz}$ and cuts those well above it: it is a low-pass filter.
:::

::: answer exr:lac-station
(a) 0.68. (b) $Q = 97$.
:::

::: solution exr:lac-station
(a) With $x = 1009/1000$, $x - 1/x = 1.009 - 0.99108 = 0.01792$. Then $Q(x - 1/x) = 1.075$, and @eq:lac-resonance gives $1/\sqrt{1 + 1.075^2} = 0.68$.

(b) The fraction is one half when $1 + Q^2(x - 1/x)^2 = 4$, so $Q = \sqrt{3}/0.01792 = 97$.
:::

::: answer exr:lac-rms-shapes
(a) $V_0$. (b) $V_0/\sqrt{3} = 0.577\,V_0$. (c) $1.11\,V_0$, 11 percent too high.
:::

::: solution exr:lac-rms-shapes
(a) $V^2 = V_0^2$ at every moment, so the mean square is $V_0^2$ and the RMS value is $V_0$.

(b) Over a rise, $V$ goes at a steady rate from $-V_0$ to $V_0$, so with $u = V/V_0$ the mean of $u^2$ is $\tfrac12\int_{-1}^{1}u^2\,\mathrm{d}u = 1/3$. The fall gives the same. So $V_\mathrm{rms} = V_0/\sqrt{3}$.

(c) The mean of $|V|$ is $V_0$, so the meter shows $1.11\,V_0$, 11 percent above the true RMS value $V_0$. A meter marked "true RMS" computes the mean square, and has no such error.
:::

::: answer exr:lac-real-transformer
(a) $\qty{52.9}{W}$ into the primary and $\qty{50.6}{W}$ in the lamp. (b) 95.7 percent, and $\qty{2.3}{W}$ of heat. (c) The heating of the copper grows with the square of the current. The eddy currents and the hysteresis stay about the same.
:::

::: solution exr:lac-real-transformer
(a) The mean power into the primary is $P_1 = V_1I_1\cos\varphi = \qty{230}{V}\times\qty{0.250}{A}\times0.92 = \qty{52.9}{W}$. The lamp is a resistor, so its current is in step with its voltage, and it takes $P_2 = \qty{11.5}{V}\times\qty{4.40}{A} = \qty{50.6}{W}$.

(b) The efficiency is $P_2/P_1 = \qty{50.6}{W}/\qty{52.9}{W} = 0.957$, or 95.7 percent. The rest, $\qty{52.9}{W} - \qty{50.6}{W} = \qty{2.3}{W}$, heats the windings and the core.

(c) The copper loss is $RI^2$ in each winding, so it grows with the square of the current of the lamp. The eddy currents and the hysteresis come from the changing flux in the core. The mains voltage sets this flux, since $V_1 \approx N_1\,\mathrm{d}\Phi/\mathrm{d}t$, so these losses stay about the same with the lamp on or off. This is why a charger left in the socket with nothing joined to it still warms a little.
:::

::: answer exr:lac-lab-mutual
(a) See the solution. (b) $\qty{2.27}{mH}$. (c) $\qty{83.3}{mV}$, 0.2 percent above the reading.
:::

::: solution exr:lac-lab-mutual
(a) A current $I_1$ gives each turn of the primary the flux $\Phi_1 = L_1I_1/N_1$. Each turn of the secondary then has $k\Phi_1$, so the secondary has the flux $N_2k\Phi_1 = kN_2L_1I_1/N_1$, and $M = kN_2L_1/N_1$. With $L_2 = (N_2/N_1)^2L_1$, $\sqrt{L_1L_2} = N_2L_1/N_1$, so $M = k\sqrt{L_1L_2}$.

(b) $M = 0.955\times\sqrt{\qty{1.19}{mH}\times\qty{4.74}{mH}} = \qty{2.27}{mH}$.

(c) The emf is $\omega MI = 2\pi\times\qty{400}{Hz}\times\qty{2.27e-3}{H}\times\qty{14.60e-3}{A} = \qty{83.3}{mV}$. The reading is $\qty{83.1}{mV}$. The two agree, as they should: $k$ came from these readings, so this is a check of the arithmetic, not a new test.
:::

::: answer exr:lac-lab-tune
(a) $\qty{5.34}{\mu F}$. (b) $\qty{21.3}{\mu F}$.
:::

::: solution exr:lac-lab-tune
(a) From $f_0 = 1/(2\pi\sqrt{LC})$, $C = 1/(4\pi^2f_0^2L) = 1/(4\pi^2\times(\qty{1000}{Hz})^2\times\qty{4.74e-3}{H}) = \qty{5.34}{\mu F}$.

(b) With $L_1 = \qty{1.19e-3}{H}$, $C = \qty{21.3}{\mu F}$, four times as much, since $L_1$ is a quarter of $L_2$.
:::

::: answer exr:lac-parallel-peak
(a) $Z = (r + i\omega L)/(1 - \omega^2LC + i\omega rC)$. (b) See the hint. (c) $\qty{192}{\Omega}$, and 0.16 of the voltage of the phone.
:::

::: hint exr:lac-parallel-peak
(a) Add the reciprocals: $1/Z = 1/(r + i\omega L) + i\omega C$. (b) At $\omega_0$, $1 - \omega_0^2LC = 0$, so $Z = (r + i\omega_0L)/(i\omega_0rC)$. For $\omega_0L \gg r$ the top is close to $i\omega_0L$. (c) $L/(rC) = \qty{4.74e-3}{H}/(\qty{2.4}{\Omega}\times\qty{10.3e-6}{F})$. The fraction is $Z/(Z + R_\mathrm{f})$. The simulated run of the lab gives the same fraction at its peak.
:::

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

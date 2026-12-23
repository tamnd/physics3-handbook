---
title: Solutions
---

## Check yourself

::: answer chk:fst-momentum-of-light
1. $p = E/c = \qty{3}{J}/\const{c} = \qty{1.0e-8}{kg.m/s}$.
2. The black plate stops the light, so the momentum of the light changes from $p$ to 0. The mirror turns it round, from $p$ to $-p$, a change of $2p$. The plate or the mirror takes the change.
3. The black sides move away from the light. The gas pushes the warm black sides harder than the light pushes the bright sides. The push of the light by itself would be larger on the bright sides, which reflect, and would turn the toy the other way.
:::

::: answer chk:fst-speed-limit
1. $\frac{1}{2}m_\mathrm{e}c^2/e$, which is $\qty{255.5}{kV}$.
2. By Newton by $\sqrt{30} = 5.5$; in the measurement by 1.15.
3. That the electrons brought to the disc the kinetic energy that the accelerator gave them: the energy arrives, only the speed does not follow.
:::

::: answer chk:fst-momentum-energy
1. $\gamma = 1/\sqrt{1 - 0.36} = 1.25$, and $p = \gamma m_\mathrm{p}v = 1.25 \times 0.6\,m_\mathrm{p}c = 0.75\,m_\mathrm{p}c$.
2. $K = (\gamma - 1)m_\mathrm{e}c^2 = 2m_\mathrm{e}c^2$.
3. No outside force acts, so the centre of mass of the box and its contents does not move. The box moves to the left, so mass must move to the right. The only thing that moves to the right is the energy of the flash.
:::

::: answer chk:fst-energy-momentum
1. $pc = \sqrt{E^2 - (m_\mathrm{p}c^2)^2} = \sqrt{3}\,m_\mathrm{p}c^2 = 1.73\,m_\mathrm{p}c^2$, and $v/c = pc/E = \sqrt{3}/2 = 0.866$.
2. $mc^2 = \sqrt{E^2 - (pc)^2} = \sqrt{100 - 36}\ \mathrm{MeV} = \qty{8}{MeV}$.
3. For $m = 0$, @eq:fst-energy-momentum gives $E = pc$, and @eq:fst-velocity gives $v/c = pc/E = 1$ for every energy. A lower energy is a lower $p$, not a lower speed.
:::

::: answer chk:fst-units
1. $\qty{105.7}{MeV}/c^2 \times \qty{1.783e-30}{kg} = \qty{1.884e-28}{kg}$, and $105.7/0.511 = 207$ electron masses.
2. $pc = \qty{100}{MeV}$, and $p = 100 \times \qty{5.344e-22}{kg.m/s} = \qty{5.34e-20}{kg.m/s}$.
3. At $K = 0.0067 \times \qty{3727}{MeV} = \qty{25}{MeV}$.
:::

## Problems

::: answer exr:fst-pointer
$\qty{1.7e-11}{N}$, the weight of $\qty{1.7e-12}{kg}$, about two nanograms.
:::

::: solution exr:fst-pointer
By @eq:fst-light-force for a black surface, $F = P/c = \qty{5.0e-3}{W}/\const{c} = \qty{1.67e-11}{N}$. The mass with this weight is $F/g = \qty{1.67e-11}{N}/\const{g} = \qty{1.7e-12}{kg}$.
:::

::: answer exr:fst-tilted-sail
(a) See the solution. (b) $(2IA/c)\cos^2\theta\sin\theta$. (c) $\tan\theta = 1/\sqrt{2}$, $\theta = \qty{35.3}{°}$; the sideways force is then $0.385 \times 2IA/c$.
:::

::: hint exr:fst-tilted-sail
(a) Two things change with the tilt. One is the power that falls on the sail; the other is the part of the momentum of the light that turns round. (c) Set the derivative of $\cos^2\theta\sin\theta$ by $\theta$ to zero.
:::

::: solution exr:fst-tilted-sail
(a) The sail takes the beam that passes through its area seen from the Sun, $A\cos\theta$, so the power on it is $P = IA\cos\theta$. The mirror reverses the component of the momentum of the light along its normal and keeps the component along the sail. So each part of the light with the momentum $p$ gives the sail $2p\cos\theta$, along the normal. The force is $(2P/c)\cos\theta = (2IA/c)\cos^2\theta$. (b) The normal makes the angle $\theta$ with the sunlight, so the component at a right angle to the sunlight is $F\sin\theta = (2IA/c)\cos^2\theta\sin\theta$. (c) $\frac{\mathrm{d}}{\mathrm{d}\theta}(\cos^2\theta\sin\theta) = \cos^3\theta - 2\cos\theta\sin^2\theta = 0$ gives $\tan^2\theta = \frac{1}{2}$, $\theta = \qty{35.3}{°}$. Then $\cos^2\theta = \frac{2}{3}$, $\sin\theta = 1/\sqrt{3}$, and $\cos^2\theta\sin\theta = 2/(3\sqrt{3}) = 0.385$.
:::

::: answer exr:fst-ikaros
(a) $F = \qty{1.78e-3}{N}$, $a = \qty{5.9e-6}{m/s^2}$. (b) $\qty{15}{m/s}$. (c) See the solution.
:::

::: solution exr:fst-ikaros
(a) $A = \qty{196}{m^2}$, and by @eq:fst-light-force $F = 2IA/c = 2 \times \qty{1361}{W/m^2} \times \qty{196}{m^2}/\const{c} = \qty{1.78e-3}{N}$. Then $a = F/m = \qty{5.93e-6}{m/s^2}$. (b) In 30 days, $\qty{2.59e6}{s}$, the speed changes by $\qty{15.4}{m/s}$, or $\qty{15}{m/s}$ to the precision of the mass. (c) The film absorbed a part of the light and did not reflect it as a perfect mirror. Also, the sail did not always face the Sun: by @exr:fst-tilted-sail a tilt reduces the force as $\cos^2\theta$. As the craft moved toward Venus, $I$ also changed.
:::

::: answer exr:fst-newton-time
$\qty{0.668e-8}{s}$, about a quarter of the measured time and a quarter of the time of light, $\qty{2.80e-8}{s}$.
:::

::: solution exr:fst-newton-time
By @eq:fst-newton-speed, $v/c = \sqrt{2K/(m_\mathrm{e}c^2)} = \sqrt{2 \times 4.5/0.511} = 4.20$. The time is $L/v = \qty{8.4}{m}/(4.20 \times \const{c}) = \qty{0.668e-8}{s}$. The measured time, $\qty{2.84e-8}{s}$, is 4.3 times longer and $\qty{0.04e-8}{s}$ more than the time of light, $L/c = \qty{2.80e-8}{s}$.
:::

::: answer exr:fst-v2-ratio
(a) The ratios are 0.385, 0.211, 0.157, 0.0553 and 0.0171. (b) They fall steeply with $K$. (c) See the solution.
:::

::: solution exr:fst-v2-ratio
(a) In units of $\qty{1e16}{m^2/s^2}$, $v = L/t$ gives $v^2 = 6.76$, $7.44$, $8.28$, $8.75$ and $9.00$. Newton's $2K/m_\mathrm{e}$ is $17.6$, $35.2$, $52.8$, $158$ and $528$. The ratios are 0.385, 0.211, 0.157, 0.0553 and 0.0171. (b) The ratio falls nearly as $1/K$ above $\qty{1}{MeV}$. (c) $c^2/(2K/m_\mathrm{e})$ is 0.170, 0.0568 and 0.0170 at $\qty{1.5}{MeV}$, $\qty{4.5}{MeV}$ and $\qty{15}{MeV}$, close to the measured ratios. So at these energies $v^2$ is nearly $c^2$ whatever $K$ is: more energy does not give more speed.
:::

::: answer exr:fst-gamma-values
At $0.6c$: $\gamma = 1.25$, $p/(mc) = 0.75$, $K/(mc^2) = 0.25$. At $0.8c$: $\gamma = 1.667$, $p/(mc) = 1.333$, $K/(mc^2) = 0.667$. The kinetic energy grows by 2.67 by relativity and by $(0.8/0.6)^2 = 1.78$ by Newton.
:::

::: solution exr:fst-gamma-values
$\gamma = 1/\sqrt{1 - 0.36} = 1/0.8 = 1.25$ and $1/\sqrt{1 - 0.64} = 1/0.6 = 1.667$. Then $p/(mc) = \gamma v/c$ and $K/(mc^2) = \gamma - 1$ by @eq:fst-momentum and @eq:fst-kinetic. The ratio of the kinetic energies is $0.667/0.25 = 2.67$. Newton's $\frac{1}{2}mv^2$ grows as $v^2$, by $1.78$.
:::

::: answer exr:fst-proton-gev
$\gamma = 2.066$, $v/c = 0.875$.
:::

::: solution exr:fst-proton-gev
By @eq:fst-speed-from-k, $\gamma = 1 + K/(m_\mathrm{p}c^2) = 1 + 1000/938.3 = 2.066$, and $v/c = \sqrt{1 - 1/2.066^2} = 0.875$.
:::

::: answer exr:fst-third-term
(a) $\frac{5}{16}x^3$, and the third term is $\frac{5}{16}mv^6/c^4$. (b) $0.125$, $0.1484$ and $0.1533$, against the exact $0.1547$. (c) Three terms: two terms are 4.0 percent low, three terms 0.9 percent low.
:::

::: hint exr:fst-third-term
(a) The binomial series gives the coefficient of $x^n$ in $(1 - x)^{-1/2}$ as $\frac{1}{2}\cdot\frac{3}{2}\cdots\frac{2n-1}{2}/n!$. (b) $\gamma - 1$ at $v = 0.5c$ is $1/\sqrt{0.75} - 1$.
:::

::: solution exr:fst-third-term
(a) The coefficient of $x^3$ is $\frac{1}{2}\cdot\frac{3}{2}\cdot\frac{5}{2}/3! = \frac{15}{48} = \frac{5}{16}$. With $x = v^2/c^2$, the third term of $(\gamma - 1)mc^2$ is $\frac{5}{16}mv^6/c^4$. (b) With $x = 0.25$, $K/(mc^2) = \frac{1}{2}x + \frac{3}{8}x^2 + \frac{5}{16}x^3 = 0.125 + 0.0234 + 0.0049$. One term gives $0.125$, two terms $0.1484$, three terms $0.1533$. The exact value is $1/\sqrt{0.75} - 1 = 0.1547$. (c) Two terms are low by $1 - 0.1484/0.1547 = 4.0$ percent, three terms by $0.9$ percent. Three terms are needed.
:::

::: answer exr:fst-box-numbers
$\Delta x = \qty{2.2e-16}{m}$, about a millionth of the size of an atom; the flash carries $\qty{1.1e-15}{kg}$.
:::

::: solution exr:fst-box-numbers
By @eq:fst-box-shift, $\Delta x = EL/(Mc^2) = \qty{100}{J} \times \qty{2.0}{m}/(\qty{10}{kg} \times (\const{c})^2) = \qty{2.2e-16}{m}$, which is $2.2 \times 10^{-6}$ times $\qty{1e-10}{m}$. The mass is $E/c^2 = \qty{100}{J}/(\const{c})^2 = \qty{1.1e-15}{kg}$.
:::

::: answer exr:fst-battery
(a) $\qty{6.0e-13}{kg}$. (b) $1.2 \times 10^{-11}$. (c) No: the difference is about ten times smaller than the best balances can see.
:::

::: solution exr:fst-battery
(a) $\Delta m = E/c^2 = \qty{5.4e4}{J}/(\const{c})^2 = \qty{6.0e-13}{kg}$. (b) $\qty{6.0e-13}{kg}/\qty{0.050}{kg} = 1.2 \times 10^{-11}$. (c) A part in $10^{10}$ is about ten times larger than this difference. The mass of energy in chemistry and in batteries is real, but no balance has measured it.
:::

::: answer exr:fst-proton-pc
$E = \qty{1.371}{GeV}$, $K = \qty{0.433}{GeV}$, $v/c = 0.729$.
:::

::: solution exr:fst-proton-pc
By @eq:fst-energy-momentum, $E = \sqrt{(pc)^2 + (m_\mathrm{p}c^2)^2} = \sqrt{1.000^2 + 0.9383^2}\ \mathrm{GeV} = \qty{1.371}{GeV}$. Then $K = E - m_\mathrm{p}c^2 = \qty{0.433}{GeV}$, and by @eq:fst-velocity $v/c = pc/E = 1.000/1.371 = 0.729$.
:::

::: answer exr:fst-k-from-p
(a) $E = \qty{1.123}{MeV}$, $K = \qty{0.612}{MeV}$, $v/c = 0.890$. (b) $\qty{0.978}{MeV}$, 1.60 times $K$. (c) Too large; see the solution.
:::

::: solution exr:fst-k-from-p
(a) $E = \sqrt{1.00^2 + 0.511^2}\ \mathrm{MeV} = \qty{1.123}{MeV}$, $K = E - m_\mathrm{e}c^2 = \qty{0.612}{MeV}$, and $v/c = pc/E = 0.890$. (b) $p^2/(2m_\mathrm{e}) = (pc)^2/(2m_\mathrm{e}c^2) = 1.00^2/(2 \times 0.511)\ \mathrm{MeV} = \qty{0.978}{MeV}$, and $0.978/0.612 = 1.60$. (c) Too large. For a given momentum the true speed, $p/(\gamma m)$, is less than Newton's $p/m$. The work needed to reach the momentum is $\int v\,\mathrm{d}p$, which is less when $v$ is less.
:::

::: answer exr:fst-lhc-lap
(a) $1 - v/c = 9.5 \times 10^{-9}$. (b) $\qty{0.25}{mm}$ on each lap, or $\qty{8.5e-13}{s}$.
:::

::: solution exr:fst-lhc-lap
(a) $E = K + m_\mathrm{p}c^2 = \qty{6.8009e6}{MeV}$, and $1 - v/c = \frac{1}{2}(938.3/6.8009 \times 10^6)^2 = 9.5 \times 10^{-9}$. (b) In the time of one lap the proton travels less than light by the part $1 - v/c$ of the lap: $\qty{26.7e3}{m} \times 9.5 \times 10^{-9} = \qty{2.5e-4}{m}$. As a time, $(\qty{26.7e3}{m}/\const{c}) \times 9.5 \times 10^{-9} = \qty{8.5e-13}{s}$.
:::

::: answer exr:fst-conversions
(a) $15.50\ \mathrm{MeV}/c = \qty{8.29e-21}{kg.m/s}$. (b) $\qty{2.488e-28}{kg}$, $\qty{0.1498}{u}$.
:::

::: solution exr:fst-conversions
(a) $E = \qty{15.511}{MeV}$, and by @eq:fst-pc-from-k $pc = \sqrt{15.511^2 - 0.511^2}\ \mathrm{MeV} = \qty{15.50}{MeV}$, so $p = 15.50\ \mathrm{MeV}/c$. By @eq:fst-mev-units, $p = 15.50 \times \qty{5.344e-22}{kg.m/s} = \qty{8.29e-21}{kg.m/s}$. (b) $139.57 \times \qty{1.7827e-30}{kg} = \qty{2.488e-28}{kg}$, and by @eq:fst-mass-unit $139.57/931.494 = 0.1498$, so the mass is $\qty{0.1498}{u}$.
:::

::: answer exr:fst-which-range
(a) $2.0 \times 10^{-4}$: Newton. (b) $2.1 \times 10^{-3}$: Newton, to 0.3 percent. (c) 0.213: relativity. (d) 1960: $E \approx pc$, $v \approx c$.
:::

::: solution exr:fst-which-range
(a) $\qty{1.0e-4}{MeV}/\qty{0.511}{MeV} = 2.0 \times 10^{-4}$; by @eq:fst-newton-error the error of Newton is 0.03 percent. (b) $2/939.6 = 2.1 \times 10^{-3}$; the error is $1.5 \times 2.1 \times 10^{-3} = 0.3$ percent, below the limit of 1 percent. (c) $200/938.3 = 0.213$, comparable with 1; Newton is off by 33 percent, so use relativity. (d) $1000/0.511 = 1960$; the electron is in the range $K \gg mc^2$, with $1 - v/c = 1.3 \times 10^{-7}$ by @eq:fst-near-c.
:::

::: answer exr:fst-lab-one-run
(a) $\qty{0.59(16)}{MeV}$. (b) $\qty{0.88(67)}{MeV}$. (c) $\beta = 1.0043$, more than 1: see the solution.
:::

::: solution exr:fst-lab-one-run
(a) The table of @lab:fst-bertozzi gives $\gamma - 1 = 2.553$ and $\sigma_\gamma = 0.707$. Then $mc^2 = \qty{1.5}{MeV}/2.553 = \qty{0.588}{MeV}$, and its relative uncertainty is that of $\gamma - 1$, $0.707/2.553 = 0.277$, so $\sigma = \qty{0.163}{MeV}$. (b) $\gamma - 1 = 5.129$ and $\sigma_\gamma = 3.94$ give $mc^2 = \qty{0.877}{MeV}$ and $\sigma = 0.877 \times 3.94/5.129 = \qty{0.675}{MeV}$. (c) $t = \qty{2.79e-8}{s}$ gives $ct = \qty{8.364}{m}$ and $\beta = 8.4/8.364 = 1.0043$: no $\gamma$ at all. A time one $\sigma_t$ shorter takes the run past the speed of light. So the uncertainty of $\gamma$ is not small compared with $\gamma - 1$, and @eq:fst-lab-sigma, a first-order formula, does not hold. The uncertainty of (b) is only a rough guide. This is one more reason why the fit gives this run little weight.
:::

::: answer exr:fst-lab-newton-mass
(a) See the solution. (b) $\qty{1.34}{MeV}$, $\qty{2.26}{MeV}$, $\qty{3.21}{MeV}$, $\qty{9.09}{MeV}$ and $\qty{30.0}{MeV}$, against $\qty{1.33}{MeV}$, $\qty{2.42}{MeV}$, $\qty{3.26}{MeV}$, $\qty{9.25}{MeV}$ and $\qty{29.96}{MeV}$ from the times.
:::

::: solution exr:fst-lab-newton-mass
(a) Put $K = (\gamma - 1)mc^2$ into $2K/\beta^2$. At low speed the series of @eq:fst-k-series gives $(\gamma - 1) = \frac{1}{2}\beta^2 + \frac{3}{8}\beta^4 + \cdots$, so $2(\gamma - 1)/\beta^2 = 1 + \frac{3}{4}\beta^2 + \cdots$. (b) For each $K$, $\gamma = 1 + K/(\qty{0.511}{MeV})$ and $\beta^2 = 1 - 1/\gamma^2$. For $\qty{0.5}{MeV}$, $\gamma = 1.978$, $\beta^2 = 0.7445$ and $2K/\beta^2 = \qty{1.343}{MeV}$. The other energies give $\qty{2.258}{MeV}$, $\qty{3.207}{MeV}$, $\qty{9.09}{MeV}$ and $\qty{30.03}{MeV}$. The values from the times follow these predictions: the largest difference, at $\qty{1.0}{MeV}$, comes from the run that is $\qty{0.10e-8}{s}$ slow. Newton's "mass" grows with the energy because the rule is wrong, not because the mass changes.
:::

::: answer exr:fst-lab-long-path
(a) About $\qty{830}{m}$. (b) $\qty{5.1e-12}{s}$.
:::

::: solution exr:fst-lab-long-path
(a) $\gamma = 1 + 15/0.511 = 30.35$ and $\beta = \sqrt{1 - 1/\gamma^2} = 0.999457$. The delay behind light over the path $L$ is $\Delta t = (L/c)(1/\beta - 1)$, with $1/\beta - 1 = 5.43 \times 10^{-4}$. For $L = \qty{8.4}{m}$ this is $\qty{1.52e-11}{s}$. For $\Delta t = 3\sigma_t = \qty{1.5e-9}{s}$ the path must be $L = c\,\Delta t/(1/\beta - 1) = \qty{828}{m}$. (b) $\sigma_t = \qty{1.52e-11}{s}/3 = \qty{5.1e-12}{s}$, a hundred times better than the clock of 1964.
:::

::: answer exr:fst-constant-force
(a) See the solution. (b) $\qty{11.96}{ns}$ and $\qty{3.11}{m}$. (c) Newton: $\qty{1.69}{ns}$ and $\qty{0.250}{m}$.
:::

::: solution exr:fst-constant-force
(a) By @eq:fst-velocity, $v/c = pc/E$ with $E = \sqrt{(pc)^2 + (mc^2)^2}$. Put $p = Ft$ and divide the top and the bottom by $c$. (b) At $\beta = 0.99$, $\gamma = 7.089$. The momentum is $pc = \gamma\beta mc^2 = \qty{3.586}{MeV}$, and $t = p/F = \qty{3.586}{MeV}/(c \times \qty{1}{MeV/m}) = \qty{3.586}{m}/c = \qty{11.96}{ns}$. The force does the work $Fx$, which is the kinetic energy $(\gamma - 1)mc^2 = \qty{3.111}{MeV}$, so $x = \qty{3.11}{m}$. (c) Newton's $v = Ft/m$ gives $t = 0.99\,mc/F = 0.99 \times \qty{0.511}{m}/c = \qty{1.69}{ns}$, and $x = \frac{1}{2}mv^2/F = \qty{0.250}{m}$. The true time is 7.1 times longer and the true distance 12 times longer.
:::

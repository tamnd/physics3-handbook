---
title: Solutions
---

## Check yourself

::: answer chk:tdp-two-states
1. The share stays 1, because the levels are equal. The exchange takes twice as long.
2. $1/(1 + 4) = 0.20$. The first maximum comes after $\pi/(\sqrt5\,\Omega)$. This is earlier, at 0.45 of the time for equal levels.
3. The same as in the other direction, $\Omega^2/(\Omega^2 + \omega_0^2)$. The table of $\hat{H}$ does not prefer one of the two states.
:::

::: answer chk:tdp-rabi
1. The largest probability stays 1. The time $\pi/\Omega$ is half as long.
2. The probability goes from $\frac{1}{401}$ to $\frac{4}{404}$, so it is nearly four times as large. The time hardly changes, because $\delta$ sets the pace.
3. The arrow is back, but the state has the factor $-1$, as after every full turn (@sec:spn-full-turn). You see this sign only if you compare it with a part that has not been pushed.
:::

::: answer chk:tdp-resonance
1. $0.80/\qty{20}{\micro s} = \qty{40}{kHz}$.
2. Zero. At resonance the arrow makes a full turn and ends where it began.
3. The Rabi formula contains only the difference $\delta = \omega - |\gamma|B_0$. It does not matter which of the two numbers you change.
:::

::: answer chk:tdp-pulses
1. $\qty{16}{\micro s}$. To turn over in $\qty{8}{\micro s}$ the field must be twice as strong.
2. The two pulses add up to $180°$, so $P_2 = 1$. With $\delta T = 180°$ the second pulse undoes the first one, and $P_2 = 0$.
3. $1/T = \qty{100}{Hz}$.
:::

::: answer chk:tdp-first-order
1. It is too large by about a third of 0.06, that is, by 2 percent.
2. The amplitude is twice as large, so the probability is four times as large: 0.016.
3. More likely. $\omega\tau$ is half as large, so the exponent is only a quarter of the old one. The factor $1/(\hbar\omega)$ grows as well.
:::

::: answer chk:tdp-golden-rule
1. The rate is nine times as large, and the lifetime is a ninth.
2. The density of states is twice as large, and so is the rate.
3. No. Five levels do not make a smooth sum. The probability goes to and fro without a simple pattern, and it comes back again and again.
:::

::: answer chk:tdp-light
1. Not to 3d, because $l$ would change by 2. To 4p it can.
2. Neither. Light pushes as many atoms down as up, so as many photons are given as taken. The atoms that fall by themselves send their light in all directions.
3. The rate goes with $\omega_0^3$. So the step with $\qty{100}{nm}$ is 1000 times as fast.
:::

::: answer chk:tdp-decay
1. $0.20^2 = 0.04$. In the second ten nanoseconds the same share is left as in the first.
2. $1/(2\pi \times \qty{16}{ns}) = \qty{9.9}{MHz}$.
3. The rates add up. The lifetime is $1/(\Gamma_1 + \Gamma_2)$, shorter than each of the two.
:::

::: answer chk:tdp-lab
1. The coupling gets stronger. So $\Omega$ is larger, $t_0$ is shorter, and the share for $\qty{3}{cm}$ is larger.
2. Nearly the same as with a longer thread. The sign of $\delta$ does not matter in the formula. The detuning is $\qty{0.084}{rad/s}$ in place of 0.080, so the share is a little smaller.
3. To @sec:tdp-two-states: a steady coupling between two unequal levels. In the turning frame a push with a rhythm becomes such a steady coupling, with $\delta$ in the place of $\omega_0$.
:::

## Two states

::: answer exr:tdp-read
(a) A. (b) $\Omega = \qty{0.785}{\micro s^{-1}}$ from all three. (c) 125 and $\qty{250}{kHz}$. (d) 0.50 after $\qty{1.4}{\micro s}$.
:::

::: solution exr:tdp-read
(a) Curve A, because it reaches 1.

(b) From the Rabi formula the largest value is $\Omega^2/\Omega_\mathrm{eff}^2$, and the first maximum comes at $t = \pi/\Omega_\mathrm{eff}$. So $\Omega = \sqrt{P_\mathrm{max}}\;\pi/t$.

- A: $1.00$ after $\qty{4.0}{\micro s}$ gives $\Omega = \qty{0.785}{\micro s^{-1}}$.
- B: $0.50$ after $\qty{2.83}{\micro s}$ gives $0.707 \times 1.11 = 0.785$.
- C: $0.20$ after $\qty{1.79}{\micro s}$ gives $0.447 \times 1.76 = 0.785$.

All agree, as they must, because the push is the same.

(c) For B the share is $\frac12$, so $\delta = \Omega$. This is $\Omega/2\pi = \qty{125}{kHz}$. For C the share is $\frac15$, so $\delta = 2\Omega$, or $\qty{250}{kHz}$.

(d) Now the strength is $2\Omega$, as large as the detuning. The largest value is $\frac12$. The time is $\pi/(2\sqrt2\,\Omega) = \qty{1.41}{\micro s}$.
:::

::: answer exr:tdp-hold
(a) $\qty{4.8}{MV/m}$. (b) $\qty{6.6}{ps}$. (c) 0.22. (d) No, it makes the exchange faster and smaller.
:::

::: solution exr:tdp-hold
(a) The share is $\frac{1}{10}$ for $\omega_0 = 3\Omega$. So $2d\mathcal{E} = 3 \times \qty{98.7}{\micro eV} = \qty{4.74e-23}{J}$, and
$$ \mathcal{E} = \frac{\qty{4.74e-23}{J}}{2 \times \qty{4.92e-30}{C.m}} = \qty{4.8}{MV/m} . $$

(b) $\Omega_\mathrm{eff} = \sqrt{10}\,\Omega = \qty{4.74e11}{s^{-1}}$. The maximum comes after $\pi/\Omega_\mathrm{eff} = \qty{6.6}{ps}$.

(c) At $\qty{3}{MV/m}$ the ratio $\omega_0/\Omega$ is $3 \times 3/4.82 = 1.87$. The share is $1/(1 + 1.87^2) = 0.22$. So in air at normal pressure you cannot hold the atom much better than this.

(d) No. The state runs faster around its circle, but the circle is small.
:::

::: answer exr:tdp-who-pays
(b) $E_1$. (c) $-\frac12\hbar\Omega$. (d) The field of the push.
:::

::: solution exr:tdp-who-pays
(a) The mean value is $\sum c_m^*H_{mn}c_n$. The diagonal gives the first two terms. The two others are $\frac12\hbar\Omega(c_1^*c_2 + c_2^*c_1) = \hbar\Omega\,\mathrm{Re}(c_1^*c_2)$.

(b) The mean energy does not change if $\hat{H}$ is steady (@sec:cmt-conserved). At the start it is $E_1$, so it is always $E_1$.

(c) Take $E_1$ away from both sides. With $|c_1|^2 = 1 - P_2$ you get
$$ 0 = P_2\,\hbar\omega_0 + \hbar\Omega\,\mathrm{Re}(c_1^*c_2) . $$
So the third term is $-P_2\hbar\omega_0$. For $\omega_0 = \Omega$ the largest $P_2$ is $\frac12$, and the term is $-\frac12\hbar\Omega$. The coupling itself holds energy, and it pays for the upper level. When the coupling is switched off suddenly at this moment, the third term is gone, and the mean energy is $E_1 + \frac12\hbar\Omega$. Whoever switches it off has to supply this energy.

(d) Now $\hat{H}$ changes in time, and the mean energy need not stay the same. The energy comes out of the field of the coil: one photon is gone. If the nucleus turns back, the field gets it again.
:::

## Spins and fields

::: answer exr:tdp-electron
(a) $\qty{9.8}{GHz}$, $\qty{3.1}{cm}$. (b) $\qty{0.18}{\micro s}$. (c) 1750 times. (d) $\qty{4.5}{MHz}$, or $\qty{0.16}{mT}$.
:::

::: solution exr:tdp-electron
(a) $f = \qty{28.0}{GHz/T} \times \qty{0.35}{T} = \qty{9.8}{GHz}$. The wave is $c/f = \qty{3.1}{cm}$ long. These are microwaves.

(b) $\Omega/2\pi = \qty{28.0}{GHz/T} \times \qty{1.0e-4}{T} = \qty{2.80}{MHz}$. Half a period is $\qty{0.18}{\micro s}$.

(c) $\qty{9.8}{GHz} \times \qty{0.179}{\micro s} = 1750$.

(d) $\Delta f = 0.80/\qty{0.179}{\micro s} = \qty{4.5}{MHz}$. In the field this is $\qty{4.5}{MHz}/(\qty{28.0}{GHz/T}) = \qty{0.16}{mT}$, or one part in 2000.
:::

::: answer exr:tdp-earth
(a) $\qty{2.13}{kHz}$. (b) $\qty{1.17}{ms}$, 2.5 periods. (c) About 1 percent. (d) The share there is about $10^{-11}$.
:::

::: solution exr:tdp-earth
(a) $\qty{42.58}{MHz/T} \times \qty{50}{\micro T} = \qty{2.13}{kHz}$.

(b) The field along a line is the sum of two turning fields of $\qty{10}{\micro T}$ each. So $\Omega/2\pi = \qty{426}{Hz}$, and a turn by $180°$ takes $\qty{1.17}{ms}$. The push has only 2.5 periods in this time.

(c) @eq:tdp-wrong gives $(\Omega/2\omega_0)^2 = (426/4258)^2 = 0.010$. The curve is close to the Rabi formula, with a small shake on it, as in @fig:tdp-wrong-way.

(d) With $\qty{10}{\micro T}$ and $\qty{1.5}{T}$ the ratio $\Omega/\omega_0$ is $6.7 \times 10^{-6}$. A quarter of its square is $1.1 \times 10^{-11}$.
:::

::: answer exr:tdp-nuclei
(b) 6.25, 16.5 and $\qty{40.0}{MHz/T}$. (c) 0.820, 3.25 and 2.62. (d) Near 4.13 and $\qty{10.0}{MHz}$.
:::

::: solution exr:tdp-nuclei
(a) The distance of the levels is proportional to the field, $hf = \hbar|\gamma|B_0$. Without a field there is no distance.

(b) Divide each frequency by its field. Lithium 6 gives 6.25 three times. Lithium 7 gives 16.53, 16.49, 16.51 and 16.50, with the mean 16.5. Fluorine gives 39.9, 40.0 and 40.0.

(c) For lithium 7
$$ \mu = \tfrac32 \times \qty{6.626e-34}{J.s} \times \qty{16.5e6}{Hz/T} = \qty{1.64e-26}{J/T} , $$
which is 3.25 nuclear magnetons. For lithium 6 the spin is 1, and you get 0.820. For fluorine the spin is $\frac12$, and you get 2.62.

(d) Lithium 7 answers at $16.5 \times 0.250 = \qty{4.13}{MHz}$, and fluorine at $\qty{10.0}{MHz}$. With a careful look there is a third place at $\qty{1.56}{MHz}$. Of all lithium atoms 7 or 8 in 100 are lithium 6.

(e) The electrons in a molecule make small fields of their own, and these differ from molecule to molecule. If the two molecules give the same number, the field at the nucleus is the field of the magnet. So the number belongs to the nucleus.
:::

::: answer exr:tdp-loop
(a) $\qty{15.2}{MHz/T}$. (b) $\qty{6.6}{cm}$. (c) $\qty{12}{kHz}$, or $\qty{0.80}{mT}$. (d) Double the current in the loop.
:::

::: solution exr:tdp-loop
(a) For spin $\frac12$ the two levels are $2\mu B_0$ apart. So $f/B_0 = 2\mu/h = 2 \times \qty{5.051e-27}{J/T}/(\qty{6.626e-34}{J.s}) = \qty{15.2}{MHz/T}$.

(b) Only half of the alternating field turns the right way, $B_1 = \qty{0.50}{mT}$. So $\Omega/2\pi = \qty{7.6}{kHz}$, and half a period takes $\qty{66}{\micro s}$. In this time a molecule flies $\qty{6.6}{cm}$.

(c) $\Delta f = 0.80/\qty{66}{\micro s} = \qty{12}{kHz}$. In the field this is $12/15.2 = \qty{0.80}{mT}$.

(d) Double the current. Then the nuclei turn over in half the time. The price is a peak that is twice as wide. You could also take slower molecules. That keeps the peak as narrow as before.
:::

## Pulses

::: answer exr:tdp-fringes
(a) $\qty{125}{Hz}$, $\qty{8.0}{ms}$. (b) $\qty{2.0}{m}$. (c) $6.8 \times 10^{-9}$. (d) The middle one. From about the fifth on.
:::

::: solution exr:tdp-fringes
(a) From the middle to the fourth top it is $\qty{500}{Hz}$. So one fringe is $\qty{125}{Hz}$, and $T = 1/\qty{125}{Hz} = \qty{8.0}{ms}$.

(b) $\qty{250}{m/s} \times \qty{8.0}{ms} = \qty{2.0}{m}$.

(c) A $\cos^2$ is half as wide as its distance, $\qty{62.5}{Hz}$. Divided by $\qty{9.19}{GHz}$ this is $6.8 \times 10^{-9}$.

(d) The top in the middle lies at $\delta = 0$ for every speed, so it stays. The top number $n$ lies at $n/T$. If $T$ differs by 10 percent, it moves by $0.1n$ fringes. For $n = 5$ this is half a fringe up and down, and tops fall on valleys. So a real pattern has a few clear fringes in the middle and a smooth middle value outside. This helps: it shows which fringe is the right one.
:::

::: hint exr:tdp-echo
Follow one arrow with the detuning $\delta$. Which angle does it have at the time $T$, after the turn, and at $2T$?
:::

::: answer exr:tdp-echo
(a) $230°$. (b) At $-\varphi$. (d) A disorder that changes during the wait.
:::

::: solution exr:tdp-echo
(a) The frequencies are $\qty{63.9}{MHz}$ and differ by $\qty{63.9}{Hz}$. In $\qty{10}{ms}$ this is 0.64 of a turn, or $230°$. After such a time the arrows point everywhere, and the signal is gone.

(b) The turn by $180°$ keeps the part along $x$ and reverses the part along $y$. The arrow stays on the equator and goes from $\varphi$ to $-\varphi$.

(c) Say that all arrows start at the angle $\varphi_0$. During the first wait an arrow runs to $\varphi_0 + \delta T$. The turn takes it to $-\varphi_0 - \delta T$. In the second wait it runs on by $\delta T$ again, in the same sense as before, and ends at $-\varphi_0$. The detuning has dropped out. The arrows that ran fastest were thrown back the furthest, so they arrive at the same time as the others.

(d) The proof needs the same $\delta$ in both waits. If a proton moves to another place, or if its neighbours change their field at random, the second wait does not undo the first. So the height of the echo tells how fast such random changes are. Doctors use this: the number differs from tissue to tissue.
:::

## Weak pushes

::: answer exr:tdp-shapes
(a) A, then C, then B and D with zero. (b) 0.41. (d) A full period. (e) Yes.
:::

::: solution exr:tdp-shapes
(a) and (b) By @eq:tdp-kick you need the size of $\int F\,e^{i\omega t}\,\mathrm{d}t$. For the tap A it is $p$. For a steady push of the length $\tau$ it is
$$ \frac{p}{\tau}\left|\frac{e^{i\omega\tau} - 1}{i\omega}\right| = p\,\left|\frac{\sin(\omega\tau/2)}{\omega\tau/2}\right| . $$
Push C has $\omega\tau = \pi$. The factor is $2/\pi = 0.64$, and its square is 0.41. Push B has $\omega\tau = 2\pi$, and the sine is zero. In D the second tap has the factor $e^{i\pi} = -1$, so the two halves cancel.

(c) The first tap sets the particle moving. Half a period later it comes back through the middle with the same speed in the opposite direction. The second tap points in the old direction and stops it.

(d) One full period, or any whole number of them. Then the second tap comes when the particle runs the same way as at the first one.

(e) Yes. The probability is the energy that a marble would get, divided by $\hbar\omega$. For the spring the two theories agree in this mean value.
:::

::: answer exr:tdp-limit
(b) $P \le 0.03$ and $\Omega t \le 0.35$. (c) After $126/\Omega$.
:::

::: solution exr:tdp-limit
(a) Put $x = \Omega t/2$, so that $P = x^2$. Then $\sin^2x \approx (x - x^3/6)^2 \approx x^2(1 - x^2/3)$. The exact value is smaller by the part $x^2/3 = P/3$.

(b) $P/3 = 0.01$ gives $P = 0.03$. Then $\Omega t = 2\sqrt{0.03} = 0.35$.

(c) The exact swing has $\sqrt{\delta^2 + \Omega^2} \approx \delta + \Omega^2/(2\delta)$ in the place of $\delta$. The two sines swing against each other when their arguments differ by $\pi/2$:
$$ \frac{\Omega^2t}{4\delta} = \frac{\pi}{2} , \qquad t = \frac{2\pi\delta}{\Omega^2} = \frac{126}{\Omega} . $$
In this time the state has gone to and fro 400 times. The heights still agree to a quarter of a percent.
:::

::: answer exr:tdp-tritium
(a) $\qty{1.2e-18}{s}$ against $\qty{1.6e-17}{s}$. (c) 0.05.
:::

::: solution exr:tdp-tritium
(a) $\qty{5.29e-11}{m}/(\qty{4.4e7}{m/s}) = \qty{1.2e-18}{s}$. The other time is $\qty{6.58e-16}{eV.s}/\qty{40.8}{eV} = \qty{1.6e-17}{s}$, 13 times as long. So the change is sudden, and the state has no time to follow.

(b) The old state is $e^{-r/a_0}/\sqrt{\pi a_0^3}$. The new one has $a_0/2$ in place of $a_0$. The overlap is
$$ \frac{\sqrt8}{\pi a_0^3}\int_0^\infty e^{-3r/a_0}\,4\pi r^2\,\mathrm{d}r = 4\sqrt8 \cdot \frac{2}{27} = \frac{16\sqrt2}{27} = 0.838 . $$
Its square is 0.70.

(c) $(-\frac12)^2 = 0.25$ goes to 2s. The rest is $1 - 0.70 - 0.25 = 0.05$. It goes to the higher states, and sometimes the electron leaves the ion.

(d) The old state is round, with $l = 0$. A change of the charge in the middle is round as well. A state with $l = 1$ is positive on one side and negative on the other, so its overlap with a round state is zero.
:::

## Many final states

::: answer exr:tdp-wire
(b) It is half as large. (c) The lifetime is a fifth, and 80 percent end in the second wire. (d) The levels are not close there, and the coupling is not the same for all of them.
:::

::: solution exr:tdp-wire
(a) The energy step in the wire is $\varepsilon = \pi\hbar v/L$, so $\varrho = L/(\pi\hbar v)$. Put this into @eq:tdp-golden:
$$ \Gamma = \frac{2\pi}{\hbar}\,w^2\,\frac{L}{\pi\hbar v} = \frac{2w^2L}{\hbar^2v} . $$

(b) Four times the energy means twice the speed. The rate is half as large. The levels lie further apart, so there are fewer final states.

(c) The rate into the second wire is $2^2 = 4$ times the first one. Together the rate is five times the old one, and the lifetime a fifth. The share of the second wire is $\frac45$.

(d) Near the bottom of the wire the levels are $n^2\pi^2\hbar^2/2mL^2$, and there is nothing below them. The rule needs a band that goes on to both sides, further than $\hbar\Gamma$. Here the band ends at the energy of the electron.
:::

::: answer exr:tdp-read-band
(a) $\qty{2.1}{ns}$. (b) $\qty{21}{ns}$, $\qty{0.20}{\micro eV}$. (c) $\qty{0.10}{\micro eV}$. (d) $\qty{8.4}{ns}$, and the return comes at the same time.
:::

::: solution exr:tdp-read-band
(a) The curve falls to $1/e = 0.37$ after $\tau = \qty{2.1}{ns}$.

(b) It leaves zero again at about $\qty{21}{ns}$. By @eq:tdp-return the distance is $h/t_\mathrm{r} = \qty{4.14e-15}{eV.s}/\qty{21}{ns} = \qty{0.20}{\micro eV}$.

(c) $\Gamma = 1/\tau = \qty{4.8e8}{s^{-1}}$. Solve the golden rule for the coupling:
$$ w = \sqrt{\frac{\hbar\Gamma\varepsilon}{2\pi}} = \sqrt{\frac{\qty{0.316}{\micro eV} \times \qty{0.20}{\micro eV}}{2\pi}} = \qty{0.10}{\micro eV} . $$

(d) The rate goes with $w^2$, so the lifetime is four times as long, $\qty{8.4}{ns}$. The return time depends only on $\varepsilon$ and stays. At $\qty{21}{ns}$ the state still has the probability $e^{-2.5} = 0.08$. So the decay is nearly complete when the return begins, but not clean any more.
:::

## Light

::: answer exr:tdp-steps
(a) 3s → 2p, 4p → 1s and 4d → 3p. (b) 4f → 3d → 2p → 1s, three photons. (c) 0. (d) Two photons at once, or a collision.
:::

::: solution exr:tdp-steps
(a) $l$ must change by 1. In 3s → 1s and 2s → 1s it does not change. In 4f → 2p it changes by 2. The three others are allowed.

(b) From 4f with $l = 3$ the only lower state with $l = 2$ is 3d. From there it goes to 2p, and then to 1s. These are three photons. States with the largest $l$ always go down step by step.

(c) $z$ does not change $m_l$. In 1s it is 0, so in 2p it is 0 as well.

(d) No lower state has $l = 1$. The atom sends out two photons at once, after a tenth of a second in the mean. If an electric field or a collision mixes a little 2p into the state, it falls much sooner.
:::

::: answer exr:tdp-two-ways
(a) $\qty{1.67e8}{s^{-1}}$ and $\qty{2.24e7}{s^{-1}}$. (c) $\qty{5.3}{ns}$. (d) 12 percent. They end in 2s and stay there for a tenth of a second.
:::

::: solution exr:tdp-two-ways
(a) Compare with 2p → 1s, where $\hbar\omega_0 = \qty{10.20}{eV}$, $z_{21}^2 = 0.555\,a_0^2$ and $A = \qty{6.27e8}{s^{-1}}$. The energies are $\frac89 \times 13.60 = \qty{12.09}{eV}$ and $\frac{5}{36} \times 13.60 = \qty{1.89}{eV}$. So
$$ A_1 = \qty{6.27e8}{s^{-1}} \times \Bigl(\frac{12.09}{10.20}\Bigr)^3 \times \frac{0.0890}{0.555} = \qty{1.67e8}{s^{-1}} , $$
$$ A_2 = \qty{6.27e8}{s^{-1}} \times \Bigl(\frac{1.89}{10.20}\Bigr)^3 \times \frac{3.131}{0.555} = \qty{2.24e7}{s^{-1}} . $$

(b) The factor $\omega_0^3$ wins. The energy of the first step is 6.4 times as large, and $6.4^3 = 262$.

(c) $1/(A_1 + A_2) = \qty{5.3}{ns}$.

(d) $A_2/(A_1 + A_2) = 0.12$. These atoms send out the red line at $\qty{656}{nm}$ and land in 2s. From there light cannot take them down in the simple way (@sec:tdp-light).
:::

::: answer exr:tdp-ion-light
(a) $\omega_0 \propto Z^2$ and $z_{21} \propto 1/Z$. (b) $\qty{0.100}{ns}$. (c) $\qty{30.4}{nm}$. (d) It grows like $Z^2$.
:::

::: solution exr:tdp-ion-light
(a) All energies grow like $Z^2$, and all lengths shrink like $1/Z$ (@sec:hyd-ends).

(b) $A \propto \omega_0^3z_{21}^2 \propto Z^6/Z^2 = Z^4$. For $Z = 2$ the rate is 16 times as large. The lifetime is $\qty{1.60}{ns}/16 = \qty{0.100}{ns}$.

(c) The energy is four times as large, so the wavelength is a quarter of $\qty{121.6}{nm}$.

(d) The width goes with $Z^4$ and the frequency with $Z^2$. Their ratio goes with $Z^2$. For He⁺ it is $1.6 \times 10^{-7}$.
:::

::: hint exr:tdp-half
A steady share does not change in time. So set the rate of change to zero. For (d) count what goes into level 2 and what comes out of it.
:::

::: answer exr:tdp-half
(a) $\mathrm{d}P/\mathrm{d}t = R(1 - P) - (R + A)P$. (c) No, $P$ stays below $\frac12$. (d) $R > A$.
:::

::: solution exr:tdp-half
(a) The share $1 - P$ is below. Light lifts it with the rate $R$. The share $P$ is above. It falls with the rate $R$ by the push of the light, and with $A$ by itself:
$$ \frac{\mathrm{d}P}{\mathrm{d}t} = R(1 - P) - (R + A)P . $$

(b) Set the right side to zero: $R = (2R + A)P$.

(c) $R/(2R + A)$ is smaller than $\frac12$ for every $R$. Strong light comes close to one half, but never above. The reason is the equal strength of absorption and stimulated emission. As soon as the numbers are equal, light does nothing more.

(d) Level 3 empties at once, so light finds nobody there to push down. The share $P$ is now in level 2, and $1 - P$ in level 1. The balance is $R(1 - P) = AP$, so $P = R/(R + A)$. This is more than one half for $R > A$. A slow last step helps: it makes $A$ small.

(e) The rates in (a) hold for light with many frequencies and for long times, as in the golden rule. A pulse of $180°$ is a short push with one frequency, and its phase matters. The state is on its way over the ball. If you stop it at the lower pole, all atoms are in the upper level. If the push goes on, they come back.
:::

::: answer exr:tdp-lamp
(a) $\qty{1.05e4}{V/m}$. (b) $\qty{1.5e5}{W/m^2}$. (c) $\qty{3e-5}{W/m^2}$. (d) By a factor of about 70 000.
:::

::: solution exr:tdp-lamp
(a) From $\Omega = e\,\mathcal{E}_0z_{21}/\hbar = A$ and $d = \qty{6.32e-30}{C.m}$ you get $\mathcal{E}_0 = \hbar A/d = \qty{1.05e4}{V/m}$.

(b) $\frac12\varepsilon_0c\,\mathcal{E}_0^2 = \qty{1.5e5}{W/m^2}$. A laser with $\qty{15}{W}$ on one square centimetre does it.

(c) The line takes $10^8/(3 \times 10^{15}) = 3 \times 10^{-8}$ of all frequencies. So $\qty{3e-5}{W/m^2}$ of the light fits the atom.

(d) $\Omega$ goes with the root of the intensity: $\sqrt{(3.3 \times 10^{-5})/(1.5 \times 10^5)} = 1.5 \times 10^{-5}$. The atom falls 70 000 times faster than the lamp can turn it. So under a lamp atoms do not swing. They are lifted now and then, at a steady rate. To see a swing you need a laser, or a level that lives long.
:::

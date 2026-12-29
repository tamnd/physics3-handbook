---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. The curves of the exercises are calculated, unless a source is given. For a proton use $\qty{42.58}{MHz/T}$, for an electron $\qty{28.0}{GHz/T}$ (@tbl:spn-gamma).

## Two states

::: exercise exr:tdp-read (Three curves, one push) {level=1 kind=data}
@fig:tdp-ex-curves shows the probability of state 2 for three frequencies of a push. The push has always the same strength. (a) Which curve belongs to the resonance? (b) Read the largest value and the time of the first maximum from each curve. Calculate $\Omega$ from each. (c) Find the detuning of the curves B and C, in kilohertz. (d) For curve C somebody makes the push twice as strong. What are the largest value and the time of the first maximum now?
:::

::: figure fig:tdp-ex-curves {fig=q2-13-ex-curves width=0.9}
The probability of state 2 against the time for three frequencies of the same push. For @exr:tdp-read.
:::

::: exercise exr:tdp-hold (Hold the nitrogen atom) {level=2 kind=computation}
The nitrogen atom of @ex:tdp-ammonia starts above. An electric field $\mathcal{E}$ along the axis moves the two places apart in energy by $2d\mathcal{E}$, with $d = \qty{4.92e-30}{C.m}$. (a) In which field does only a tenth of the probability go over? (b) How long does the exchange take then? (c) Dry air breaks down at about $\qty{3}{MV/m}$. Which share goes over at this field? (d) Does the field make the nitrogen atom slower?
:::

::: exercise exr:tdp-who-pays (Who pays for the upper level?) {level=2 kind=derivation}
With a steady coupling the system starts in state 1. Later it is found in state 2 with the probability $P_2$, and state 2 lies higher by $\hbar\omega_0$. (a) Show that the mean energy is
$$ \langle E\rangle = E_1|c_1|^2 + E_2|c_2|^2 + \hbar\Omega\,\mathrm{Re}(c_1^*c_2) . $$
(b) The operator $\hat{H}$ does not change in time. So how large is $\langle E\rangle$ at every moment? (c) How large is the third term when $P_2$ has its largest value and $\omega_0 = \Omega$? (d) A push at resonance turns a nucleus over, and it ends in the upper level. The push is off again. Who has paid the energy $\hbar\omega_0$ now?
:::

## Spins and fields

::: exercise exr:tdp-electron (Turn an electron over) {level=1 kind=computation}
The spin of an electron is in a field of $\qty{0.35}{T}$. (a) Which frequency does the push need, and how long is the wave? (b) The turning field is $\qty{0.10}{mT}$. How long does it take to turn the spin over? (c) How many times does the arrow run around the strong field in this time? (d) How wide is the resonance, in hertz and in tesla?
:::

::: exercise exr:tdp-earth (A resonance in the field of the Earth) {level=2 kind=estimation}
Protons in a bottle of water are in the field of the Earth, $\qty{50}{\micro T}$. A coil makes an alternating field along a line, with the amplitude $\qty{20}{\micro T}$. (a) What is the frequency of the resonance? You could hear this tone. (b) How long is a pulse of $180°$, and how many periods of the push does it hold? (c) Estimate the largest share that the wrong part of the push moves. (d) A scanner has $\qty{1.5}{T}$. Why does nobody worry about the wrong part there?
:::

::: exercise exr:tdp-nuclei (Three nuclei) {level=2 kind=data}
The table gives resonances from the paper of 1939 [@rabi1939], and @fig:tdp-ex-nuclei shows them.

| Nucleus | Spin | Frequency (MHz) and field (T) |
| --- | --- | --- |
| lithium 6 | 1 | 1.714 at 0.2742; 2.127 at 0.3405; 2.193 at 0.3506 |
| lithium 7 | $\frac32$ | 2.113 at 0.1278; 3.517 at 0.2133; 5.611 at 0.3399; 6.587 at 0.3992 |
| fluorine 19 | $\frac12$ | 4.204 at 0.1053; 5.634 at 0.1407; 7.799 at 0.1949 |

: Resonances of three nuclei [@rabi1939]. {#tbl:tdp-ex-nuclei}

(a) Why must the points of one nucleus lie on a line through zero? (b) Find the frequency per tesla for each. (c) The largest moment along the field is $\mu = Ihf/B_0$, where $I$ is the spin. Find it in units of the nuclear magneton, $\qty{5.051e-27}{J/T}$. (d) A beam of lithium fluoride flies through a field of $\qty{0.250}{T}$. At which frequencies does it get weaker? (e) The numbers for lithium 7 come from two different molecules. Why is it important that they agree?
:::

::: figure fig:tdp-ex-nuclei {fig=q2-13-ex-nuclei width=0.9}
The frequency of the resonance against the steady field for three nuclei [@rabi1939]. The dashed line is a proton. For @exr:tdp-nuclei.
:::

::: exercise exr:tdp-loop (How long must the loop be?) {level=2 kind=computation}
You plan an experiment like Rabi's. The nucleus has the spin $\frac12$ and the moment of one nuclear magneton. The loop makes an alternating field along a line with the amplitude $\qty{1.0}{mT}$. The molecules fly with $\qty{1000}{m/s}$. (a) How many megahertz per tesla has this nucleus? (b) How long must the loop be to turn the nuclei over? (c) How wide is the resonance, in hertz and in tesla? (d) You have room for a loop that is only half as long. What can you do?
:::

## Pulses

::: exercise exr:tdp-fringes (Read a pattern of fringes) {level=2 kind=data}
A beam of caesium atoms passes two short half pulses. @fig:tdp-ex-fringes shows the share of the atoms in state 2 against the frequency of the push. (a) Read the distance of the fringes, and find the time between the pulses. (b) The atoms fly with $\qty{250}{m/s}$. How far apart are the two places of the pulses? (c) How wide is the middle fringe at half height, as a part of $\qty{9.19}{GHz}$? (d) In a real beam the speeds spread by 10 percent up and down. Which fringe stays sharp, and from which one on is the pattern washed out?
:::

::: figure fig:tdp-ex-fringes {fig=q2-13-ex-fringes width=0.9}
The probability of state 2 behind two half pulses, against the difference of the frequency from $\qty{9192631770}{Hz}$. For @exr:tdp-fringes.
:::

::: exercise exr:tdp-echo (The echo of the spins) {level=3 kind=derivation}
The strong field in a magnet is not the same everywhere. After a pulse of $90°$ the arrows of the protons run apart, and the signal dies. In 1950 Erwin Hahn found a way to bring it back [@hahn1950]. After the time $T$ he gave a second pulse. In our version it is a pulse of $180°$ around the $x$ axis, @fig:tdp-ex-echo. (a) In a field of $\qty{1.5}{T}$ two places differ by one part in a million. By which angle do their arrows run apart in $\qty{10}{ms}$? (b) An arrow lies on the equator at the angle $\varphi$ from the $x$ axis. Where is it after a turn by $180°$ around $x$? (c) Show that all arrows meet again at the time $2T$, whatever their detuning is. (d) Which kind of disorder does the echo not repair?
:::

::: figure fig:tdp-ex-echo {fig=q2-13-ex-echo width=1}
Four arrows on the equator, seen from above in the turning frame. (a) After the first pulse. (b) After the time $T$. The arrows have run apart. (c) After the turn by $180°$ around $x$. (d) At the time $2T$. For @exr:tdp-echo.
:::

## Weak pushes

::: exercise exr:tdp-shapes (Four ways to push) {level=2 kind=context}
A particle is in the lowest state of a spring with the period $T_0$. @fig:tdp-ex-shapes shows four pushes. All have the same total push $p$ and are weak. (a) Order them by the probability to find the particle in the next state afterwards. (b) Calculate this probability for push C, compared with push A. (c) Explain push D without a formula. (d) How must you change the distance of the two taps in D to get as much as in A? (e) Would a marble on a spring give the same order?
:::

::: figure fig:tdp-ex-shapes {fig=q2-13-ex-shapes width=1}
Four forces against the time, in units of the period $T_0$ of the spring. The area is the same in all four. (A) One tap. (B) A steady push for one period. (C) A steady push for half a period. (D) Two taps of half the size, half a period apart. For @exr:tdp-shapes.
:::

::: exercise exr:tdp-limit (How wrong is the first order?) {level=2 kind=derivation}
Compare $(\Omega t/2)^2$ with $\sin^2(\Omega t/2)$. (a) Use $\sin x \approx x - x^3/6$, and show that the first order $P$ is too large by the part $P/3$. (b) You allow an error of 1 percent. How large may $P$ be, and how large $\Omega t$? (c) Far from resonance the first order gives $\Omega^2\sin^2(\delta t/2)/\delta^2$. For $\delta = 20\,\Omega$ the size is right. But the frequency of the exact swing is slightly larger. After which time do the two formulas swing against each other?
:::

::: exercise exr:tdp-tritium (A nucleus that changes suddenly) {level=2 kind=computation}
In an atom of tritium the nucleus has the charge 1. It decays and sends out a fast electron. A moment later the nucleus has the charge 2, and the atom is an ion of helium 3. The other electron, in 1s, had no time to move. (a) The fast electron has a typical speed of $\qty{4.4e7}{m/s}$. Compare its time for one $a_0$ with $\hbar/\qty{40.8}{eV}$, where $\qty{40.8}{eV}$ is the first step of the ion. (b) The old state is a sum of the new states. Show that the electron is in the new 1s state with the probability $(16\sqrt2/27)^2 = 0.70$. (c) The overlap with the new 2s state is $-\frac12$ in the same way. Which share is left for all other states? (d) Why can the electron not be found in 2p?
:::

## Many final states

::: exercise exr:tdp-wire (Faster and faster) {level=2 kind=derivation}
An electron leaks into a long wire of the length $L$, as in @ex:tdp-wire. (a) Show that the rate is $\Gamma = 2w^2L/(\hbar^2v)$. (b) The energy of the electron, counted from the bottom of the wire, is made four times as large, and $w$ stays the same. How does the rate change? (c) A second wire is put on the other side. The coupling to it is twice as strong. How does the lifetime change, and which share of the electrons ends in the second wire? (d) The formula gives an infinite rate for $v \to 0$. Which condition of the golden rule fails there?
:::

::: exercise exr:tdp-read-band (Read a decay) {level=2 kind=data}
@fig:tdp-ex-band shows the probability that a state is still there. It lies in the middle of a wide band of levels with equal distances and equal couplings. (a) Read the lifetime. (b) Read the time at which the state begins to come back, and find the distance of the levels. (c) Find the coupling $w$. (d) The coupling is made half as large. What happens to the lifetime and to the return time? Is there still a clean decay?
:::

::: figure fig:tdp-ex-band {fig=q2-13-ex-band width=0.9}
The probability that the start state is still there, for a band of 200 levels. For @exr:tdp-read-band.
:::

## Light

::: exercise exr:tdp-steps (Allowed or forbidden?) {level=1 kind=context}
(a) Which of these steps in hydrogen can happen by sending out one photon through the push of @eq:tdp-dipole: 3s → 1s, 3s → 2p, 4p → 1s, 4f → 2p, 4d → 3p, 2s → 1s? (b) An atom is in 4f. Which way does it take down to the ground state, and how many photons does it send out? (c) Light with the field along $z$ falls on atoms in 1s. Which value of $m_l$ do they have after they have gone to 2p? (d) Which way can the atoms take that sit in 2s?
:::

::: exercise exr:tdp-two-ways (Two ways down from 3p) {level=2 kind=computation}
A hydrogen atom in 3p with $m_l = 0$ can fall to 1s or to 2s. The lengths are $z_{21}^2 = 0.0890\,a_0^2$ and $3.131\,a_0^2$. (a) Calculate the two rates from @eq:tdp-spontaneous. (b) The second length is much larger, but the second rate is smaller. Why? (c) Find the lifetime of 3p. (d) Which share of the atoms sends out red light? What happens to these atoms afterwards?
:::

::: exercise exr:tdp-ion-light (The same state in a helium ion) {level=2 kind=derivation}
The ion He⁺ has one electron and the nuclear charge $Z = 2$. (a) How do $\omega_0$ and $z_{21}$ for the step from 2p to 1s depend on $Z$? (b) Show that the rate grows like $Z^4$, and find the lifetime for He⁺. (c) What is the wavelength of the light? (d) How does the width of the line, compared with its frequency, depend on $Z$?
:::

::: exercise exr:tdp-half (Why a laser needs a third level) {level=3 kind=derivation}
Strong light shines for a long time on atoms with two levels. It pushes them up and down with the same rate $R$. Atoms in the upper level also fall by themselves with the rate $A$. (a) Write down how the share $P$ of the upper level changes in time. (b) Show that it settles at $P = R/(2R + A)$. (c) Can light of this kind ever put more atoms into the upper level than into the lower one? (d) Now there is a third level 3 above the two. Light lifts atoms from 1 to 3. From 3 they fall to 2 at once, and from 2 to 1 slowly with the rate $A$. Which $R$ is needed to get more atoms into 2 than into 1? (e) A pulse of $180°$ puts *all* atoms into the upper level. Why is this no contradiction to (c)?
:::

::: exercise exr:tdp-lamp (Why atoms do not swing in lamplight) {level=2 kind=estimation}
An atom in 2p falls with the rate $A = \qty{6.3e8}{s^{-1}}$. It can only swing between 1s and 2p if $\Omega$ is at least as large as $A$. (a) Which amplitude of the field is needed? (b) The intensity of light is $\frac12\varepsilon_0c\,\mathcal{E}_0^2$. How large is it here? (c) A strong lamp gives $\qty{1000}{W/m^2}$, spread evenly over $\qty{3e15}{Hz}$. How much of it falls into the line of $\qty{100}{MHz}$? (d) By which factor is $\Omega$ for the lamp smaller than $A$?
:::

---
title: Summary
---

- A systematic error $b$ is the part of the error that stays the same in repeated readings or changes predictably. In the model $x_k = \mu + b + e_k$ the mean tends to $\mu + b$, and its mean square error is $b^2 + \sigma^2/n$, so more readings never remove $b$. The scatter shows $\sigma$ and nothing of $b$. A known effect gets a correction, which enters the model as an input with an uncertainty of its own. The tape in the sun at 35 °C needs $c = \qty{4.908}{mm}$ with $u(c) = \qty{0.538}{mm}$, and the result $\qty{28.4549}{m}$ has $u_\mathrm{c} = \qty{0.717}{mm}$. Effects that nobody has thought of get no correction and no line in the budget.
- Four tests find systematic errors from outside the readings: change one condition, use a second method, measure a known value, and plot against time. The amplitude of a pendulum makes $g$ low by about $\theta_0^2/8$, 0.38 percent at 10 degrees. The coins weighed in water give 8.91 g/cm³ with $u = 0.046$ g/cm³, where the cylinder model gave 7.26 g/cm³; the stack held 18.6 percent air. Each test finds only the effects that its change can expose.
- Michelson's 100 values of 1879 have the mean 299 852.4 km/s in air with $u = \qty{7.9}{km/s}$. His corrected result 299 944 km/s lies 151.5 km/s above $c$, three times his limiting error of 51 km/s. The daily means scatter more than the values within a day allow, so the 100 values are not independent; the 18 daily means give $u = \qty{13.8}{km/s}$. His revision of 1891, $299\,910 \pm 50$ km/s, still missed $c$ by 2.35 times its bound.
- The recommended values of the constants have moved by more than their uncertainties. Millikan's charge of 1917 was low by 0.61 percent, 5.84 times his uncertainty, through the viscosity of air. In units of the old uncertainty, $z = (x_2 - x_1)/u_1$, 60 CODATA shifts from 1973 to 2022 give 33, 9 and 5 beyond 1, 2 and 3. A normal law predicts 19.0, 2.73 and 0.16. The shift of $\alpha^{-1}$ from 2006 to 2010 was $-6.44$, from one term of the theory. Birge's speed of light of 1941 lay 16.5 km/s below the modern value, 2.8 standard uncertainties. The results from 1947 on came out near the modern value. Henrion and Fischhoff found recommended values far outside their intervals. Bailey found heavy tails: 14 percent of pairs of results for constants disagree by more than 3, against 0.27 percent for a normal law.

- The neutron lifetime $\tau_\mathrm{n}$ is measured with bottles, which count the neutrons that survive storage, and with beams, which count the protons of decays. A loss that nobody finds makes a bottle short; a missed proton makes a beam long. The eight bottle results of PDG give 878.394 s with $u = \qty{0.260}{s}$, but $\chi^2 = 23.76$ for 7 degrees of freedom and the Birge ratio is 1.84. The two beams give 887.966 s with $u = \qty{2.038}{s}$. The gap of $-9.572$ s has $\zeta = -4.66$, or $-4.57$ with the bottle uncertainty scaled. At least one method lacks an effect in its budget, and PDG does not average across the gap.
- A search for errors that stops when the result looks right pulls results toward the expected value. Results compared with the averages of their time gave $\chi^2 = 131.2$ for 83 degrees of freedom, and 249.7 about the values found later. A blind analysis hides the answer, with a signal box or a secret offset, until every choice is fixed. Then it publishes what the frozen analysis gives. The neutron traps of 2018 and 2021 scaled their clock by a hidden factor; the muon $g-2$ experiment ran its clock at a secret frequency. Blinding makes the search equal on both sides, but it does not find an effect that nobody thinks of.
- The lab measures the two corrections of Chapters 5 and 8 with simulated readings. Periods at five amplitudes fit $T = T_0(1 + k\theta_0^2)$ with the effective variance and give $k = 0.06390$ with $u = 0.00128$, 1.09 uncertainties from $1/16$, and $T_0 = \qty{1.798621}{s}$, so $g_\text{pend} = \qty{9.808345}{m/s^2}$ with $u = \qty{0.019268}{m/s^2}$. Drops timed with the phone at three heights fit $\bar{t} = t_\mathrm{f} + (2h_\mathrm{p} - H)/c_\text{s}$; the line at $H/2$ gives $t_\mathrm{f} = \qty{450.892}{ms}$ with $u = \qty{0.367}{ms}$ and $g_\text{ball} = \qty{9.837491}{m/s^2}$ with $u = \qty{0.020257}{m/s^2}$. With the covariance from the tape class, the two values differ by $\zeta = 1.07$, where Chapter 8 found $-3.45$. Their combination is 9.822150 m/s² with $u = \qty{0.014313}{m/s^2}$.
- Six wrong ideas are set right. More readings do not reduce a systematic error. A stated uncertainty covers the true value two times in three only if the budget holds every effect. Agreement with the accepted value does not show that there is no systematic error. Two methods that disagree are not settled by an average. A correction adds an uncertainty of its own. Whether an error is random or systematic depends on the measurement, so the GUM sorts uncertainties by how they are evaluated, Type A or Type B.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu$ | the value of the measurand | @sec:sys-what |
| $b$ | the systematic error, the same in every reading | @sec:sys-what |
| $e_k$ | the random error of reading $k$ | @sec:sys-what |
| $c$ | a correction, the value added to compensate for a systematic effect | @sec:sys-what |
| $\theta_0$ | the amplitude of a pendulum, in radians | @sec:sys-finding |
| $T_0$ | the period of a pendulum at small amplitude | @sec:sys-finding |
| $V$ | Michelson's speed of light in air | @sec:sys-michelson |
| $n$ | the rate of turning of Michelson's mirror, in turns per second | @sec:sys-michelson |
| $\ell$ | the distance between the rotating and the fixed mirror | @sec:sys-michelson |
| $\varphi$ | the angle by which the returning light is turned | @sec:sys-michelson |
| $d$, $r$ | the deflection of the image and the radius from the mirror to the slit | @sec:sys-michelson |
| $x_1$ | an older recommended value | @sec:sys-history |
| $u_1$ | the standard uncertainty of $x_1$ | @sec:sys-history |
| $x_2$ | the value that replaced $x_1$ | @sec:sys-history |
| $u_2$ | the standard uncertainty of $x_2$ | @sec:sys-history |
| $z$ | the shift of a recommended value in units of the old uncertainty | @sec:sys-history |
| $K_\mathrm{J}$, $R_\mathrm{K}$ | the Josephson constant $2e/h$ and the von Klitzing constant $h/e^2$ | @sec:sys-history |
| $\tau_\mathrm{n}$ | the mean life of the free neutron | @sec:sys-neutron |
| $t$ | the storage time of the neutrons in a bottle | @sec:sys-neutron |
| $k$ | the coefficient of $\theta_0^2$ in the period of a pendulum, $1/16$ in theory | @sec:sys-amplitude-lab |
| $u_\mathrm{eff}$ | the effective standard uncertainty of a period, with the part from $\theta_0$ | @sec:sys-amplitude-lab |
| $h_\mathrm{p}$ | the height of the phone above the floor | @sec:sys-amplitude-lab |
| $H$ | the height of the drop | @sec:sys-amplitude-lab |
| $t_\mathrm{f}$ | the time of fall of the ball | @sec:sys-amplitude-lab |
| $c_\text{s}$ | the speed of sound in air | @sec:sys-amplitude-lab |

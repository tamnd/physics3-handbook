---
title: Blind analysis
---

The ball of Chapter 8 read low, so we looked for a cause and found the late sound (@sec:cmb-free-fall-lab). Had it read close to the pendulum, nobody would have looked. That is the trap. The search for errors stops when the result looks right, and "right" means close to what we expected. The effects that move a result toward the expected value are then never found. Results then cluster about the accepted value, as the speeds of light of the 1930s did in @sec:sys-history.

Klein and Roodman gave evidence for this pull [@klein2005, pp. 143-144]. They took results for the neutron lifetime and other quantities, each compared with the average known when it appeared. About those earlier averages the results gave $\chi^2 = 131.2$ for 83 degrees of freedom. About the final values known later they gave 249.7. So the results agreed better with what was expected than with the values found later. MacCoun and Perlmutter say the same of the constants: "New estimates of basic physical constants were often closer to published values than would be expected given standard errors of measurement" [@maccoun2015, p. 187].

## Hide the answer

A blind analysis hides some aspect of the data or the result to prevent the experimenter's bias [@klein2005, p. 147]. The analysts choose the cuts, find the corrections and run the cross-checks without seeing the number they will publish. When every choice is fixed, they remove the blind and publish the result as it stands. @fig:sys-blind shows the steps.

::: figure fig:sys-blind {fig=f2-12-blind width=1}
The steps of a blind analysis with a hidden offset, as a time line. The analysts plan the analysis and add a secret offset to the result. They find the corrections and run the checks on the blinded result, then freeze the analysis. Only then do they remove the offset and publish. The shaded span marks the time in which the result is hidden.
:::

There are several ways to hide the answer. A search for a rare signal can hide the signal box, the region of the data where the signal would appear. It stays hidden until the cuts are fixed [@klein2005, p. 149]. A measurement of a number can add a secret offset to it [@klein2005, p. 153]. The analysts still see the scatter, the residuals and the tests of consistency, so they can find mistakes. They cannot see whether the result agrees with anyone else.

## Blind measurements of the neutron and the muon

The magnetic trap of 2018 hid its answer in the clock. A factor unknown to the analysts scaled every storage time. That moved $\tau_\mathrm{n}$ by a random offset of up to 15 s either way. Three groups analysed the data on their own and compared their blinded values before the factor was removed [@pattie2018]. The run of 2021 used the same scheme. It was unblinded when the three values of $\tau_\mathrm{n}$ agreed within 0.1 s [@gonzalez2021].

The muon $g-2$ experiment at Fermilab measures a frequency against a clock of 40 MHz. Two people outside the collaboration set that clock to a secret frequency between 39 997 and 39 999 kHz [@abi2021; @albahri2021]. Each analysis group added a software blind of its own on top. Both blinds came off only after the groups had decided to publish [@albahri2021].

## What a blind analysis does not do

A blind analysis does not find a systematic error, and it does not remove one. It makes the effort to find errors the same whatever the result. An effect that nobody thinks of stays in a blind result too. The bottles and the beams of @sec:sys-neutron still disagree, blind or not. What blinding removes is the pull toward the expected value. It also makes the stated uncertainty more honest, since nobody could tune the analysis until it agreed. MacCoun and Perlmutter argue that the method helps scientists keep from fooling themselves, and that more fields should use it [@maccoun2015, p. 188].

A blind result comes with a rule: publish what the frozen analysis gives. An error found after the blind is removed may be fixed, but the change and its size must be reported.

::: check chk:sys-blind
1. Why does a search for errors that stops when the result looks right bias the result?
2. A blind analysis adds a secret offset to $g$. Which checks can the analysts still make, and which one can they not?
3. Does a blind analysis remove the effect of a systematic error that nobody has thought of?
:::

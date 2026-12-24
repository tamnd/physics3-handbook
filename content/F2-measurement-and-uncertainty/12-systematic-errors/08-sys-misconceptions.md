---
title: Misconceptions
---

Systematic errors hide in the parts of a measurement that look finished. Six wrong ideas about them turn up in lab reports and in the history of the constants. Each comes here with the evidence of this chapter that settles it, and together they answer the Predict.

::: misconception mis:sys-more-readings (More readings reduce a systematic error)
The mean of $n$ readings tends to $\mu + b$, not to $\mu$ (@sec:sys-what). This answers the first question of the Predict. A scale that reads 0.25 g too high still does so in the mean of a thousand readings. More readings shrink only the random part, as $\sigma/\sqrt{n}$. In @fig:sys-offset the mean of 1000 readings of the tape in the sun settles near $b = \qty{-4.908}{mm}$, and its narrow band never reaches zero. Only a correction, a better instrument or a change of method removes $b$.
:::

::: misconception mis:sys-covers (A stated uncertainty covers the true value about two times in three)
That holds only if the budget holds every effect. This answers the second and third questions of the Predict. Michelson's limiting error of 51 km/s did not cover $c$; his result lay 151.5 km/s above it (@sec:sys-michelson). Of 60 shifts of recommended constants, 33 exceeded one old uncertainty, where a normal law predicts 19.0 (@sec:sys-history). An unknown effect has no line in the budget. So the stated uncertainty is a lower bound on the real one, and the tails of real results are heavy.
:::

::: misconception mis:sys-agreement (A result that agrees with the accepted value has no systematic error)
Agreement can come from an error that is matched by another, or from a search that stopped when the result looked right. This answers the fourth question of the Predict. Results compared with the averages of their time gave $\chi^2 = 131.2$ for 83 degrees of freedom, and 249.7 about the values found later (@sec:sys-blind). Four speeds of light of the 1930s agreed with one another, Birge recommended a value among them, and all were low (@sec:sys-history). A blind analysis searches for errors with the same effort whatever the result.
:::

::: misconception mis:sys-average-conflict (When two methods disagree, average them and widen the uncertainty)
A Birge ratio well above 1 within one method calls for a wider uncertainty, as PDG does for the bottles. A gap between two methods is different: it says that at least one budget lacks an effect. The bottles and the beams of the neutron lifetime differ by $\zeta = -4.66$ (@sec:sys-neutron). An average would hide the conflict behind one number, so PDG keeps the beams out of its average and says so. Leaving out the bottle result that adds most to $\chi^2$ does not help either: @exr:sys-neutron-drop finds the gap grows to $\zeta = -4.79$. Report the conflict, and look for the missing effect.
:::

::: misconception mis:sys-correction-free (A correction removes the error and adds no uncertainty)
A correction is an estimate, and its uncertainty enters the budget like any other input (@sec:sys-what). The tape in the sun needs $c = \qty{4.908}{mm}$ with $u(c) = \qty{0.538}{mm}$. That is more than the Type A uncertainty of the mean, 0.474 mm, so the corrected length is less certain than the scatter suggests. In the lab the delay of the sound was measured rather than assumed. The line gave $t_\mathrm{f}$ with $u = \qty{0.367}{ms}$, and that uncertainty went into $g$ (@sec:sys-amplitude-lab).
:::

::: misconception mis:sys-kind (An error is random or systematic by its nature)
The same effect can be either, depending on the measurement. The class of a steel tape varies from tape to tape, so over many tapes it is random. For one tape it is the same in every reading, so it is systematic. In the lab it enters $\ell$, $d$ and $H$ alike, and it makes the two values of $g$ correlate (@sec:sys-amplitude-lab). For this reason the GUM sorts the uncertainties by how they are evaluated, Type A or Type B [@jcgm2008gum]. It does not sort them by the kind of error. Ask which readings an effect is common to, and treat it as a covariance there.
:::

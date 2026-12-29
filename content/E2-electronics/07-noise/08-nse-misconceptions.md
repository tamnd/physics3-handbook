---
title: Misconceptions
---

Four wrong ideas about noise are common. Each one below comes with the evidence against it.

::: misconception mis:nse-bad-circuit (Noise is the sign of a badly made circuit)
Some noise is a fault: hum from a loop of ground, or pick-up from a mains cable (@sec:nse-flicker). Johnson noise and shot noise are not. A resistor at a temperature $T$ makes $4k_\mathrm{B}TR$ in each hertz however well it is made, because the same motion of its charges makes its resistance (@sec:nse-johnson). A current of single electrons makes $2eI$, because charge comes in lumps (@sec:nse-shot). In @lab:nse-johnson-kb a sealed resistor in a closed tin still gave the noise the formula predicts, and less only when it was cooled. Good design brings a circuit down to these limits. No design gets below them.
:::

::: misconception mis:nse-larger-noisier (A larger resistor always makes more noise)
The voltage noise of a resistor grows as $\sqrt{R}$, but its current noise, $\sqrt{4k_\mathrm{B}T/R}$, falls (@sec:nse-johnson). Which one counts depends on the circuit. A photodiode feeds a current, so a larger load gives a signal that grows as $R$ and a Johnson noise that grows only as $\sqrt{R}$. Its signal-to-noise ratio improves, as in @exr:nse-shot-tia. The capacitance across a resistor also caps its noise. The total mean square on $C$ is $k_\mathrm{B}T/C$ whatever $R$ is (@eq:nse-ktc). In @fig:nse-lab-spectra the noise of $\qty{1}{MΩ}$ already falls above $\qty{9}{kHz}$, and a larger resistor would lose more of its band.
:::

::: misconception mis:nse-shield (A shield removes Johnson noise)
A shield of metal keeps out electric pick-up from outside, such as the field of a mains cable (@sec:nse-flicker). Johnson noise does not come from outside. It is made by the heat of the resistor itself, so a shield cannot touch it. In @lab:nse-johnson-kb the tin keeps out the pick-up, and the resistors still give $4k_\mathrm{B}TR$ in each hertz. To lower the Johnson noise, lower $T$ or $R$, or narrow the band. The cup of ice water lowered it by about 7 %, as the ratio of the temperatures says.
:::

::: misconception mis:nse-average-flicker (A longer average removes any noise)
A record ten times longer cuts the band of its mean to a tenth, so the scatter of the mean of a white noise falls to $1/\sqrt{10}$ of its value. A $1/f$ noise holds the same share in every decade of frequency (@sec:nse-flicker). The longer record also reaches one more decade down, and that decade brings as much noise as the averaging removed. The drift of the mean does not shrink. The cure is to move the measurement above the corner. Both labs of this chapter use the band from $\qty{400}{Hz}$ to $\qty{1.6}{kHz}$, above the corner of the OPA2134 near $\qty{90}{Hz}$ (@fig:nse-amp-density).
:::

---
title: Misconceptions
---

Counting looks easy, and a curve of speeds looks like any other curve. Both lead people astray. Here are six common ideas about this chapter, each with the evidence against it.

::: misconception mis:stt-one-speed (All molecules of a gas have the same speed)
A gas has one temperature, but its molecules have all speeds. In nitrogen at \qty{300}{K} the most likely speed is \qty{422}{m/s}, yet one molecule in 22 is faster than twice this (@sec:stt-maxwell-boltzmann). Miller and Kusch saw it with atoms. Behind the drum of @xp:stt-miller-kusch they found some at a third of the speed of the peak and some far above it. Even if all molecules started with one speed, a few hits each would spread it out.
:::

::: misconception mis:stt-counts-molecules (The number under the logarithm counts the molecules)
The multiplicity $\Omega$ counts the ways, not the things. Ten coins can show five heads in 252 ways. A mole of nitrogen in your room has $6 \times 10^{23}$ molecules and an entropy of \qty{191.6}{J/K} [@chase1998]. So $\ln\Omega = S/k_\mathrm{B} = 1.4 \times 10^{25}$, and $\Omega$ is a number with $6 \times 10^{24}$ digits. This is why the logarithm is needed at all (@sec:stt-boltzmann-entropy).
:::

::: misconception mis:stt-wants-disorder (Nature prefers disorder)
Nature prefers nothing. Each microstate of an isolated system is as likely as any other, the neat ones too. The tray with 100 heads and one certain tray with 50 heads have the same chance (@sec:stt-microstates). We see mixed trays only because there are $10^{29}$ of them for each neat one.
:::

::: misconception mis:stt-peak-is-mean (The most likely speed is the mean speed)
It would be so if the curve were the same on both sides of its peak. But it ends at zero on the left and has a long tail on the right. The tail pulls the mean up to $1.128\,v_\mathrm{p}$, and the root-mean-square speed to $1.225\,v_\mathrm{p}$ (@sec:stt-maxwell-boltzmann). The energy goes with the last of the three, so $\tfrac12mv_\mathrm{p}^2$ is only $k_\mathrm{B}T$ and not $\tfrac32k_\mathrm{B}T$.
:::

::: misconception mis:stt-molecule-temperature (A fast molecule is a hot molecule)
A single molecule has a speed and an energy, but it has no temperature. The temperature is the slope of an entropy, and it belongs to a body with many parts (@sec:stt-boltzmann-entropy). @fig:stt-one-molecule follows one molecule through 60 hits. Its speed jumps from slow to fast and back, while the temperature of the gas stays where it is. Over a long time the molecule goes through the whole curve.
:::

::: figure fig:stt-one-molecule {fig=t1-14-one-molecule width=0.95}
One molecule in a gas at a fixed temperature, from a simulation. Its speed, in units of $v_\mathrm{p}$, changes at every hit. The dashed line is the root-mean-square speed of the gas. It does not move.
:::

::: misconception mis:stt-beam-is-gas (A beam from a hole is a fair sample of the gas)
Fast molecules reach the hole more often than slow ones. By @der:stt-beam the beam holds $vf(v)$ and not $f(v)$ (@sec:stt-miller-kusch). Its molecules carry $2k_\mathrm{B}T$ each on average, a third more than those in the oven (@exr:stt-stern). Otto Stern fell into this trap in 1920, and Einstein pointed it out to him [@toennies2011].
:::

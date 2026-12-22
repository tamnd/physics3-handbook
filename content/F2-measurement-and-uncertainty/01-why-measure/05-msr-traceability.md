---
title: Traceability
---

Your kitchen scale was set up in a factory with a few steel weights. Those weights were checked against better weights in a calibration laboratory. Those were checked against the standards of a national laboratory, and the national laboratory realized the kilogram from $h$ with a Kibble balance or a silicon sphere (@sec:msr-kilogram). Each step is a comparison, each comparison has an uncertainty, and each step passes its value and its uncertainty to the next one down. The VIM calls the result of such a chain traceable. **Metrological traceability** is the property of a measurement result that it can be related to a reference, such as the SI, through a documented unbroken chain of calibrations, each of which contributes to the measurement uncertainty [@jcgm2012vim].

The definition has three parts, and each one can fail. The chain must be documented: a certificate at each step says what was compared with what, and with what uncertainty. It must be unbroken: one step with no record cuts the result off from the SI, however good the steps above. And each step must add its uncertainty: a chain that passes on a value but drops the uncertainty is not traceable.

## The uncertainty grows down the chain

@fig:msr-traceability-ladder shows a chain for a mass of 100 g, from the SI to a kitchen scale. Each rung carries the typical standard uncertainty that its own comparison adds. The rung at the top has none, because $h$ is exact. Each rung below compares its object with the object above it, so its uncertainty holds the uncertainty of the rung above and the uncertainty of its own comparison. When the comparisons have independent errors, the standard uncertainties combine as the square root of the sum of their squares, as in @eq:msr-u-difference; Chapter 6 shows why. The sum is dominated by the largest term, so the uncertainty at a rung is set by the worst comparison above it.

::: figure fig:msr-traceability-ladder {fig=f2-01-traceability-ladder width=1 interactive=traceability-ladder}
A traceability chain for a mass of 100 g, drawn as a ladder. Each rung names a step and the typical standard uncertainty, for 100 g, that its own comparison adds, on a scale of powers of ten. The rungs are the SI with $h$ exact; a Kibble balance at a national laboratory, about 1 μg; the national steel standards, about 5 μg; a weight of a calibration laboratory, about 50 μg. Below them come the balance of a mint, about 1 mg; twenty coins, about 0.5 g; a kitchen scale, about 0.6 g. Down to the coins, the uncertainty grows by orders of magnitude.
:::

The numbers on the ladder are typical values, not those of a real certificate, but their pattern is general. The uncertainty grows down the chain, by factors from 5 to several hundred from one rung to the next as far as the coins, and the top of the chain is far better than the bottom needs. The kitchen scale does not care whether the Kibble balance is good to 1 μg or to 10 μg. It does care about the last rungs: the coins and the scale itself.

Your coins in the lab of this chapter are a rung of the chain. A mint makes coins to a nominal mass with a stated tolerance, and checks them on balances traced to the national standards. A tolerance is a promise about the coins of a batch, not a certificate for your coin, and coins that have been in pockets for years have lost metal by wear. So the coin rung is weaker than a calibration: it holds only for coins in good condition, and its uncertainty must come from the tolerance.

::: example ex:msr-coins (Twenty coins as a reference mass)
A mint makes a coin of nominal mass 5.000 g with a tolerance of $\pm 0.20$ g. You put 20 new coins on a kitchen scale. What is the nominal mass of the stack, and what is its standard uncertainty?

*Estimate.* The nominal mass is 100 g. If every coin were 0.20 g heavy, the stack would be 4 g heavy; but coins differ, some heavy and some light, so the stack is likely to be off by less.

*One coin.* Chapter 2 shows that a tolerance of $\pm a$ within which every value is as likely as any other gives a standard uncertainty $a/\sqrt{3}$. For one coin it is
$$ 0.20\ \mathrm{g}/\sqrt{3} = \qty{0.115}{g} . $$

*Twenty independent coins.* When the deviations of the coins from 5.000 g are independent of each other, the standard uncertainties add in squares, as in @eq:msr-u-difference, and the stack has
$$ \sqrt{20} \times 0.20\ \mathrm{g}/\sqrt{3} = \qty{0.52}{g} . $$

*Twenty coins with one shared deviation.* Coins from one batch struck with the same worn die, or worn by the same years in circulation, can all share one deviation. Then the deviations are fully correlated and add in a line:
$$ 20 \times 0.20\ \mathrm{g}/\sqrt{3} = \qty{2.3}{g} . $$

*Check.* The truth lies between the two cases, and the covariance of the coins decides where (Chapter 7). Both values are below the 4 g of the worst case, as they must be. The lesson for the lab: take new coins from different rolls or years, so that the independent case is the fair one. The stack of 20 is then a reference of 100.0 g with a standard uncertainty of about 0.5 g.
:::

::: check chk:msr-traceability
1. A thermometer has a certificate from a calibration laboratory, but the laboratory's own reference thermometer was never calibrated. Is a reading of the thermometer traceable to the SI? Why?
2. A chain has three comparisons with independent standard uncertainties of 0.01 g, 0.05 g and 0.3 g. Find the standard uncertainty at the bottom. Which comparison would you improve first?
3. Why do coins worn by years in pockets make a worse reference than new coins, even when their mean mass is known?
:::

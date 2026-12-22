---
title: "Lab: the density of a coin"
---

What is a coin made of? Its density tells you, and a kitchen scale and a caliper are enough to find it. You weigh a stack of ten coins. Then you read the diameter of a coin and the height of the stack with the same caliper (@fig:cov-lab-setup). Because one caliper reads both lengths, its error enters both, and the budget needs a covariance. The result holds a surprise too: a gap that no line of the budget explains.

::: figure fig:cov-lab-setup {fig=f2-07-lab-setup width=1}
The set-up of the lab. (a) A stack of ten coins on the pan of a kitchen scale. (b) A caliper closed across one coin to read its diameter $D$. (c) The same caliper closed along the stack to read its height $H$. (d) A coin cut through its middle, not to scale: the raised rim and the relief on the faces stand above the flat field between them.
:::

The stack is a cylinder of mass $m$, diameter $D$ and height $H$, so
$$ \rho = \frac{4m}{\pi D^2 H} . $$ {#eq:cov-coin-density}
Why a stack and not one coin? Ten coins have ten times the mass and ten times the height. So each relative uncertainty is smaller, and the shared offset of the caliper becomes a small part of $H$.

::: lab lab:cov-coin-density (The density of a coin) {kind=home kit=kitchen}
*Goal.* Measure the density of the metal of a coin with a stack of ten coins. Find $u_\mathrm{c}(\rho)$ with and without the covariance of $D$ and $H$, and compare the result with the density of the alloy.

*Kit.* Ten coins of one kind, clean and not bent. A kitchen scale with a display of 0.1 g. A caliper with a display of 0.01 mm, and the maximum error that its maker gives. A flat table.

*Steps.*

1. Close the caliper and read its zero. Note the maker's maximum error, and treat it as one error, the same in every reading of this lab.
2. Weigh the stack of ten coins. Look up or guess the calibration of the scale; a kitchen scale is often within 0.5 percent.
3. Read the diameter of five of the coins, each across a different direction.
4. Stack the ten coins on the table with their edges in line. Read the height of the stack with the jaws across its full width. Take the stack apart, restack it, and read again, for five readings in all.
5. Find the mean and $s$ of the diameters and of the heights, and $u$ of each mean.
6. Add the caliper error to each length as a shared term, and find $u(D)$, $u(H)$ and $u(D, H)$ by @eq:cov-shared.
7. Find $\rho$ and $u_\mathrm{c}(\rho)$ by @eq:cov-power, with the cross term and without it.

::: safety
Wash your hands after you handle coins. The jaws of a caliper are sharp; close them gently. Keep coins away from small children, who can swallow them.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were made for coins of 5.000 g, 21.21 mm across and 1.95 mm thick at the rim. The alloy is 75 percent copper and 25 percent nickel. The scale is within 0.5 percent and displays 0.1 g. The caliper is within $\pm\qty{0.02}{mm}$ and displays 0.01 mm.

Start with the mass. The scale reads $m = \qty{50.0}{g}$. Its calibration gives $u_\mathrm{r} = 0.5/\sqrt{3} = 0.2887$ percent, or 0.1443 g, and its display $0.05/\sqrt{3}\ \mathrm{g} = \qty{0.0289}{g}$. So $u(m) = \qty{0.1472}{g}$ and $u_\mathrm{r}(m) = 0.2944$ percent. The lengths take more work. Here are their readings, in mm:

| Input | Readings | Mean | $s$ | $s/\sqrt{5}$ |
| --- | --- | --- | --- | --- |
| $D$ | 21.20, 21.21, 21.22, 21.20, 21.21 | 21.208 | 0.0084 | 0.0037 |
| $H$ | 19.52, 19.47, 19.55, 19.49, 19.51 | 19.508 | 0.0303 | 0.0136 |

Each length has three terms: the scatter, the caliper error $u_0 = 0.02/\sqrt{3}\ \mathrm{mm} = \qty{0.011547}{mm}$, and the display, $0.005/\sqrt{3}\ \mathrm{mm} = \qty{0.0028868}{mm}$. Together they give $u(D) = \qty{0.012477}{mm}$ and $u(H) = \qty{0.018046}{mm}$. Only the caliper error is common to both lengths. So $u(D, H) = u_0^2 = \qty{1.3333e-4}{mm^2}$, and $r(D, H) = 0.592$.

The density is $\rho = 4 \times 50.0/(\pi \times 21.208^2 \times 19.508)\ \mathrm{g/mm^3} = 7.2555$ g/cm³. The terms of $u_\mathrm{r}^2(\rho)$ by @eq:cov-power, in percent squared:

| Term | Value |
| --- | --- |
| $m$ | 0.08667 |
| $D$, power $-2$ | 0.01384 |
| $H$, power $-1$ | 0.00856 |
| $D$ and $H$, cross term | 0.01289 |
| Total without the cross term | 0.10907 |
| Total with it | 0.12196 |

So $u_\mathrm{r}(\rho)$ is 0.3303 percent without the covariance and 0.3492 percent with it. The covariance adds 5.7 percent. The result is $\rho = 7.256$ g/cm³ with $u_\mathrm{c}(\rho) = 0.025$ g/cm³. @fig:cov-lab-results shows the budget and the result.

::: figure fig:cov-lab-results {fig=f2-07-lab-results width=1}
The simulated readings and the result of the lab. (a) The five diameters and the five heights of the stack as dots, each about its mean, in mm. (b) The terms of $u_\mathrm{r}^2(\rho)$ in percent squared as bars: the mass 0.087, the diameter 0.014, the height 0.009 and the cross term 0.013. (c) The density, 7.256 g/cm³, with an error bar of $\pm u_\mathrm{c}$, and the density of the alloy near 8.9 g/cm³ as a dashed line.
:::

## What the budget says

Why did the covariance add only 5.7 percent? Because the scale dominates: its calibration is 68 percent of the variance. Among the lengths, the covariance matters much more. The terms of the two lengths give $u_\mathrm{r} = 0.150$ percent without it and 0.188 percent with it, 26 percent more. With a better scale, you would see that difference in the result. The stack keeps it small. For one coin, the shared offset was 0.59 percent of the thickness, and the cross term added 15 percent to $u_\mathrm{c}$ (@ex:cov-coin).

Now compare. The result is 7.26 g/cm³ with $u_\mathrm{c} = 0.025$ g/cm³, but the alloy of copper and nickel has a density near 8.9 g/cm³. The gap is 1.6 g/cm³, 65 times $u_\mathrm{c}$. No input of the budget can explain it. So where is the error? In the model: a coin is not a cylinder. Its rim and the relief on its faces stand above the field, so the stack is taller than the metal in it (@fig:cov-lab-setup, panel d). The volume $\pi D^2 H/4$ counts the air between the coins as metal. That is a systematic error of the model, and Chapter 12 measures it.

::: check chk:cov-lab
1. Find the contribution of the calibration of the scale to $u_\mathrm{c}(\rho)$, in g/cm³.
2. Why is the cross term positive here?
3. How thick a layer of air between each pair of coins, on average, would explain the gap between 7.26 and 8.9 g/cm³?
:::

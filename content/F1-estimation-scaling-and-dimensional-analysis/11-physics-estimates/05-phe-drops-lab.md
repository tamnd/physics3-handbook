---
title: "Lab: weighing drops"
---

Tate's law of @sec:phe-capillary gives the mass of a drop from the radius of the tip and the surface tension. One drop is too light for a kitchen scale, but 100 drops are not. In this lab you weigh drops of water and of soapy water from one dropper. You test the law, the ratio of the two surface tensions and the size of a drop against $\ell_\mathrm{c}$.

::: lab lab:phe-drop-mass (Weighing drops) {kind=home kit=kitchen}
*Goal.* Find the mass of one drop of water and of one drop of soapy water from the same tip. Compare each with Tate's law, and compare the ratio of the two masses with the ratio of the surface tensions.

*Kit.* A dropper, best of glass, or a syringe of 5 mL or 10 mL without a needle. A kitchen scale; a scale that reads 0.01 g is better than one that reads 1 g. A small cup, a glass of water, washing-up liquid, a ruler or a caliper.

*Steps.*

1. Measure the outer diameter of the tip with the ruler or the caliper, and halve it to get $r$. Water wets glass to the outer edge of the tip. On a plastic tip the drop can hang from a smaller ring, so note the kind of tip.
2. Put the cup on the scale and set the scale to zero, as in @fig:phe-lab-setup.
3. Fill the dropper with water. Hold it upright over the cup, and press it slowly, so that the drops form one at a time, about one each second.
4. Count 100 drops into the cup. Read the scale.
5. Empty and dry the cup, and do steps 2 to 4 two more times.
6. Mix one drop of washing-up liquid into a glass of water. Rinse the dropper with this soapy water, and do steps 2 to 5 with it.
7. Divide each reading by 100. Find the mean and the spread of the three values for each liquid.

::: safety
Washing-up liquid is not for eating or drinking. Wash the dropper well after the lab, and do not use it for medicine or food.
:::
:::

::: figure fig:phe-lab-setup {fig=f1-11-lab-setup width=0.8}
The set-up of @lab:phe-drop-mass. A dropper is held upright over a cup on a kitchen scale, and drops fall into the cup one at a time. The inset shows the tip, with its outer radius $r$. Not to scale.
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured, so use your own. They come from a glass tip with an outer diameter of 2.6 mm. The drops have 0.62 of the mass of Tate's law for water, and 0.64 for soapy water, with a small scatter written by hand. The scale reads to 0.01 g.

| Liquid | Run 1 (g) | Run 2 (g) | Run 3 (g) | One drop (mg) |
| --- | --- | --- | --- | --- |
| water | 3.71 | 3.82 | 3.75 | $37.6 \pm 0.3$ |
| soapy water | 1.58 | 1.63 | 1.60 | $16.0 \pm 0.15$ |

The value after each $\pm$ is the standard error of the mean of the three runs, divided by 100. The spread of the runs, up to about 0.05 g, is up to five times the step of the scale. So the count of the drops and the speed of the dropper matter more than the scale.

Tate's law with $r = \qty{1.3}{mm}$ gives $2\pi r\gamma/g = \qty{60.6}{mg}$ for water and 25.0 mg for soapy water with $\gamma = \qty{0.030}{N/m}$. @fig:phe-lab-data compares them with the readings. Both real drops are lighter, by the factors 0.62 and 0.64. This is the part of the drop that stays on the tip when the neck breaks, as @sec:phe-capillary said. The factor is nearly the same for the two liquids, so it drops out of their ratio.

::: figure fig:phe-lab-data {fig=f1-11-lab-data width=0.8}
The mass of one drop of water and of soapy water from the simulated readings of this section, against the surface tension of the liquid. Each dot is the mean of three runs of 100 drops, with a bar of one standard error. The dashed line is Tate's law for the tip of radius 1.3 mm, and the solid line is 0.62 times Tate's law.
:::

The ratio of the masses is
$$ \frac{\qty{16.0}{mg}}{\qty{37.6}{mg}} = 0.426 \pm 0.005 . $$
By Tate's law it is the ratio of the surface tensions, $0.030/0.0728 = 0.41$. With $\gamma = \qty{0.0728}{N/m}$ for water, the readings give $\gamma = \qty{0.031}{N/m}$ for the soapy water. This is the **drop weight method** of measuring a surface tension. You compare a liquid with water from the same tip, and the unknown factor drops out.

Last, the size. A drop of 37.6 mg of water has a volume of $\qty{37.7}{mm^3}$. As a ball it has the radius 2.08 mm, a little less than $\ell_\mathrm{c} = \qty{2.7}{mm}$. A drop that hangs from a tip is held by its surface, so it cannot grow much past the capillary length.

## What your own drops may give

A plastic dropper often gives lighter drops than its outer radius says, because water does not wet the plastic to the outer edge. Then the radius in Tate's law is smaller, and you can find it from your drops of water. Soapy water can give heavier drops than its surface tension at rest says. The soap needs some time to reach a new surface. A drop that forms in one second can have a surface tension above 0.03 N/m. Let the drops form more slowly and see if the mass falls. A larger tip gives larger drops, nearly in proportion to $r$, as @exr:phe-tate-fit shows.

::: check chk:phe-drops-lab
1. 100 drops of a liquid weigh 2.45 g. Find the mass of one drop.
2. From the same tip, drops of water have 37.6 mg and drops of a second liquid 23.0 mg. Find the surface tension of the second liquid, if its density is near that of water.
3. Why is the ratio of the two masses a better test of Tate's law than each mass by itself?
:::

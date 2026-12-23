---
title: Drops and the capillary length
---

A small drop of water on a waxed table is a round bead. A large one is a flat puddle a few millimetres thick, however much water you pour in. Between the two lies one length of the liquid, set by the balance of its surface and its weight. This section finds that length and uses it for drops, puddles, insects and the drop that falls from a dropper.

## A force on each length of edge

The surface of a liquid pulls along itself. Cut it along a line of length $L$ in your mind. The surface on one side pulls the other side with a force
$$ F = \gamma L , $$ {#eq:phe-tension-force}
at right angles to the line and along the surface. The [[surface-tension>]] $\gamma$ is this force per length, in $\unit{N/m}$. For water at 20 °C it is $\qty{0.0728}{N/m}$, and with washing-up liquid in the water it falls to about $\qty{0.03}{N/m}$. The same number is also the energy per area of the surface, in $\unit{J/m^2}$, because $\unit{N/m} = \unit{J/m^2}$. M5 Fluid Mechanics treats the surface with its curvature in full. Here you need only @eq:phe-tension-force.

## Surface against weight

A drop of size $L$ has a weight of about $\rho g L^{3}$, and its surface pulls with about $\gamma L$. The surface wins for a small drop, and the weight for a large one, because $L^{3}$ grows faster than $L$. The ratio of the two is the **Bond number**,
$$ \mathrm{Bo} = \frac{\rho g L^{2}}{\gamma} . $$ {#eq:phe-bond}
It is a group of the kind that Chapter 5 found, with no unit. It is 1 at the [[capillary-length>]],
$$ \ell_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}} . $$ {#eq:phe-capillary-length}
For water $\ell_\mathrm{c} = \qty{2.7}{mm}$, and for mercury 1.9 mm, as B1 finds. With it the Bond number is $(L/\ell_\mathrm{c})^{2}$. A drop of 1 mm has $\mathrm{Bo} = 0.13$, and a drop of 1 cm has $\mathrm{Bo} = 13$.

@fig:phe-drops shows the change of shape. Each drop is scaled to one width, so only its shape changes. At $\mathrm{Bo} = 0.03$ the surface holds the drop into a part of a sphere. At $\mathrm{Bo} = 54$ the top is flat, and only the edge, about $\ell_\mathrm{c}$ wide, is curved. @fig:phe-height gives the height against the half width. A small drop grows in height with its width. A wide puddle stops at a thickness of about $2\ell_\mathrm{c}\sin(\theta/2)$, which is 4.3 mm on wax [@degennes2004].

::: figure fig:phe-drops {fig=f1-11-drops width=1 interactive=phe-drop-shape}
Drops of water on wax, with the contact angle 105°, from the equation of Young and Laplace. Their half widths are 0.5 mm, 2 mm, 5 mm and 20 mm, and each drop is scaled to the same width. The Bond number of each half width is under it. The smallest drop is a part of a sphere, and the largest is a flat puddle.
:::

::: figure fig:phe-height {fig=f1-11-height width=0.8}
The height of a drop of water on wax against its half width, on log axes, from the same solutions. The dashed line is a part of a sphere, and the dotted line is the thickness of a wide puddle, 4.3 mm. The curve turns from one to the other near the capillary length, 2.7 mm. A wide drop is a little higher than the puddle, and comes down to it slowly. The four dots are the drops of @fig:phe-drops.
:::

## Insects on water

A pond skater stands on water. Its legs press small dents into the surface, and the surface pulls up on each side of each leg. With all its legs in contact over a length $L$, the force of the surface can be as large as $2\gamma L$. @fig:phe-skater shows a cut across one leg.

::: figure fig:phe-skater {fig=f1-11-skater width=0.8}
A leg of a pond skater on water, in a cut across the leg. The leg presses a dent into the surface. On each side the surface pulls with the force $\gamma$ per length along the leg. The upward parts of the two pulls carry the weight.
:::

::: example ex:phe-skater (A pond skater on water)
A pond skater has a mass of 10 mg, and its legs touch the water over 4 cm in all. Can the surface carry it?

*Inputs.* $m = \qty{1e-5}{kg}$, $L = \qty{0.04}{m}$, $\gamma = \qty{0.0728}{N/m}$, $g = \qty{9.8}{m/s^2}$. These are round values for an estimate.

*The forces.* The weight is $mg = \qty{9.8e-5}{N}$. The surface can give at most $2\gamma L = \qty{5.8e-3}{N}$.

*The ratio.* $2\gamma L/(mg) = 59$, so the surface carries the skater with room to spare.

*Check.* The weight grows as the cube of the size and the force as the size. An animal 10 times longer, with the same shape, has a ratio 100 times smaller, about 0.6, and sinks. For a person the ratio is about $10^{-4}$.
:::

## The drop that falls from a dropper

A drop grows at the tip of a dropper until its weight is larger than the pull of the surface around the tip. With the tip of radius $r$, the surface pulls up along the length $2\pi r$, so the drop falls when
$$ m g = 2\pi r \gamma . $$ {#eq:phe-tate}
This is **Tate's law** [@tate1864]. Tate weighed drops from tubes of different widths, and found that their weight was in proportion to the width of the tube. @fig:phe-dropper shows the two forces on the drop.

::: figure fig:phe-dropper {fig=f1-11-dropper width=0.8}
A drop hangs from the tip of a dropper of radius $r$. The surface pulls up all around the tip with the force $\gamma$ per length, $2\pi r\gamma$ in all, and the weight $mg$ pulls down. The drop falls when the weight is the larger.
:::

::: example ex:phe-tate (The mass of a drop from a dropper)
Find the mass of a drop of water that falls from a tip of radius 1 mm, and its radius as a ball.

*Inputs.* $r = \qty{1e-3}{m}$, $\gamma = \qty{0.0728}{N/m}$, $g = \const{g}$, $\rho = \qty{998}{kg/m^3}$.

*The mass.* By @eq:phe-tate, $m = 2\pi r\gamma/g = \qty{4.7e-5}{kg}$, or 0.047 g, about 50 mg.

*The size.* The volume is $m/\rho = \qty{4.7e-8}{m^3}$, and a ball of this volume has the radius $(3V/(4\pi))^{1/3} = \qty{2.2}{mm}$.

*Check.* The radius of the drop is near $\ell_\mathrm{c}$. This is not by chance: @eq:phe-tate gives $V = 2\pi r \ell_\mathrm{c}^{2}$, so a drop from a narrow tip is a little smaller than $\ell_\mathrm{c}$ and grows as $r^{1/3}$. Soapy water, with $\gamma = \qty{0.03}{N/m}$, gives drops of 0.41 times this mass.
:::

Real drops are lighter than @eq:phe-tate says, often by a third or more. When the neck breaks, a part of the hanging drop stays on the tip. The law gives the right order of magnitude and the right ratios. Two liquids from the same tip give drops in the ratio of their surface tensions, as long as their densities are near. The lab at the end of this chapter tests this.

::: check chk:phe-capillary
1. Find the Bond number of a raindrop of radius 1 mm and of a puddle 10 cm wide.
2. On the Moon, $g$ is a sixth of ours. Find the capillary length of water there.
3. By Tate's law, by what factor does the mass of a drop change when the radius of the tip is halved?
:::

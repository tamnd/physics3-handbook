---
title: Pressure in drops and bubbles
---

Blow a soap bubble on the end of a straw, then take the straw from your lips and hold its open end near your cheek. You feel a faint wind, and the bubble shrinks until only a flat film is left across the end of the straw. Nobody squeezes the bubble. Its own surface does, and to squeeze the air out the surface must hold the air inside at a pressure above that of the room. How large is this extra pressure, and why does it matter so much more for small drops than for large ones?

## The balance of half a drop

Take a drop of water of radius $R$, small enough to be a sphere. Cut it in your mind along a plane through its centre, and look at the forces on the upper half (@fig:srf-half-drop). The water inside is at the pressure $p_\mathrm{in}$, and the air outside at $p_\mathrm{out}$. On the round outer face the air pushes inwards. On the flat face of the cut the lower half pushes up with $p_\mathrm{in}$.

::: figure fig:srf-half-drop {fig=b1-08-half-drop width=0.7}
The upper half of a drop of radius $R$. The pressure step $\Delta p = p_\mathrm{in} - p_\mathrm{out}$ pushes it up over the flat area $\pi R^2$ of the cut. The surface pulls it down along the circle of the cut, with $\gamma$ on each metre of the length $2\pi R$. The two forces balance.
:::

A pressure that is the same all over a closed surface gives no net force. So the push of the air on the curved face, added up, is the same as a push of $p_\mathrm{out}\,\pi R^2$ down on the flat face. What is left is the step $\Delta p = p_\mathrm{in} - p_\mathrm{out}$ on the flat area. It pushes the upper half up with the force $\Delta p\,\pi R^2$. The surface holds the two halves together. Along the circle of the cut, of length $2\pi R$, it pulls the upper half down with $\gamma$ on each metre. The half is at rest, so $\Delta p\,\pi R^2 = 2\pi R\,\gamma$, and
$$ \Delta p = \frac{2\gamma}{R} . $$ {#eq:srf-laplace}

::: definition def:srf-laplace-pressure (Laplace pressure)
The **Laplace pressure** is the step in pressure across a curved surface of a liquid. The pressure is higher on the inner side of the curve, the side where its centre lies. For a sphere of radius $R$ it is $\Delta p = 2\gamma/R$, as in @eq:srf-laplace.
:::

A soap bubble differs from a drop in one way: its film has two surfaces, an outer one and an inner one, close together. Each gives the step $2\gamma/R$, so the air inside a bubble is above the air outside by
$$ \Delta p = \frac{4\gamma}{R} . $$ {#eq:srf-bubble}
Young in 1805 and Laplace in 1806 found this law for any curved surface [@young1805; @laplace1806]. A surface that curves with the radius $R_1$ one way and $R_2$ the other way gives $\gamma(1/R_1 + 1/R_2)$, which is $2\gamma/R$ for a sphere.

::: example ex:srf-drop-bubble (A drop and a bubble)
Find the pressure step across the surface of a drop of water of radius $\qty{1.0}{mm}$ at $\qty{20}{°C}$. Then find the step inside a soap bubble of radius $\qty{1.0}{cm}$ with $\gamma = \qty{0.0370}{N/m}$.

*Estimate.* For the drop, $\gamma/R$ is a few hundredths of a newton for each metre over a thousandth of a metre. That is some tens of pascals. The factor 2 makes it about a hundred.

*Solution.* By @eq:srf-laplace, the drop has
$$ \Delta p = \frac{2 \times \qty{0.0727}{N/m}}{\qty{1.0e-3}{m}} = \qty{145}{Pa} . $$
By @eq:srf-bubble, the bubble has
$$ \Delta p = \frac{4 \times \qty{0.0370}{N/m}}{\qty{0.010}{m}} = \qty{14.8}{Pa} . $$

*Check.* The step in the drop is the pressure under $\qty{1.48}{cm}$ of water, and the step in the bubble is about ten times smaller. Both are tiny next to the pressure of the air, $\const{atm}$, yet these $\qty{14.8}{Pa}$ are enough to push the breath you feel from the straw.
:::

The step grows as $1/R$, so small drops are squeezed hard. A drop of fog with a radius of $\qty{10}{µm}$ has a step of $\qty{14.5}{kPa}$, a seventh of an atmosphere. A bubble of steam with a radius of a micrometre needs about one more atmosphere inside to stay open. This is why boiling water needs scratches and specks to start its bubbles (@sec:bol-boiling-point).

## Two bubbles joined

Blow two soap bubbles of different sizes on the two ends of one tube, with a tap in the middle. Then open the tap. You might expect the air to flow until the two are the same size. It does the opposite. The small bubble shrinks, and the large one grows (@fig:srf-two-bubbles).

::: figure fig:srf-two-bubbles {fig=b1-08-two-bubbles width=0.85 interactive=srf-bubbles}
Two soap bubbles on the ends of one tube. Before: radii $\qty{1}{cm}$ and $\qty{2}{cm}$, with the pressure steps $\qty{14.8}{Pa}$ and $\qty{7.4}{Pa}$ by @eq:srf-bubble, with $\gamma = \qty{0.0370}{N/m}$. The arrow shows the air flowing from the small bubble to the large one when the tap opens. After: the small bubble has become a flat cap, curved with the same radius as the large bubble. In the moving figure, sliders set the two radii, and the arrow points from the smaller bubble to the larger.
:::

@eq:srf-bubble explains it. The bubble of $\qty{1}{cm}$ has a step of $\qty{14.8}{Pa}$, and the bubble of $\qty{2}{cm}$ only $\qty{7.4}{Pa}$. Air flows from high pressure to low, so it leaves the small bubble. As the small bubble loses air, its radius falls and its pressure rises further, so it empties faster. The flow stops only when the small bubble has shrunk to a cap on the end of its tube. The cap then curves with the same radius as the large bubble. Then the two pressures are equal.

The same instability lies in wait for any set of small sacs that share air. Your lungs hold millions of tiny air sacs lined with a film of water, and the small ones would empty into the large ones. A soap made by the lungs themselves lowers the surface tension of the film, more where the sac is small, and keeps them all open.

## Gravity against the surface

Why are small drops round while large puddles are flat? Two pressures compete in a drop that rests on a table. The surface squeezes with the Laplace pressure $2\gamma/R$, and it tries to make the drop a sphere. Gravity adds the pressure $\rho g h$ at the depth $h$ under the top of the drop, and it tries to spread the water flat. For a drop of size $R$ the first goes as $1/R$, and the second as $R$. They are of the same size when $R^2$ is of the size of $\gamma/(\rho g)$. This sets a length.

::: definition def:srf-capillary-length (Capillary length)
The **capillary length** of a liquid of density $\rho$ and surface tension $\gamma$ is
$$ \ell_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}} . $$ {#eq:srf-capillary-length}
Drops much smaller than $\ell_\mathrm{c}$ are shaped by the surface and are nearly round. Drops much larger than $\ell_\mathrm{c}$ are shaped by gravity and lie flat.
:::

::: example ex:srf-capillary-lengths (Water and mercury)
Find the capillary length of water at $\qty{20}{°C}$, with $\rho = \qty{998.2}{kg/m^3}$, and of mercury, with $\rho = \qty{13600}{kg/m^3}$ and $\gamma = \qty{0.465}{N/m}$.

*Estimate.* For water, $\gamma/(\rho g)$ is about $0.07/10^4 = \qty{7e-6}{m^2}$. Its square root is between 2 and 3 millimetres.

*Solution.* By @eq:srf-capillary-length, for water
$$ \ell_\mathrm{c} = \sqrt{\frac{\qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{2.72e-3}{m} = \qty{2.72}{mm} , $$
and for mercury
$$ \ell_\mathrm{c} = \sqrt{\frac{\qty{0.465}{N/m}}{\qty{13600}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{1.87}{mm} . $$

*Check.* Mercury pulls 6.4 times as hard as water, but it is 13.6 times as dense, so its capillary length is shorter. A drop of mercury of $\qty{2}{mm}$ already sags.
:::

How far a drop is from round depends on the square of its size over $\ell_\mathrm{c}$. A drop of water of radius $\qty{0.1}{mm}$ has $(R/\ell_\mathrm{c})^2 = 0.0013$, and its weight changes its shape by about a tenth of a percent. At $\qty{1}{mm}$ the ratio is 0.13, and the drop is slightly flattened. At $\qty{1}{cm}$ the ratio is 13, and gravity has won. @fig:srf-drop-size shows the whole range.

::: figure fig:srf-drop-size {fig=b1-08-drop-size width=1 interactive=srf-drop-size}
Drops of water on wax, from a bead of radius $\qty{0.1}{mm}$ to a puddle $\qty{10}{cm}$ wide. Each panel has its own scale bar. The capillary length $\ell_\mathrm{c} = \qty{2.72}{mm}$ is marked. Drops well below $\ell_\mathrm{c}$ are round, drops near it sag, and drops well above it are flat puddles of one thickness. In the moving figure, a slider sets the radius of the drop from $\qty{0.1}{mm}$ to $\qty{10}{cm}$, and the shape changes from round to flat.
:::

A puddle that is much wider than $\ell_\mathrm{c}$ does not get thicker when you pour in more water. It spreads, and its thickness stays a few millimetres. At its edge the surface curves over with a radius near $\ell_\mathrm{c}$, so its thickness is a small multiple of $\ell_\mathrm{c}$, as @sec:srf-capillary-rise finds. Gravity sets this scale too. On the Moon, where $g$ is a sixth of ours, the capillary length of water is $\qty{6.71}{mm}$, and drops stay round up to larger sizes. In a space station drops of any size float as balls.

::: check chk:srf-pressure-in-drops
1. Find the Laplace pressure in a drop of water of radius $\qty{0.50}{mm}$ at $\qty{20}{°C}$.
2. Two soap bubbles of radii $\qty{2}{cm}$ and $\qty{5}{cm}$ are joined. Which one grows, and what is the pressure step in each at the start, with $\gamma = \qty{0.0370}{N/m}$?
3. By @eq:srf-capillary-length, does hot water have a longer or a shorter capillary length than cold water? Use @tbl:srf-gamma and take the density as the same.
:::

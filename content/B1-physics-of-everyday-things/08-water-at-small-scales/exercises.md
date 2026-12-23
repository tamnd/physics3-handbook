---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless a problem gives other values, take $g = \qty{9.81}{m/s^2}$, and for water at $\qty{20}{°C}$ take $\gamma = \qty{0.0727}{N/m}$ and $\rho = \qty{998.2}{kg/m^3}$. Take the contact angle of water on clean glass as zero.

## Surface tension

::: exercise exr:srf-ring (Pulling a ring out of water) {level=1 kind=computation}
A thin wire ring of radius $\qty{2.0}{cm}$ hangs flat from a balance and touches the surface of water at $\qty{20}{°C}$ (@fig:srf-exr-ring). As the balance lifts the ring, a film of water clings to it along the inside and the outside of the wire. (a) Find the largest pull of the film on the ring, reached as the film is about to tear. (b) The ring has a mass of $\qty{3.0}{g}$. What force does the balance read at that moment?
:::

::: figure fig:srf-exr-ring {fig=b1-08-exr-ring width=0.7}
A wire ring of radius $R$ lifted from water by a balance. The film of water clings to the ring along its inner and its outer edge. As it is about to tear, it pulls the ring down with the force $F$. The drawing is not to scale.
:::

::: exercise exr:srf-needle (A floating needle) {level=2 kind=computation}
A steel sewing needle is $\qty{4.0}{cm}$ long and $\qty{0.80}{mm}$ thick, and steel has the density $\qty{7850}{kg/m^3}$. Take the needle as a cylinder. (a) Find its weight. (b) The surface of water at $\qty{20}{°C}$ can pull up along both long sides of the needle with at most $\gamma$ on each metre. Find this largest pull. (c) What is the thickest steel needle that could float by this bound? Show that the answer does not depend on the length of the needle.
:::

::: exercise exr:srf-bubble-energy (The energy of a soap bubble) {level=1 kind=computation}
A soap bubble of radius $\qty{5.0}{cm}$ is made of soap water with $\gamma = \qty{0.0370}{N/m}$. (a) How much surface does its film have? Count both sides. (b) Use @eq:srf-energy to find the energy stored in its surface. (c) To what height would this energy lift a mass of $\qty{1.0}{g}$?
:::

::: exercise exr:srf-temperature (Hot water in a tube) {level=2 kind=data}
Use the extract `water-surface.csv` of the data set `water-properties` [@lemmon2026]. (a) Read the surface tension and the density of water at $\qty{20}{°C}$ and at $\qty{60}{°C}$. Give the surface tension to three significant figures and the density to four. (b) Find the capillary length at both temperatures. (c) A clean glass tube of inner radius $\qty{0.50}{mm}$ stands in the water. By what percent does the rise at $\qty{60}{°C}$ differ from the rise at $\qty{20}{°C}$?
:::

## Pressure in drops and bubbles

::: exercise exr:srf-fog (Fog and rain) {level=1 kind=computation}
(a) Find the Laplace pressure in a drop of fog of radius $\qty{10}{µm}$ and in a raindrop of radius $\qty{1.0}{mm}$, both at $\qty{20}{°C}$. (b) What fraction of the pressure of the air, $\const{atm}$, is the step in the drop of fog?
:::

::: exercise exr:srf-bubble-pair (Two bubbles on one tube) {level=2 kind=computation}
Two soap bubbles of radii $\qty{1.0}{cm}$ and $\qty{3.0}{cm}$, with $\gamma = \qty{0.0370}{N/m}$, sit on the two ends of one tube with a closed tap. (a) Find the pressure step inside each. (b) The tap opens. Which way does the air flow, and why does the flow speed up? (c) When does the flow stop?
:::

::: exercise exr:srf-capillary-lengths (Capillary lengths) {level=1 kind=computation}
(a) Find the capillary length of glycerin, with $\gamma = \qty{0.0631}{N/m}$ and $\rho = \qty{1260}{kg/m^3}$. (b) Find the capillary length of water at $\qty{20}{°C}$ on the Moon, where $g = \qty{1.62}{m/s^2}$. (c) What happens to $\ell_\mathrm{c}$ in a space station in orbit, and what does this mean for the shape of drops there?
:::

::: exercise exr:srf-laplace-energy (The Laplace pressure from energy) {level=3 kind=derivation}
A drop of radius $R$ has the pressure step $\Delta p$ across its surface. Let it grow by $\mathrm{d}R$, as if a pump pushed liquid into it against $\Delta p$. (a) Find the work $\Delta p\,\mathrm{d}V$ done on the drop. (b) Find the energy $\gamma\,\mathrm{d}A$ of the new surface. (c) Set the two equal and find $\Delta p$. (d) Do the same for a soap bubble, and show that you get @eq:srf-bubble.
:::

## Capillary rise

::: exercise exr:srf-hair-tube (A tube as thin as a hair) {level=1 kind=computation}
(a) How high does water at $\qty{20}{°C}$ climb in a clean glass tube of inner radius $\qty{0.10}{mm}$? (b) How high does soap water climb in the same tube, with $\gamma = \qty{0.0370}{N/m}$, the density of water and a contact angle of zero?
:::

::: exercise exr:srf-mercury (Wax and mercury) {level=2 kind=computation}
(a) A glass tube of inner radius $\qty{0.50}{mm}$ is coated inside with paraffin wax and stands in water at $\qty{20}{°C}$. Use @tbl:srf-contact to find where the water inside stands. (b) A clean glass tube of inner radius $\qty{1.0}{mm}$ stands in mercury, with $\gamma = \qty{0.465}{N/m}$ and $\rho = \qty{13600}{kg/m^3}$. Where does the mercury inside stand? (c) Sketch the meniscus in each tube.
:::

::: exercise exr:srf-plates (A coin between two plates) {level=2 kind=computation}
(a) Two clean glass plates stand in water at $\qty{20}{°C}$ with a gap of $\qty{0.20}{mm}$ between them. How high does the water rise? (b) The plates now touch along one vertical edge, and a coin $\qty{2.0}{mm}$ thick holds them apart at $\qty{12}{cm}$ from that edge. Find the product $h x$ of @eq:srf-wedge. (c) How high does the water stand at $\qty{3.0}{cm}$ and at $\qty{6.0}{cm}$ from the edge?
:::

::: exercise exr:srf-tree (Water in a tree of 30 m) {level=2 kind=computation}
A tree is $\qty{30}{m}$ high. (a) By @eq:srf-jurin, what radius of vessel would lift water at $\qty{20}{°C}$ to its top? (b) How high would vessels of radius $\qty{25}{µm}$ lift it? (c) By how much must the pressure of the water at the top be below the pressure at its foot to hold the column up?
:::

::: exercise exr:srf-puddle (How thick is a puddle?) {level=2 kind=computation}
Use @eq:srf-puddle. (a) How thick is a wide puddle of mercury on glass, with $\ell_\mathrm{c} = \qty{1.87}{mm}$ and $\theta_\mathrm{c} = \qty{140}{°}$? (b) How thick is a wide puddle of water at $\qty{20}{°C}$ on silver, with $\theta_\mathrm{c} = \qty{90}{°}$? (c) How much water must you pour on a waxed table to make a round puddle of diameter $\qty{20}{cm}$? Take the puddle thickness as $\qty{4.37}{mm}$.
:::

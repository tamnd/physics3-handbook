---
title: Problems
---

Give each answer with the number of significant figures of the data. Unless a problem gives other values, take $g = \qty{9.81}{m/s^2}$, and for water at $\qty{20}{°C}$ take $\gamma = \qty{0.0727}{N/m}$, $\rho = \qty{998.2}{kg/m^3}$ and $\eta = \qty{1.00e-3}{Pa.s}$. Take the contact angle of water on clean glass as zero.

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

## Slow flows

::: exercise exr:srf-honey-plate (Spreading honey) {level=1 kind=computation}
A flat spatula with a face of $\qty{20}{cm^2}$ slides at $\qty{5.0}{cm/s}$ over a layer of honey $\qty{1.0}{mm}$ thick on a slice of bread (@fig:srf-exr-spatula). Take $\eta = \qty{10}{Pa.s}$ for the honey. (a) Use @eq:srf-viscosity to find the force needed. (b) What force would the same spatula need on a layer of water at $\qty{20}{°C}$? (c) How thick must the layer of honey be for the force to fall to $\qty{0.10}{N}$?
:::

::: figure fig:srf-exr-spatula {fig=b1-08-exr-spatula width=0.7}
A spatula of area $A$ slides at the speed $v$ over a layer of honey of thickness $d$ on a slice of bread. The arrows in the honey show its speed, from zero at the bread to $v$ at the spatula. The drawing is not to scale.
:::

::: exercise exr:srf-viscosity-data (Warm water flows faster) {level=2 kind=data}
The extract `water-surface.csv` of the data set `water-properties` [@lemmon2026] gives the viscosity too. (a) Read the viscosity and the density of water at $\qty{20}{°C}$ and at $\qty{80}{°C}$. (b) By what factor does the viscosity fall between the two? (c) A grain of quartz silt, of density $\qty{2650}{kg/m^3}$, sinks in the water by @eq:srf-terminal. By what factor does it sink faster at $\qty{80}{°C}$ than at $\qty{20}{°C}$?
:::

::: exercise exr:srf-fog-fall (A drop in a cloud) {level=1 kind=computation}
A drop of water in a cloud has the radius $\qty{5.0}{µm}$. Take air at $\qty{20}{°C}$, as in @ex:srf-fog-drop. (a) Find its terminal speed. (b) How long would it take to fall $\qty{1.0}{km}$ in still air? (c) Check that Stokes's law holds.
:::

::: exercise exr:srf-falling-ball (A ball in glycerin) {level=2 kind=computation}
A steel ball of radius $\qty{1.0}{mm}$ and density $\qty{7850}{kg/m^3}$ falls through a tall jar of glycerin of density $\qty{1261}{kg/m^3}$ (@fig:srf-exr-ball). Once it has reached its terminal speed, it takes $\qty{9.8}{s}$ to pass between two marks $\qty{10.0}{cm}$ apart. (a) Find its speed. (b) Use @eq:srf-terminal to find the viscosity of the glycerin. (c) Check that Stokes's law holds.
:::

::: figure fig:srf-exr-ball {fig=b1-08-exr-ball width=0.7}
A steel ball of radius $r$ falls at the terminal speed $v_\mathrm{t}$ through a jar of glycerin. Its weight points down, and the buoyancy and the drag point up. Two marks $\qty{10.0}{cm}$ apart on the jar time its fall. The drawing is not to scale.
:::

::: exercise exr:srf-coast (How far does a bacterium coast?) {level=3 kind=derivation}
A small sphere of radius $r$ and density $\rho$ moves at the speed $v$ through a fluid of viscosity $\eta$, with $\mathrm{Re} \ll 1$, and stops pushing. (a) Write its mass and its momentum. (b) Estimate the stopping time $\tau$ as its momentum over the drag of @eq:srf-stokes at the start, and show that $\tau = 2\rho r^2/(9\eta)$. (c) Find $\tau$ and the distance $v\tau$ for a bacterium with $r = \qty{1.0}{µm}$ and $v = \qty{30}{µm/s}$, with the density and the viscosity of water at $\qty{20}{°C}$. (d) Show that the distance divided by the diameter is $\mathrm{Re}/18$, with $\mathrm{Re}$ built with the diameter. What does this say about coasting at low Reynolds number?
:::

## Tea leaves

::: exercise exr:srf-spin-down (A mug of coffee) {level=2 kind=computation}
A mug of radius $\qty{5.0}{cm}$ holds coffee to a depth of $\qty{8.0}{cm}$, stirred to one and a half turns each second (@fig:srf-exr-mug). Take the coffee as water at $\qty{20}{°C}$. (a) Find $\Omega$ and the dip of the surface by @eq:srf-dip. (b) Find the pressure step between the wall and the centre at the bottom. (c) Find the thickness of the slow layer at the bottom, and the spin-down time as in @ex:srf-spin-down. (d) How many times longer would viscosity by itself take?
:::

::: figure fig:srf-exr-mug {fig=b1-08-exr-mug width=0.7}
A mug of radius $R$ cut through its axis, with coffee of depth $H$ that turns at the angular speed $\Omega$. The surface dips at the centre by $\Delta z$, and a slow layer of thickness $\delta$ lies on the bottom. The dip and the layer are not to scale.
:::

::: exercise exr:srf-river-bend (A river in flood) {level=2 kind=computation}
A river $\qty{30}{m}$ wide flows at $\qty{1.5}{m/s}$ round a bend of radius $\qty{100}{m}$ (@fig:srf-exr-bend). (a) By how much does the surface stand higher at the outer bank than at the inner one? (b) In a flood the river flows at $\qty{3.0}{m/s}$. Find the tilt again. (c) On which bank would you look for a beach of sand, and where is the water deepest? Explain with the secondary flow.
:::

::: figure fig:srf-exr-bend {fig=b1-08-exr-bend width=0.7}
A river bend of radius $R$ seen from above, with the width $w$ and the speed $v$ of the water marked. The inner and the outer bank are labelled.
:::

## The lab

::: exercise exr:srf-lab-fit (Your own wedge) {level=2 kind=computation}
A reader repeats the wedge of @sec:srf-plates-lab with a coin $\qty{2.0}{mm}$ thick at $x_0 = \qty{12}{cm}$, as in @exr:srf-plates. The photo gives the heights $h$ at five distances $x$ from the touching edge. They are $\qty{4.0}{cm}$ at $\qty{2}{cm}$, $\qty{2.6}{cm}$ at $\qty{3}{cm}$, $\qty{2.0}{cm}$ at $\qty{4}{cm}$, $\qty{1.4}{cm}$ at $\qty{6}{cm}$ and $\qty{1.0}{cm}$ at $\qty{8}{cm}$. (a) Find the product $h x$ for each reading and its mean $k$. (b) Find $\gamma\cos\theta_\mathrm{c}$. (c) With $\gamma = \qty{0.0727}{N/m}$, what contact angle does the glass have?
:::

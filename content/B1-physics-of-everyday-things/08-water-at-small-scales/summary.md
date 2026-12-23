---
title: Summary
---

*Surface tension.*

- A molecule at the surface has fewer neighbours than one inside, so a surface costs energy. Water keeps its surface as small as it can.
- The surface tension $\gamma$ is the pull of a surface on each metre of a line in it. It is also the energy of each square metre of surface, $W = \gamma\,\Delta A$ (@eq:srf-energy).
- A soap film has two surfaces and pulls a wire of length $\ell$ with $F = 2\gamma\ell$ (@eq:srf-wire), $\qty{3.70}{mN}$ for $\qty{5.0}{cm}$ of wire in soap water.
- Water has $\gamma = \qty{0.0727}{N/m}$ at $\qty{20}{°C}$, falling nearly in a straight line from $\qty{0.0756}{N/m}$ at $\qty{0}{°C}$ to $\qty{0.0589}{N/m}$ at $\qty{100}{°C}$.
- Soap gathers at the surface and lowers $\gamma$ to about half; it also makes films last.

*Pressure in drops and bubbles.*

- The balance of half a drop gives the Laplace pressure $\Delta p = 2\gamma/R$ (@eq:srf-laplace), $\qty{145}{Pa}$ for a drop of water of $\qty{1}{mm}$.
- A soap bubble has two surfaces, so $\Delta p = 4\gamma/R$ (@eq:srf-bubble), $\qty{14.8}{Pa}$ for a bubble of $\qty{1}{cm}$.
- Of two joined bubbles, the small one has the higher pressure and empties into the large one.
- Gravity and the surface are equal at the capillary length $\ell_\mathrm{c} = \sqrt{\gamma/(\rho g)}$ (@eq:srf-capillary-length): $\qty{2.72}{mm}$ for water and $\qty{1.87}{mm}$ for mercury.
- Drops much smaller than $\ell_\mathrm{c}$ are round, and puddles much wider than $\ell_\mathrm{c}$ are flat.

*Capillary rise.*

- The contact angle $\theta_\mathrm{c}$ follows from the balance at the contact line, $\gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c}$ (@eq:srf-young). A liquid wets a solid when $\theta_\mathrm{c} < \qty{90}{°}$.
- A wide puddle has the thickness $e = 2\ell_\mathrm{c}\sin(\theta_\mathrm{c}/2)$ (@eq:srf-puddle), $\qty{4.37}{mm}$ for water on wax.
- Jurin's law $h = 2\gamma\cos\theta_\mathrm{c}/(\rho g r)$ (@eq:srf-jurin) holds for a clean round tube with $r \ll \ell_\mathrm{c}$, at rest: $\qty{2.97}{cm}$ for $r = \qty{0.50}{mm}$.
- Mercury does not wet glass and stands $\qty{1.07}{cm}$ low in a tube of $\qty{0.50}{mm}$.
- Two plates with the gap $d$ lift water to $h = 2\gamma\cos\theta_\mathrm{c}/(\rho g d)$ (@eq:srf-plates); a wedge between plates gives the hyperbola $h x$ = constant (@eq:srf-wedge).
- Vessels of $\qty{25}{µm}$ lift water only $\qty{0.59}{m}$; trees pull water up from the leaves instead.

*Slow flows.*

- Viscosity is the drag between layers of a fluid that slide over one another. Plates of area $A$ a gap $d$ apart, sliding at $v$, need $F = \eta A v/d$ (@eq:srf-viscosity).
- Water has $\eta = \qty{1.00e-3}{Pa.s}$ at $\qty{20}{°C}$, and it falls by a factor of 2.15 by $\qty{60}{°C}$. Honey is ten thousand times as viscous, but only forty percent denser.
- The Reynolds number $\mathrm{Re} = \rho v L/\eta$ (@eq:srf-reynolds) compares the push of the fluid with the viscous drag: $3.0 \times 10^{6}$ for a swimmer, $6.0 \times 10^{-5}$ for a bacterium.
- For $\mathrm{Re} \ll 1$ a sphere feels Stokes's drag $F = 6\pi\eta r v$ (@eq:srf-stokes) and falls at $v_\mathrm{t} = 2(\rho_\mathrm{s} - \rho_\mathrm{f})g r^2/(9\eta)$ (@eq:srf-terminal).
- A drop of fog of $\qty{10}{µm}$ falls at $\qty{1.20}{cm/s}$. A raindrop of $\qty{1}{mm}$ falls at $\qty{6.49}{m/s}$, far below Stokes's law, since its $\mathrm{Re}$ is near 860.

*Tea leaves.*

- The surface of a stirred cup dips at the centre by $\Delta z = \Omega^2 R^2/(2g)$ (@eq:srf-dip), $\qty{3.22}{mm}$ for one turn each second in a cup of $\qty{4.0}{cm}$. The pressure at the wall is higher by $\rho g\,\Delta z$ at every depth.
- The bottom slows a layer $\delta = \sqrt{\nu/\Omega}$ thick (@eq:srf-layer), $\qty{0.40}{mm}$ in the cup. The pressure step pushes this slow water inwards.
- The secondary flow runs inwards along the bottom, up at the centre, out near the top and down the wall. It sweeps the leaves to the centre.
- The loop carries the water through the slow layer. So the cup stops in about $H/\sqrt{\nu\Omega} = \qty{23.9}{s}$, not in the hour that viscosity by itself would need.
- In a river bend the same flow cuts the outer bank and builds a point bar on the inner one. So bends grow into meanders.

*Lab: water between glass plates.*

- Two plates that form a wedge hold water along a hyperbola $h x = k$. The fit gives $\gamma\cos\theta_\mathrm{c} = k\rho g d_0/(2x_0)$.
- Parallel plates with gaps of playing cards give $h = s/d$ and $\gamma\cos\theta_\mathrm{c} = s\rho g/2$.
- The simulated readings give $\qty{0.0621}{N/m}$ and $\qty{0.0613}{N/m}$, which agree. Both lie below $\qty{0.0727}{N/m}$, as for glass with a contact angle near $\qty{32}{°}$.

*Misconceptions.*

- Surface tension is no skin, and small drops are round despite gravity, not because of it.
- Water climbs higher in a narrow tube, and trees do not lift their water by capillary rise.
- Honey is thick from viscosity, not weight, and tea leaves go to the centre on the secondary flow.

## Quantities

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| surface tension | $\gamma$ | $F/(2\ell)$ for a film | $\mathrm{N/m}$ |
| energy of new surface | $W$ | $\gamma\,\Delta A$ | $\mathrm{J}$ |
| Laplace pressure in a drop | $\Delta p$ | $2\gamma/R$ | $\mathrm{Pa}$ |
| pressure step in a soap bubble | $\Delta p$ | $4\gamma/R$ | $\mathrm{Pa}$ |
| capillary length | $\ell_\mathrm{c}$ | $\sqrt{\gamma/(\rho g)}$ | $\mathrm{m}$ |
| thickness of a wide puddle | $e$ | $2\ell_\mathrm{c}\sin(\theta_\mathrm{c}/2)$ | $\mathrm{m}$ |
| height of capillary rise in a tube | $h$ | $2\gamma\cos\theta_\mathrm{c}/(\rho g r)$ | $\mathrm{m}$ |
| height of rise between two plates | $h$ | $2\gamma\cos\theta_\mathrm{c}/(\rho g d)$ | $\mathrm{m}$ |
| viscous force between two plates | $F$ | $\eta A v/d$ | $\mathrm{N}$ |
| Reynolds number | $\mathrm{Re}$ | $\rho v L/\eta$ | 1 |
| Stokes's drag on a sphere | $F$ | $6\pi\eta r v$ | $\mathrm{N}$ |
| terminal speed of a sphere | $v_\mathrm{t}$ | $2(\rho_\mathrm{s} - \rho_\mathrm{f})g r^2/(9\eta)$ | $\mathrm{m/s}$ |
| kinematic viscosity | $\nu$ | $\eta/\rho$ | $\mathrm{m^2/s}$ |
| dip of a stirred cup | $\Delta z$ | $\Omega^2 R^2/(2g)$ | $\mathrm{m}$ |
| thickness of the slow layer | $\delta$ | $\sqrt{\nu/\Omega}$ | $\mathrm{m}$ |
| spin-down time | $\tau$ | $H/\sqrt{\nu\Omega}$ | $\mathrm{s}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\gamma$ | the surface tension of a liquid | @sec:srf-surface-tension |
| $F$ | the force of a film on a wire | @sec:srf-surface-tension |
| $\ell$ | the length of a wire | @sec:srf-surface-tension |
| $\Delta x$ | the distance a wire moves | @sec:srf-surface-tension |
| $\Delta A$ | the new surface | @sec:srf-surface-tension |
| $a$ | the side of the cube that one molecule takes up | @sec:srf-surface-tension |
| $R$ | the radius of a drop or a bubble | @sec:srf-pressure-in-drops |
| $\Delta p$ | the pressure step across a curved surface | @sec:srf-pressure-in-drops |
| $p_\mathrm{in}$, $p_\mathrm{out}$ | the pressures inside and outside a drop | @sec:srf-pressure-in-drops |
| $\ell_\mathrm{c}$ | the capillary length | @sec:srf-pressure-in-drops |
| $\theta_\mathrm{c}$ | the contact angle | @sec:srf-capillary-rise |
| $\gamma_\mathrm{sg}$, $\gamma_\mathrm{sl}$ | the tensions of the faces between solid and gas and between solid and liquid | @sec:srf-capillary-rise |
| $e$ | the thickness of a wide puddle | @sec:srf-capillary-rise |
| $r$ | the inner radius of a tube | @sec:srf-capillary-rise |
| $h$ | the height of capillary rise | @sec:srf-capillary-rise |
| $d$ | the gap between two plates | @sec:srf-capillary-rise |
| $x$ | the distance from the touching edge of two plates | @sec:srf-capillary-rise |
| $d_0$, $x_0$ | the thickness of the coin and its distance from the edge | @sec:srf-capillary-rise |
| $\eta$ | the viscosity of a fluid | @sec:srf-viscosity |
| $v$ | the speed of a plate or of a body in a fluid | @sec:srf-viscosity |
| $A$ | the area of a plate | @sec:srf-viscosity |
| $\mathrm{Re}$ | the Reynolds number | @sec:srf-viscosity |
| $L$ | the size of a body in a fluid | @sec:srf-viscosity |
| $\rho_\mathrm{s}$, $\rho_\mathrm{f}$ | the densities of a sphere and of the fluid around it | @sec:srf-viscosity |
| $v_\mathrm{t}$ | the terminal speed of a sphere | @sec:srf-viscosity |
| $\Omega$ | the angular speed of the water in a cup | @sec:srf-tea-leaves |
| $\Delta z$ | the dip of the surface of a stirred cup | @sec:srf-tea-leaves |
| $\nu$ | the kinematic viscosity | @sec:srf-tea-leaves |
| $\delta$ | the thickness of the slow layer at the bottom | @sec:srf-tea-leaves |
| $H$ | the depth of the water in a cup | @sec:srf-tea-leaves |
| $\tau$ | the spin-down time | @sec:srf-tea-leaves |
| $w$ | the width of a river | @sec:srf-tea-leaves |
| $k$ | the constant of the fitted hyperbola, the product of height and distance | @sec:srf-plates-lab |
| $s$ | the constant of the fit of height against one over the gap | @sec:srf-plates-lab |

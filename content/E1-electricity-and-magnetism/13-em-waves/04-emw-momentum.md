---
title: Momentum and the pressure of light
---

The tail of a comet points away from the Sun, whether the comet moves toward the Sun or away from it. [Kepler]{.idx key="Kepler, Johannes"} saw this in 1619 and guessed that sunlight pushes the tail. For the broad tail of dust he was right. By the equations of Maxwell, a wave carries momentum as well as energy, and a surface that stops the wave feels a push. This section finds the momentum from the force of the wave on a charge. Then it finds the pressure of light on a black sheet, on a mirror, on a [solar sail]{.idx} and on the dust of a [comet]{.idx sub="tail of"}.

## The push of a wave on a charge

::: derivation der:emw-momentum (The momentum of a wave)
The field $\mathbf{E}$ of a wave points across its path, so it can push a charge only from side to side. The push forward must come from something else. To find it, take the plane wave of @sec:emw-plane-waves, with $E_x$ and $B_y = E_x/c$, moving along $+z$. It falls on a material that absorbs it, such as a black sheet. In the material, the field $E_x$ drives a charge $q$, and the collisions of the charge with the atoms around it turn the work of the field into heat. Let $\mathbf{v}$ be the velocity of the charge. The [Lorentz force]{.idx sub="of a wave on a charge"} of Chapter 7 is
$$ \mathbf{F} = q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right) . $$
The magnetic force is at a right angle to $\mathbf{v}$ and does no work, so the power that the wave gives the charge is $P = q\mathbf{E}\cdot\mathbf{v} = qE_xv_x$. $\mathbf{B}$ has only a $y$ component, and $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$ while $\hat{\mathbf{z}}\times\hat{\mathbf{y}} = -\hat{\mathbf{x}}$, so the $z$ component of $\mathbf{v}\times\mathbf{B}$ is $v_xB_y$. With $B_y = E_x/c$,
$$ F_z = qv_xB_y = \frac{qv_xE_x}{c} = \frac{P}{c} . $$
At every moment the push along the wave is the power taken from the wave, divided by $c$. Add up over a time: when the material takes the energy $U$ from the wave, it gains the momentum $U/c$ along the direction of the wave. Momentum is conserved, so the wave had this momentum and gave it up. A wave that carries the energy $U$ carries the momentum
$$ p = \frac{U}{c} $$ {#eq:emw-momentum}
in its direction of travel.
:::

So the push forward comes from the magnetic field of the wave, which acts on the current that its electric field drives. Half a period later $\mathbf{E}$, $\mathbf{v}$ and $\mathbf{B}$ have all turned round, and the push $q\mathbf{v}\times\mathbf{B}$ points the same way as before (@fig:emw-charge-push). The energy per volume of a wave is $u$, so its momentum per volume is $u/c$. Volume R1, Special Relativity, finds the same relation $E = pc$ for a particle with no mass, and Volume Q1 uses it for the particles of light.

::: figure fig:emw-charge-push {fig=e1-13-charge-push width=1}
A wave moves to the right through a material that absorbs it. Its field $\mathbf{E}$ drives a charge $q$ along $\mathbf{E}$ with the velocity $\mathbf{v}$, and the magnetic field of the same wave pushes the moving charge with $q\mathbf{v}\times\mathbf{B}$. (a) and (b) are half a period apart. Look at the direction of the push in the two pictures.
:::

## Radiation pressure

The **radiation pressure** is the force per area that a wave exerts on a surface that absorbs or reflects it.

::: derivation der:emw-pressure (The pressure of a plane wave)
Let a plane wave of intensity $I$ fall at a right angle on a black sheet of area $A$. In the time $\Delta t$ the sheet absorbs the energy $IA\,\Delta t$, and by @eq:emw-momentum the momentum $IA\,\Delta t/c$. The force on the sheet is the momentum it gains per time, $IA/c$, and the pressure is this force divided by $A$. A [mirror]{.idx sub="radiation pressure on"} sends the wave back with the same intensity. The momentum of the light changes from $p$ to $-p$, so the mirror takes $2p$ (@fig:emw-pressure), twice as much. So the pressure on a black sheet, on the left, and on a mirror, on the right, is
$$ p_\mathrm{rad} = \frac{I}{c} , \qquad p_\mathrm{rad} = \frac{2I}{c} . $$ {#eq:emw-pressure}
:::

::: figure fig:emw-pressure {fig=e1-13-pressure width=1}
The momentum of light that falls on a surface at a right angle. (a) A black sheet absorbs the light: the momentum $\mathbf{p}$ of the light goes into the sheet. (b) A mirror sends the light back with the momentum $-\mathbf{p}$, so it takes the momentum $2\mathbf{p}$.
:::

By @sec:emw-energy, $I = c\bar u$, with $\bar u$ the mean energy per volume of the wave. So the pressure on a black sheet is $\bar u$: the pressure of light is its energy per volume, in the units $\mathrm{J/m^3} = \mathrm{N/m^2}$.

::: example ex:emw-sunlight-pressure (The pressure of sunlight)
Find the pressure of sunlight at the Earth, $I = \qty{1361}{W/m^2}$, on a black sheet and on a mirror, and the force on a hand of the area \qty{0.010}{m^2}.

By @eq:emw-pressure, $p_\mathrm{rad} = I/c = (\qty{1361}{W/m^2})/\const{c} = \qty{4.54e-6}{Pa}$ on the black sheet and \qty{9.08e-6}{Pa} on the mirror. The air presses with \const{atm}, $2 \times 10^{10}$ times more. On a hand that absorbs the light, the force is $\qty{4.54e-6}{Pa} \times \qty{0.010}{m^2} = \qty{4.5e-8}{N}$, the weight of a grain of dust of about \qty{5}{\mu g}. Nobody feels it.
:::

The pressure of light was first measured in 1900 and 1901, with thin vanes on a torsion balance in a vacuum (see the notes). On the Earth it is too small to matter. In space there is no air to slow a light sail down, and the push of sunlight never stops.

## Solar sails

::: example ex:emw-solar-sail (A solar sail)
A square sail \qty{14}{m} on a side, about the size of the first sail that flew (see the notes), has the area \qty{200}{m^2}. Its film reflects sunlight as a mirror, and it faces the Sun at the distance of the Earth. The sail and a small probe have the mass \qty{10}{kg}. Find the force, the acceleration, and the speed that the sail gains in one day.

By @eq:emw-pressure for a mirror, $F = 2IA/c = 2 \times \qty{1361}{W/m^2} \times \qty{200}{m^2}/\const{c} = \qty{1.82e-3}{N}$, the weight of a fifth of a gram. The acceleration is $a = F/m = (\qty{1.82e-3}{N})/(\qty{10}{kg}) = \qty{1.82e-4}{m/s^2}$. In one day, \qty{86400}{s}, the speed grows by \qty{15.7}{m/s}. The pull of the Sun at the same distance gives the acceleration $GM_\odot/r^2 = \const{GM_sun}/(\const{au})^2 = \qty{5.93e-3}{m/s^2}$, 33 times larger.
:::

The push is small, but it costs no fuel, and it adds up: \qty{15.7}{m/s} each day is \qty{5.7}{km/s} in a year. The sail cannot hover against the Sun, since the pull is 33 times larger. But both the push and the pull fall as $1/r^2$, so their ratio is the same at every distance, and the sail moves as if the Sun were 3 percent lighter. Tilted, the sail pushes along its orbit or against it, and so it can spiral out or in (@exr:emw-tilted-sail). A real film reflects about nine tenths of the light and absorbs the rest, so the force is a little less than $2IA/c$.

## The tails of comets

On a good photograph of a bright comet you often see two tails, not one (@fig:emw-comet). The straight blue tail is made of ions, which the wind of charged particles from the Sun carries away. The broad and curved tail is made of dust, and sunlight pushes it.

::: figure fig:emw-comet {fig=e1-13-comet width=1}
(a) A comet near the Sun, drawn not to scale. The ion tail points straight away from the Sun. The dust tail curves behind the comet along its orbit. (b) The ratio $\beta$ of the push of sunlight to the pull of the Sun on a black grain of density \qty{1000}{kg/m^3}, against the radius of the grain. The dashed part is where the grain is smaller than the wavelength of light and the model fails.
:::

::: estimate est:emw-comet (Which grains does sunlight blow away?)
<!-- phb:allow U003 rho is the density of the grain in kg/m^3, not a charge density -->
Take a black grain of radius $s$ and density $\rho$ at the distance $r$ from the Sun. The Sun sends out the power $L_\odot = 4\pi(\qty{1}{au})^2 \times \qty{1361}{W/m^2} = \qty{3.83e26}{W}$, which crosses the area $4\pi r^2$ at the distance $r$. The grain catches the light that falls on its cross section $\pi s^2$, so by @eq:emw-pressure the push is $L_\odot\pi s^2/(4\pi r^2c)$. The pull of the Sun is $GM_\odot m/r^2$ with $m = \tfrac{4}{3}\pi s^3\rho$. The ratio is
<!-- phb:allow U003 rho is the density of the grain in kg/m^3, not a charge density -->
$$ \beta = \frac{3L_\odot}{16\pi GM_\odot c\,\rho s} . $$ {#eq:emw-beta}
<!-- phb:allow U003 rho is the density of the grain in kg/m^3, not a charge density -->
The distance $r$ drops out. For $\rho = \qty{1000}{kg/m^3}$, $\beta = (\qty{0.57}{\mu m})/s$. A grain of \qty{10}{\mu m} has $\beta = 0.06$, and a grain of \qty{1}{\mu m} has $\beta = 0.57$: sunlight takes away more than half of the pull of the Sun on it.
:::

The grains leave the comet with its speed, but they move as if the Sun were lighter by the factor $1 - \beta$. So they drift outward and fall behind the comet, and the dust tail curves. A grain much smaller than the wavelength of light, about \qty{0.5}{\mu m}, catches less light than falls on its cross section, so @eq:emw-beta overstates its $\beta$. The grains that sunlight pushes hardest have about the size of the wavelength.

::: check chk:emw-momentum
1. A laser pointer of \qty{5.0}{mW} shines on a black card, which absorbs the light. Find the force on the card.
2. Why does a mirror feel twice the force that a black sheet feels in the same light?
3. A solar sail moves from the distance of the Earth to twice that distance. By what factor do the push of sunlight and the pull of the Sun change?
4. A torch in space sends out \qty{1.0}{W} of light in one direction. Find the force on the torch, and its direction.
:::

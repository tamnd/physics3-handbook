---
title: Energy and the Poynting vector
---

Hold your hand in the sun, and it gets warm. The energy that warms it has crossed the empty space between the Sun and the Earth, with no matter to carry it. So the fields of the wave must carry it. This section finds where the energy of a wave is, how fast it flows and in which direction. The answer is a vector built from $\mathbf{E}$ and $\mathbf{B}$, the Poynting vector. The same vector also shows how energy gets into a wire with a current, and the answer is a surprise.

## The energy in the fields

Chapter 4 found the energy per volume of an electric field, @eq:pot-energy-density, and Chapter 11 found the energy per volume of a magnetic field, $B^2/(2\mu_0)$. Where both fields are present, the energy per volume is the sum,
$$ u = \frac{\varepsilon_0 E^2}{2} + \frac{B^2}{2\mu_0} . $$ {#eq:emw-energy-density}
In a wave in vacuum, $B = E/c$ and $c^2 = 1/(\mu_0\varepsilon_0)$, so
$$ \frac{B^2}{2\mu_0} = \frac{E^2}{2\mu_0 c^2} = \frac{\varepsilon_0 E^2}{2} . $$
The two parts are equal at every point and every time. The energy of the wave is shared evenly between $\mathbf{E}$ and $\mathbf{B}$, and the total is $u = \varepsilon_0 E^2$. For the sine wave @eq:emw-sine, $u = \varepsilon_0 E_0^2\cos^2(kz - \omega t)$: the energy is bunched where the fields are large, and the bunches move with the wave (@fig:emw-energy-along).

::: figure fig:emw-energy-along {fig=e1-13-energy-along width=1}
(a) The field $E_x$ of a sine wave along $z$ at one moment. (b) The energy per volume of the electric part and of the magnetic part: the two curves lie on top of each other. (c) The total energy per volume and its mean over a wavelength (dashed). Look where the energy is zero.
:::

## The flow of energy

How much energy does the wave carry through an area in one second? Take a plane wave along $z$ and a small area $A$ at a right angle to $z$ (@fig:emw-poynting-flux). In the time $\mathrm{d}t$ the wave moves by $c\,\mathrm{d}t$, so the energy in a box of the area $A$ and the length $c\,\mathrm{d}t$ goes through the area. This energy is $u\,A\,c\,\mathrm{d}t$, so the power per area is $cu = c\varepsilon_0 E^2$. The **intensity** $I$ of a wave is the mean over time of the power per area that it carries through an area at a right angle to its direction.

::: figure fig:emw-poynting-flux {fig=e1-13-poynting-flux width=0.9}
The energy that crosses the area $A$ in the time $\mathrm{d}t$ is the energy in the box of length $c\,\mathrm{d}t$ behind it. Shading: the energy per volume of the wave, which is bunched where the fields are large.
:::

::: derivation der:emw-intensity (The intensity of a plane wave)
For the sine wave @eq:emw-sine, the power per area at one point is $c\varepsilon_0 E_0^2\cos^2(kz - \omega t)$. Over one period, the mean of $\cos^2$ is $\tfrac{1}{2}$, because $\cos^2\phi = \tfrac{1}{2}(1 + \cos 2\phi)$ and the mean of $\cos 2\phi$ is zero. So
$$ I = \frac{1}{2}c\,\varepsilon_0 E_0^2 = \frac{E_0 B_0}{2\mu_0} . $$ {#eq:emw-intensity}
The second form uses $B_0 = E_0/c$ and $c\varepsilon_0 = 1/(\mu_0 c)$.
:::

The intensity grows as the square of the amplitude. This is the fact that Malus's law @eq:emw-malus used. The *root mean square* field $E_\mathrm{rms} = E_0/\sqrt{2}$ gives $I = c\varepsilon_0E_\mathrm{rms}^2$, as the rms voltage does for the power of an AC circuit (Chapter 11).

::: example ex:emw-sunlight (The fields of sunlight)
Above the air, [sunlight]{.idx sub="intensity of"} at the distance of the Earth has the intensity $I = \qty{1361}{W/m^2}$ [@kopp2011]. Find the amplitudes of $\mathbf{E}$ and $\mathbf{B}$, if we treat it as one plane wave.

From @eq:emw-intensity,
$$ E_0 = \sqrt{\frac{2I}{c\,\varepsilon_0}} = \sqrt{\frac{2 \times \qty{1361}{W/m^2}}{\const{c}\times\const{epsilon_0}}} = \qty{1.013e3}{V/m} , $$
and $B_0 = E_0/c = \qty{1.013e3}{V/m}/\const{c} = \qty{3.38}{\mu T}$. The electric field is about the field of fair weather near the ground, some \qty{100}{V/m}, times ten. The magnetic field is a fifteenth of the field of the Earth. Neither looks large. But the energy flows at the speed of light, and a square metre gets \qty{1.36}{kJ} in each second.

Sunlight is not one plane wave of one frequency: it is unpolarized and has many wavelengths. The result is the rms field of the mixture, multiplied by $\sqrt{2}$.
:::

## The Poynting vector

In a plane wave, the energy flows along $\hat{\mathbf{k}}$, which is the direction of $\mathbf{E}\times\mathbf{B}$, and the size of the flow is $c\varepsilon_0E^2 = EB/\mu_0$. Both facts fit in one vector.

::: definition def:emw-poynting (Poynting vector)
The **Poynting vector** is
$$ \mathbf{S} = \frac{1}{\mu_0}\,\mathbf{E}\times\mathbf{B} . $$ {#eq:emw-poynting}
Its unit is the $\mathrm{W/m^2}$. It points in the direction in which energy flows, and its size is the power per area through a surface at a right angle to it. The intensity of a wave is the mean of $|\mathbf{S}|$ over time.
:::

[John Henry Poynting]{.idx key="Poynting, John Henry"} found the vector in 1884 [@poynting1884]. He showed that it holds for any fields, not only for waves, in the sense of the theorem below. The theorem is the law of conservation of energy for the fields, in the same form as the law of conservation of charge of @sec:mxw-conservation (@eq:mxw-continuity): a density, a flow and a source.

::: derivation der:emw-poynting-theorem (Poynting's theorem)
When the energy of the fields in a region falls, it must have gone somewhere: out through the surface, or into the charges inside. To see both ways in the equations, take the equations of Maxwell with a current density $\mathbf{J}$: Faraday's law $\partial\mathbf{B}/\partial t = -\nabla\times\mathbf{E}$, and the Ampère-Maxwell law $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ of @eq:mxw-diff-ampere. The derivative in time of @eq:emw-energy-density is
$$ \frac{\partial u}{\partial t} = \varepsilon_0\,\mathbf{E}\cdot\frac{\partial\mathbf{E}}{\partial t} + \frac{1}{\mu_0}\,\mathbf{B}\cdot\frac{\partial\mathbf{B}}{\partial t} = \frac{1}{\mu_0}\,\mathbf{E}\cdot(\nabla\times\mathbf{B}) - \mathbf{J}\cdot\mathbf{E} - \frac{1}{\mu_0}\,\mathbf{B}\cdot(\nabla\times\mathbf{E}) . $$
For any two smooth fields, $\nabla\cdot(\mathbf{E}\times\mathbf{B}) = \mathbf{B}\cdot(\nabla\times\mathbf{E}) - \mathbf{E}\cdot(\nabla\times\mathbf{B})$ (math3:N2, Chapter 15). So
$$ \frac{\partial u}{\partial t} + \nabla\cdot\mathbf{S} = -\mathbf{J}\cdot\mathbf{E} . $$ {#eq:emw-poynting-theorem}
Integrate over a region $V$ with the closed surface $\partial V$, and use the divergence theorem (@sec:gau-divergence):
$$ -\frac{\mathrm{d}}{\mathrm{d}t}\int_V u\,\mathrm{d}V = \oint_{\partial V}\mathbf{S}\cdot\mathrm{d}\mathbf{A} + \int_V \mathbf{J}\cdot\mathbf{E}\,\mathrm{d}V . $$ {#eq:emw-poynting-integral}
:::

Read @eq:emw-poynting-integral from left to right (@fig:emw-poynting-box). The energy of the fields in the region falls at the rate at which energy flows out through the surface, plus the rate at which the fields do work on the charges inside. The last term is the power that the field gives to the currents: in a resistor it becomes heat, in a motor it becomes work. If it is negative, as in a battery or a generator, the charges give energy to the fields.

::: figure fig:emw-poynting-box {fig=e1-13-poynting-box width=0.9}
Poynting's theorem for a region $V$. The energy $\int u\,\mathrm{d}V$ of the fields inside can change in two ways: by the flow $\mathbf{S}$ through the surface, and by the work $\mathbf{J}\cdot\mathbf{E}$ that the field does on the charges inside.
:::

## A wire is fed from outside

The wire in a toaster glows when a current runs in it. Where does the energy that heats the wire come in? The natural answer, "along the wire, with the current", is wrong. To see why, apply the theorem to a resistor: a straight wire of length $L$ and radius $a$, with the voltage $V$ across its ends and the current $I$ in it (@fig:emw-poynting-wire).

::: derivation der:emw-poynting-wire (The energy that flows into a resistor)
<!-- phb:allow U003 I is the current in the wire here, not an intensity -->
The field inside the wire drives the current, and it is uniform: $E = V/L$ along the wire. Close to the surface, the field outside has the same part along the wire. That part of $\mathbf{E}$ is the same on the two sides of a surface, because the circulation around a thin loop across the surface is zero. The magnetic field at the surface circles the wire and has the size $B = \mu_0 I/(2\pi a)$, by Ampère's law (@law:bsv-ampere). $\mathbf{E}$ points along the current and $\mathbf{B}$ circles it by the right-hand rule, so $\mathbf{E}\times\mathbf{B}$ points into the wire, toward its axis. The size of the Poynting vector at the surface is
<!-- phb:allow U003 I is the current in the wire here, not an intensity -->
$$ S = \frac{1}{\mu_0}\,\frac{V}{L}\,\frac{\mu_0 I}{2\pi a} = \frac{VI}{2\pi a L} . $$
The side of the wire has the area $2\pi aL$, so the power that flows in through it is
<!-- phb:allow U003 I is the current in the wire here, not an intensity -->
$$ P = S \cdot 2\pi a L = VI . $$ {#eq:emw-poynting-wire}
This is the heat that the resistor makes each second.
:::

The energy flows into the wire from the space around it, at a right angle to the wire. No energy flows along the wire: inside a resistor, $\mathbf{S}$ points to the axis. In a whole circuit, the fields of the charges on the surfaces of the wires guide the energy from the battery through the space to the resistor. The wires guide the fields, and the fields carry the energy. This is how a coaxial cable works (@exr:emw-poynting-coax): the energy flows in the space between the two conductors.

::: figure fig:emw-poynting-wire {fig=e1-13-poynting-wire width=1 interactive=poynting-resistor}
A resistor with the current $I$. (a) Side view: $\mathbf{E}$ (ink) along the wire, $\mathbf{B}$ (accent) out of the page above the wire and into it below, and $\mathbf{S}$ (arrows to the axis). (b) The end view: $\mathbf{B}$ circles the wire, and $\mathbf{S}$ points to the axis from every side.
:::

## Intensities around us

::: estimate est:emw-intensities (Intensities from a phone to the Sun)
Walk away from a small lamp at night, and the page in your hand gets darker. The lamp still sends out the same light, but at your new place the light is spread over a larger sphere. A small source that sends the power $P$ evenly in all directions gives, at the distance $r$, the intensity $I = P/(4\pi r^2)$. A source of \qty{1}{W} at \qty{1}{m} gives $I = \qty{0.080}{W/m^2}$ and, by @eq:emw-intensity, $E_0 = \qty{7.7}{V/m}$. A [laser pointer]{.idx} of \qty{1}{mW} with a beam of \qty{1}{mm} across has $I = \qty{1.3e3}{W/m^2}$, as much as sunlight, in a beam the size of a pinhead; $E_0 = \qty{0.98}{kV/m}$. That is why you must never look into a laser beam: the lens of the eye focuses a beam of parallel light to a tiny spot on the retina. @fig:emw-sunlight puts these values on one scale.
:::

::: figure fig:emw-sunlight {fig=e1-13-sunlight width=1}
Intensities on a scale of powers of ten, from the signal of an FM station far away to the microwaves in the waveguide of an oven. Each value is an estimate from $I = P/(4\pi r^2)$ or from a beam area. Find sunlight at the Earth, and compare it with the laser pointer.
:::

::: check chk:emw-energy
1. In a plane wave, which part of the energy is larger, the electric part or the magnetic part?
2. Find the amplitude of $\mathbf{E}$ in a plane wave with the intensity \qty{1.0}{W/m^2}.
3. A current flows to the right in a horizontal wire that is a resistor. Above the wire, which way do $\mathbf{E}$, $\mathbf{B}$ and $\mathbf{S}$ point?
4. Poynting's theorem has the term $-\mathbf{J}\cdot\mathbf{E}$. Is it positive or negative in a resistor? In the cell of a battery that drives a current?
:::

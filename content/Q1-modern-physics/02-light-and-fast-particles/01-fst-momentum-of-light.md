---
title: Light carries momentum
---

Hold your hand in sunlight. You feel it warm your skin, but you feel no push. Yet light pushes, although it has no mass. E1 found the push from Maxwell's equations (@sec:emw-momentum). The electric field of a wave drives the charges of a surface, and the magnetic field of the same wave pushes the moving charges forward. The push is small, and here we find out how small. We write the result for a pulse and for a beam, and we compute the push of sunlight and of a laser. Then we describe the first measurements, and the first sail that flew on the push of sunlight.

## The momentum of a pulse

Start with a pulse of light in vacuum, of any shape and any colour, that carries the energy $E$. By @eq:emw-momentum it carries the momentum

$$
p = \frac{E}{c}
$$ {#eq:fst-light-momentum}

in its direction of travel. The relation holds for each part of the pulse. So it holds for a short flash and for a long beam, and in Chapter 4 it holds for each photon. It holds in vacuum. In a material, light and the charges of the material share the momentum. How they share it is a harder question, and this volume does not need it.

The momentum of light is small because $c$ is large. A pulse of $\qty{1}{J}$ has the momentum $\qty{1}{J}/\const{c} = \qty{3.34e-9}{kg.m/s}$. A ball of $\qty{1}{g}$ has that momentum at the speed of $\qty{3.3}{\mu m/s}$.

When the pulse hits a surface, the surface takes some of its momentum. A black surface absorbs the light and takes all of the momentum $p$. A mirror does more. It sends the light back with the momentum $-p$, so the mirror takes $2p$, @fig:fst-wave-push. A surface that absorbs a part of the light and reflects the rest takes an amount between $p$ and $2p$.

::: figure fig:fst-wave-push {fig=q1-02-wave-push width=1 alt="Two panels. Left: a pulse of light, drawn as a short wave train with an arrow p, moves to the right toward a black plate; after it is absorbed, the plate moves to the right with an arrow p. Right: the same pulse moves toward a mirror; after it is reflected, the pulse moves to the left with an arrow p pointing left, and the mirror moves to the right with an arrow 2 p."}
A pulse with the momentum $p$ falls on a surface at a right angle. Left: a black plate absorbs it and takes the momentum $p$. Right: a mirror reflects it; the momentum of the light changes from $p$ to $-p$, so the mirror takes $2p$.
:::

## The force of a beam

A lamp or a laser does not send one pulse. It shines for a long time, so what we want is a steady force. Let the beam carry the power $P$, the energy per unit time. In the time $\Delta t$ it brings the energy $P\,\Delta t$ and the momentum $P\,\Delta t/c$. The force on the surface is the momentum that the surface takes per unit time. So for a beam at a right angle to the surface, the force on a black surface and the force on a mirror are

$$
F = \frac{P}{c}, \qquad F = \frac{2P}{c}.
$$ {#eq:fst-light-force}

These forces hold when the light moves in vacuum and the surface absorbs all of it or reflects all of it. The surface must also move much slower than light. If the beam falls on a mirror at the angle $\theta$ from the normal, the force is smaller. Only the component of the momentum along the normal turns round, and the force is $(2P/c)\cos\theta$ along the normal. For a beam of the intensity $I$ on the area $A$, $P = IA$, and the force per area is the radiation pressure of @eq:emw-pressure.

::: example ex:fst-sunlight-mirror (Sunlight on a mirror)
Above the air, at the distance of the Earth from the Sun, sunlight has the intensity $I = \qty{1361}{W/m^2}$ [@kopp2011]. Find the force on a mirror of $\qty{1}{m^2}$ that faces the Sun, and on a black plate of the same size.

The power on the mirror is $P = IA = \qty{1361}{W}$. By @eq:fst-light-force, $F = 2P/c = 2 \times \qty{1361}{W}/\const{c} = \qty{9.08e-6}{N}$. The black plate takes half, $\qty{4.54e-6}{N}$. The force on the mirror is the weight of a mass of $\qty{9.08e-6}{N}/\const{g} = \qty{0.93}{mg}$, a grain of sand.
:::

::: example ex:fst-laser-pulse (A pulse of a laser)
A laser sends a pulse of $\qty{1.0}{J}$ in $\qty{1.0e-9}{s}$ onto a black foil of $\qty{1.0}{g}$ that hangs free. Find the momentum of the pulse, the mean force during the pulse, and the speed of the foil after it.

By @eq:fst-light-momentum, $p = \qty{1.0}{J}/\const{c} = \qty{3.3e-9}{kg.m/s}$. The mean force is $p/\Delta t = \qty{3.3e-9}{kg.m/s}/\qty{1.0e-9}{s} = \qty{3.3}{N}$, the weight of a mass of $\qty{340}{g}$. The foil takes all of the momentum, so its speed is $p/m = \qty{3.3e-9}{kg.m/s}/\qty{1.0e-3}{kg} = \qty{3.3e-6}{m/s}$. The force is large, but it acts for a short time only. The energy of the pulse also heats the foil.
:::

## The measurement of the push

You may have seen a toy radiometer: a glass bulb with vanes that are black on one side and bright on the other. In sunlight it turns, with the black sides moving away from the light. It looks like the push of light, but it turns the wrong way. The push of light is larger on the bright side, which reflects. The force that turns the toy comes from the gas in the bulb. Molecules of the gas that hit the warm side of a vane leave it faster, and so they push the vane. This gas is also why the push of light was hard to measure. Maxwell predicted the pressure of light in 1873, and the measurement waited 28 years. The push of light is small, and a warm surface in a gas feels a larger push from the gas.

::: experiment xp:fst-nichols-hull (The pressure of light, 1901 to 1903)
Three physicists measured the push of light on a torsion balance [@lebedev1901; @nichols1903]. Pyotr Lebedev did it in Moscow in 1901, and Ernest Nichols and Gordon Hull did it at Dartmouth College in 1901 and 1903. Thin vanes hung from a fine fibre in a closed glass vessel, @fig:fst-nichols-hull. Light from an arc lamp fell on one vane and turned the balance by a small angle. A mirror on the fibre and a scale far away made this angle visible. The power of the beam was measured separately, from the rate at which a black absorber warmed. The hard part was the push of the gas. Lebedev made it small by pumping the vessel to a high vacuum. Nichols and Hull chose the pressure of the air with care. They let the light act for a few seconds only, before the gas could act much. They found the pressure that Maxwell predicted, within the errors of the measurement.
:::

::: figure fig:fst-nichols-hull {fig=q1-02-nichols-hull width=0.8 alt="A sketch of a torsion balance. A thin vertical fibre holds a horizontal bar with a small vane at each end, inside a closed glass vessel. A small mirror is fixed to the fibre. A beam of light from a lamp on the left falls on one vane. A second, thin beam reflects from the small mirror onto a scale on the right. The vane that the light hits moves back, and the balance turns."}
A sketch, not to scale, of the torsion balance of Nichols and Hull. Light on one vane turns the balance through a small angle. A thin beam reflected from the small mirror on the fibre shows the angle on a far scale.
:::

So the forces are tiny. By @eq:fst-light-force, a beam of $\qty{1}{W}$ on a mirror gives $\qty{6.7e-9}{N}$, the weight of a mass of $\qty{0.68}{\mu g}$. Even so, today the pressure of sunlight is one of the forces in the computed orbits of satellites and space probes.

## Solar sails

In space no gas pushes, and the push of sunlight acts for years. So a large, light mirror in space can move on the push of sunlight. Such a mirror is a solar sail. In 2010 the Japanese space agency JAXA sent the sail IKAROS toward Venus [@tsuda2011]. Its square sail was $\qty{14}{m}$ on a side. It was a plastic film less than a hundredth of a millimetre thick, and the craft spun to keep it flat. Over months the push of sunlight changed its speed and its path. IKAROS was the first craft to show that a sail works between the planets.

::: figure fig:fst-sail {fig=q1-02-sail width=0.8 interactive=light-push alt="A square sail seen from the side, tilted, with sunlight coming from the left as parallel rays. An arrow at right angles to the sail shows the force of the light on it. A small arrow on the left of the sail shows the momentum of the light that comes in, and a small arrow up and to the left shows the momentum of the light that is reflected."}
A sail that reflects sunlight. The light comes in from the left and leaves in the direction of a mirror reflection. The sail takes the difference of the two momenta, so the force is at a right angle to the sail. In the moving version you choose the power of a beam, the mass of a sail and the angle of the beam. You read the force and the speed after one day.
:::

The force of light on a mirror is always at a right angle to the mirror. A sail that faces the Sun gets the full force $2P/c$ along the sunlight. A tilted sail gets a smaller force. It is at a right angle to the sail, and so at an angle to the sunlight, @fig:fst-sail, and that is how a sail steers. E1 computed the force on a sail of $\qty{200}{m^2}$ that faces the Sun, $\qty{1.82e-3}{N}$ (@ex:emw-solar-sail). The force on IKAROS was less, because the film did not reflect all the light and the sail did not always face the Sun.

::: example ex:fst-laser-sail (A sail pushed by a laser)
A laser on the ground sends a beam of $\qty{1.0}{kW}$ onto a mirror sail of the mass $\qty{1.0}{kg}$ in space, at a right angle. Take the sail at rest at the start and the power the same for one day. Find the force and the speed after one day.

By @eq:fst-light-force, $F = 2P/c = 2 \times \qty{1.0e3}{W}/\const{c} = \qty{6.67e-6}{N}$. The acceleration is $F/m = \qty{6.67e-6}{m/s^2}$, and after $\qty{86400}{s}$ the speed is $\qty{0.58}{m/s}$. For a beam of fixed power, the speed after a given time grows as $1/m$. This is why plans for sails pushed by lasers use sails of a few grams.
:::

All of this assumes that the sail moves much slower than light. A sail that moves away at a speed near $c$ receives the light with less power and with less energy per pulse. This is a result of relativity, and Volume R1 derives it.

::: check chk:fst-momentum-of-light
1. What momentum does a pulse of $\qty{3}{J}$ carry?
2. Why does a mirror take twice the momentum that a black plate takes from the same light?
3. In which direction does a toy radiometer turn in sunlight, and why does this not show the push of light?
:::

---
title: Jets and streams
---

Hold your hand in the stream of a garden hose, and the water pushes it away. A stream of water, air or sand carries momentum with it. When the stream turns or stops, its momentum changes, so something must push on it. By the third law the stream pushes back. The method of @sec:changing-mass gives the force at once: choose a fixed set of particles, and find how fast its momentum changes.

## A jet on a plate

A [jet]{.idx} of water hits a flat plate head-on and spreads out sideways over it, as in @fig:jet-on-plate. Let the jet bring a mass $\dot{m}$ each second at the speed $v$. What force does the jet put on the plate?

::: figure fig:jet-on-plate {fig=m1-05-jet-on-plate width=1}
Left: a jet of $\dot{m} = \qty{2}{kg/s}$ at $v = \qty{10}{m/s}$ hits a flat plate and leaves it sideways. Each second the plate takes away the momentum $\dot{m} v = \qty{20}{kg m/s}$ along the jet, so the jet pushes the plate with $\qty{20}{N}$. Right: a cup turns the water back at the same speed. The change of momentum doubles, and so does the force.
:::

Take as the system the water in a box around the plate, together with the water that enters the box in the next $\mathrm{d}t$. In the time $\mathrm{d}t$ a mass $\dot{m}\,\mathrm{d}t$ enters with the momentum $\dot{m} v\,\mathrm{d}t$ along the jet. The same mass leaves sideways, with no momentum along the jet. The water inside the box keeps the same motion at each instant. So the momentum of the system along the jet falls by $\dot{m} v\,\mathrm{d}t$, and the plate pushes the water back with the force $\dot{m} v$. By the third law the water pushes the plate forward with
$$ F = \dot{m} v. $$ {#eq:jet-force}

::: example ex:jet-plate (A jet on a plate)
A jet brings $\dot{m} = \qty{2.0}{kg/s}$ of water at $v = \qty{10}{m/s}$ onto a flat plate. By @eq:jet-force it pushes the plate with $F = (\qty{2.0}{kg/s})(\qty{10}{m/s}) = \qty{20}{N}$, about the weight of $\qty{2}{kg}$. If a cup turns the water back at the same speed, each kilogram changes its momentum by $2v$, and the force is $\qty{40}{N}$. The wheels of the Pelton turbine have cups of this shape for this reason.
:::

The product $\dot{m} v$ hides something. A jet that is twice as fast brings twice the mass each second through the same nozzle, and each kilogram brings twice the momentum. So the force grows as $v^2$.

## The push of a hose

Water enters a hose slowly from the tap and leaves the nozzle fast, so it gains momentum on the way. Each second the hose gives the water the momentum $\dot{m} v$, so by the third law the water pushes the nozzle back with $\dot{m} v$. A firefighter feels this push, as in @fig:hose-push.

::: figure fig:hose-push {fig=m1-05-hose-push width=1}
A fire hose throws $1000$ litres of water each minute at $\qty{30}{m/s}$. The water gains momentum at the rate $\dot{m} v$, so it pushes the nozzle back with about $\qty{500}{N}$. Two firefighters hold the nozzle and lean forward against the push.
:::

A garden hose that throws $\qty{0.25}{kg/s}$ at $\qty{10}{m/s}$ pushes back with only $\qty{2.5}{N}$. A [fire hose]{.idx} throws $\qty{1000}{L}$ each minute, about $\qty{16.7}{kg/s}$, at $\qty{30}{m/s}$, and pushes back with about $\qty{500}{N}$, near the weight of a person. A hose is a rocket that takes its mass from the tap: the push $\dot{m} v$ is the thrust $u\,\lvert\mathrm{d}m/\mathrm{d}t\rvert$ of @sec:rocket-equation, with the speed of the water for $u$.

## Momentum flow

The jet of @fig:jet-on-plate shows a new way to see momentum: as something that flows. A stream of density $\rho$ that moves at the speed $v$ through an area $A$ carries the mass $\rho A v$ each second, and each kilogram carries the momentum $v$. So the stream carries the momentum $\rho v^2 A$ each second, and $\rho v^2$ through each square metre. This [momentum flow]{.idx} has the unit of a pressure, $\mathrm{N/m^2}$. When the stream stops at a wall and flows away along it, the wall feels the force $\rho v^2 A$. The wind on the face of a cyclist pushes with a pressure of the same order. Momentum flows through space as mass does, and a force on a body is the rate at which momentum flows into it. Volume M5, Fluid Mechanics, writes the second law for a fluid as a balance of the momentum that flows into a fixed box and out of it. The volumes on electromagnetism, from E1 on, show that light carries momentum too, and that sunlight pushes on a mirror with a small pressure.

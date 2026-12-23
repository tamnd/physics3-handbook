---
title: Surface tension
---

Lay a steel paper clip on a fork and lower it flat onto a bowl of water. If your hand is steady, the clip stays on top. Steel is almost eight times as dense as water, so the clip should sink like a coin. Look closely, and you see the water under it pressed down into a shallow trough. The clip lies as if on a sheet of thin rubber. The surface of the water holds it up, and this section finds out how hard a surface can pull.

## Molecules at the surface

Water molecules attract each other when they come close. This attraction holds water together as a liquid, and the latent heat of @sec:bol-phase-changes is the energy needed to pull the molecules apart. A molecule well inside the water has neighbours on all sides. Their pulls cancel, and on average it feels no net force (@fig:srf-molecules).

::: figure fig:srf-molecules {fig=b1-08-molecules width=0.7}
Molecules of water inside the liquid and at its surface. A molecule inside is pulled equally on all sides by its neighbours, and the pulls cancel. A molecule at the surface has no neighbours above it, so the pulls add up to a force into the liquid. The drawing is not to scale.
:::

A molecule at the surface is missing the neighbours above it. It has fewer bonds than a molecule inside, and each missing bond is energy that the water did not get back. So a surface costs energy, and the more surface there is, the more it costs. Water at rest takes the shape with the least energy it can reach. It does so by keeping its surface as small as it can. A free drop pulls itself into a ball, because a ball has the least surface for its volume.

How much energy does a square metre of surface cost? A rough count gives the size. At $\qty{20}{°C}$ the latent heat of water is $\qty{2454}{kJ/kg}$ [@lemmon2026], so each molecule needs $L_\mathrm{v} M/N_\mathrm{A} = \qty{7.34e-20}{J}$ to leave the liquid. Each molecule takes up a volume $M/(\rho N_\mathrm{A})$, a cube of side $a = \qty{0.311}{nm}$. Picture each molecule with six neighbours, one on each face of its cube. Each molecule holds half of each of its six bonds, so one bond is worth a third of $\qty{7.34e-20}{J}$. Cut the water along a plane, and one bond breaks for each area $a^2$ of the cut. The cut makes two new faces, one on each side, so each face of area $a^2$ costs a sixth of $\qty{7.34e-20}{J}$. That is $\qty{0.13}{J/m^2}$. The measured value is $\qty{0.0727}{J/m^2}$. The count is too large by a factor of 1.7, but it has the right size, and it shows where the energy comes from.

## A force on each metre of edge

A soap film on a wire frame shows the pull directly. Bend a wire into a U, lay a straight wire across its arms so that it can slide, and dip the frame into soap water. A film forms between the U and the sliding wire. Let go, and the film pulls the wire towards the bottom of the U (@fig:srf-frame). To hold the wire still, you must pull it the other way with a force $F$.

::: figure fig:srf-frame {fig=b1-08-frame width=0.85}
A wire frame with a soap film. Left: the film fills a U of wire and a sliding wire of length $\ell$. The film pulls the sliding wire with the force $F$, and a hand holds it. Moving the wire by $\Delta x$ adds the area $\ell\,\Delta x$ to each side of the film. Right: the film seen from the side. It has two surfaces, and each pulls on the wire.
:::

The force grows in proportion to the length $\ell$ of the sliding wire, and it does not change when you pull the wire out further. A stretched rubber sheet would pull harder the more you stretched it, but the film does not. As the film grows, more molecules come up from inside to make the new surface, and each square metre of surface stays the same. The film has two surfaces, one on each side, so the force is
$$ F = 2\gamma\ell , $$ {#eq:srf-wire}
where $\gamma$ is the force with which one surface pulls on each metre of its edge.

::: definition def:srf-surface-tension (Surface tension)
The **surface tension** $\gamma$ of a liquid is the force with which its surface pulls on each metre of a line in the surface. The pull acts along the surface, at right angles to the line. It is also the energy needed to make one square metre of new surface. Its unit is $\mathrm{N/m}$, which is the same as $\mathrm{J/m^2}$.
:::

The two meanings are one. Pull the wire out by $\Delta x$, and you do the work $F\,\Delta x = 2\gamma\ell\,\Delta x$. The film has grown by the area $\ell\,\Delta x$ on each of its two sides, so the new surface is $\Delta A = 2\ell\,\Delta x$ and
$$ W = \gamma\,\Delta A . $$ {#eq:srf-energy}
The work goes into the new surface. Let the wire go, and the surface gives the energy back as it shrinks.

::: example ex:srf-wire (A wire out of soap water)
A straight wire of length $\qty{5.0}{cm}$ is lifted out of soap water, with $\gamma = \qty{0.0370}{N/m}$, and a film hangs under it. What force does the film put on the wire? Leave out the weight of the wire.

*Estimate.* The surface tension is a few hundredths of a newton for each metre. The wire is a twentieth of a metre long and has two surfaces. The force is a few thousandths of a newton.

*Solution.* By @eq:srf-wire,
$$ F = 2\gamma\ell = 2 \times \qty{0.0370}{N/m} \times \qty{0.050}{m} = \qty{3.70e-3}{N} = \qty{3.70}{mN} . $$

*Check.* That is the weight of $\qty{0.377}{g}$, about the mass of one paper clip. A film can hold up only light things.
:::

## The surface tension of water

@tbl:srf-gamma lists the surface tension of water and of a few other liquids. Water has one of the largest values of the common liquids, because its molecules bind each other strongly with hydrogen bonds. Olive oil pulls less than half as hard, and alcohol less than a third as hard. Mercury pulls more than six times as hard as water, because its atoms are held by the bond of a metal.

: The surface tension of some liquids in contact with air. Water from the WebBook [@lemmon2026], the other liquids at $\qty{20}{°C}$ from @urone2022. {#tbl:srf-gamma}

| Liquid | Temperature (°C) | $\gamma$ (N/m) |
|:---|---:|---:|
| water | 0 | 0.0756 |
| water | 20 | 0.0727 |
| water | 100 | 0.0589 |
| soap water (typical) | 20 | 0.0370 |
| ethyl alcohol | 20 | 0.0223 |
| olive oil | 20 | 0.032 |
| glycerin | 20 | 0.0631 |
| mercury | 20 | 0.465 |

Warm water pulls less. As the temperature rises, the molecules move faster and the bonds hold them less tightly. @fig:srf-gamma-temperature shows the fall from the data. Between $\qty{0}{°C}$ and $\qty{100}{°C}$ the surface tension of water drops from $\qty{0.0756}{N/m}$ to $\qty{0.0589}{N/m}$, nearly in a straight line. The slope is $\qty{-1.67e-4}{N/(m K)}$, so each kelvin takes away about 0.23 percent of the value at $\qty{20}{°C}$. The WebBook computes these values from a formula of the IAPWS that fits the measurements [@iapws2014]. That formula reaches zero at the critical point, $\qty{374}{°C}$, where liquid and vapour become the same and the surface vanishes.

::: figure fig:srf-gamma-temperature {fig=b1-08-gamma-temperature width=0.85}
The surface tension of water against the temperature, from $\qty{0}{°C}$ to $\qty{100}{°C}$, from the data of the NIST WebBook [@lemmon2026]. The dots mark $\qty{0}{°C}$, $\qty{20}{°C}$ and $\qty{100}{°C}$. The dashed line joins the end points, with the slope $\qty{-1.67e-4}{N/(m K)}$.
:::

## Soap

Add one drop of washing-up liquid at the edge of the bowl, and the floating paper clip sinks at once. A soap molecule has two ends. One end likes water, and the other end avoids it. The molecules crowd at the surface with their oily ends pointing out into the air. There they take the places of water molecules and weaken the pull of the surface. A typical soap water has $\gamma = \qty{0.0370}{N/m}$ (@tbl:srf-gamma), about half the value of pure water. Soap also lets water spread over the steel, which then slips through the surface.

Soap is not what makes a film pull, since pure water pulls harder. What soap does is make a film last. Stretch a soap film at one place, and fewer soap molecules sit there. The surface tension there rises a little and pulls the thin spot back. A film of pure water has no such repair, and it breaks as soon as it forms. A bubble of soap water lives for seconds or minutes, until gravity drains it thin at the top or the water evaporates.

So surface tension holds the clip up, and the weight of the clip is small enough. A clip made of wire $\qty{10}{cm}$ long and $\qty{0.8}{mm}$ thick has a mass of $\qty{0.39}{g}$ and a weight of $\qty{3.87}{mN}$. Along each of the two long sides of the wire the surface can pull up with at most $\gamma$ for each metre. On $\qty{10}{cm}$ of wire this gives at most $2\gamma \times \qty{0.10}{m} = \qty{14.5}{mN}$, nearly four times the weight. A steel coin has far more weight for each metre of its edge, and it sinks.

::: check chk:srf-surface-tension
1. A soap film fills a frame whose sliding wire is $\qty{8.0}{cm}$ long, with $\gamma = \qty{0.0370}{N/m}$. What force holds the wire still?
2. How much energy does it take to pull this wire out by $\qty{2.0}{cm}$?
3. Read @fig:srf-gamma-temperature. Is the surface tension of water at $\qty{60}{°C}$ nearer to $\qty{0.066}{N/m}$ or to $\qty{0.070}{N/m}$?
:::

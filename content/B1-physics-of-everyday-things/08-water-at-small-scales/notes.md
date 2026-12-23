---
title: Notes
---

## History

::: note {for=history}
**Jurin and the narrow tubes.** In 1718 Jurin showed the Royal Society that water climbs in glass tubes. The height of the climb goes as one over the width of the tube [@jurin1718]. He argued that the water is held up by the ring of glass at the top of the column. The length of that ring grows with the width, while the weight of the column grows with its square. So the height falls as the tube widens.

**Young, Laplace and the curved surface.** In 1805 Young described the surface of a liquid as if it had one tension [@young1805]. He took the angle at which it meets a solid as a property of the two. He also saw that a curved surface holds a step in pressure. A year later Laplace derived the same step from the attraction between particles at short range [@laplace1806]. He printed it in a supplement to his work on the motions of the heavens. The step bears his name, and the balance at the contact line bears Young's.
:::

## Sources and further reading

- **Surface tension and contact angles.** OpenStax College Physics treats surface tension, the pressure in bubbles and capillary rise in its Section 11.8 [@urone2022]. Its tables of surface tensions and contact angles are the ones this chapter uses. It also works through the rise of sap in a tree.
- **Water.** The NIST WebBook gives the surface tension, the density and the viscosity of water along its saturation curve [@lemmon2026]. It computes the surface tension from the formula of the IAPWS [@iapws2014] and the density from the formulation of Wagner and Pruss [@wagner2002].
- **Capillarity.** De Gennes, Brochard-Wyart and Quéré give a short and clear book on drops, puddles, wetting and capillary rise, with simple experiments [@degennes2004]. The book treats the thickness of a puddle and the rough leaves of the lotus.
- **Tall trees.** Koch and his team measured the tallest redwoods [@koch2004]. They estimated how tall a tree can grow while it still lifts water to its leaves.

## Model limits

- **A clean surface.** The values of $\gamma$ in @tbl:srf-gamma belong to clean liquids. A trace of soap or grease lowers the surface tension of water, so water in a glass that is not clean pulls less.
- **A count of neighbours.** The estimate from six neighbours in @sec:srf-surface-tension gives the size of $\gamma$, but it is 1.7 times too large. Real water molecules have about four close neighbours, held by hydrogen bonds in changing patterns.
- **One contact angle.** @eq:srf-young gives one angle for each pair of liquid and solid. On a real surface with dust and scratches, a front that moves forward has a larger angle than a front that moves back. This is why drops stick to a tilted window.
- **A narrow tube.** @eq:srf-jurin needs $r \ll \ell_\mathrm{c}$, so that the meniscus is a part of a sphere and holds little water of its own. At $r = \ell_\mathrm{c}$ the rise is well below the value of the formula.
- **At rest.** @eq:srf-jurin gives the height after the water has stopped. It says nothing about how long it takes to get there, which depends on how fast water can flow through the tube.
- **A wide puddle.** @eq:srf-puddle holds for a puddle much wider than $\ell_\mathrm{c}$. A smaller drop is thinner, and a drop much smaller than $\ell_\mathrm{c}$ is a part of a sphere.

## Uses today

- **Wicks.** The wick of a candle lifts molten wax to the flame by capillary rise between its threads. Oil lamps and the fibre tips of marker pens work in the same way.
- **Test strips.** A rapid test for an illness draws a drop of the sample along a strip of paper or fibre by capillary rise. On its way it passes lines that change colour.
- **Washing.** Detergents lower the surface tension of water, so that it wets greasy cloth and dishes and gets into the gaps between fibres.
- **Clothes that shed rain.** Rain jackets and some tents carry a coating on which water has a large contact angle, so drops roll off. Surfaces copied from the lotus leaf clean themselves as the drops roll.
- **Printing.** Ink jet printers fire drops of a few picolitres, far below $\ell_\mathrm{c}$, so the surface sets their shape. After each drop the nozzle refills by capillary rise.

## Talk about it

- A paintbrush in water has loose hairs that spread out. Lift it out, and the hairs cling together in a point. Why?
- A pond skater is light, and it stands on water. Could a mouse walk on water if it had long, thin feet? What grows faster with size, the weight or the length of the feet?
- Water forms beads on a newly waxed car and spreads on an old one. What has changed?
- A friend says that hot water cleans better because it is hotter. Use @fig:srf-gamma-temperature to add a second reason.
- Why do the bubbles in a glass of soapy water grow fewer and larger over an hour?

## Where it goes

A surface of water pulls on each metre of its edge with $\qty{0.0727}{N/m}$, and it costs the same number of joules for each square metre. This pull is small, but it does not shrink with size. Below the capillary length of $\qty{2.72}{mm}$ it beats gravity. Drops are round there, a curved surface holds a step in pressure of $2\gamma/R$, and water climbs a narrow tube to the height $2\gamma\cos\theta_\mathrm{c}/(\rho g r)$. The climb in a towel is fast at first and then slows, because water must also flow through the narrow gaps. The rest of the chapter turns to that flow, and to what water does when it moves slowly at small scales.

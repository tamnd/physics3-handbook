---
title: Notes
---

## History

::: note {for=history}
**Jurin and the narrow tubes.** In 1718 Jurin showed the Royal Society that water climbs in glass tubes. The height of the climb goes as one over the width of the tube [@jurin1718]. He argued that the water is held up by the ring of glass at the top of the column. The length of that ring grows with the width, while the weight of the column grows with its square. So the height falls as the tube widens.

**Young, Laplace and the curved surface.** In 1805 Young described the surface of a liquid as if it had one tension [@young1805]. He took the angle at which it meets a solid as a property of the two. He also saw that a curved surface holds a step in pressure. A year later Laplace derived the same step from the attraction between particles at short range [@laplace1806]. He printed it in a supplement to his work on the motions of the heavens. The step bears his name, and the balance at the contact line bears Young's.

**Stokes and the pendulum.** In 1851 Stokes wanted to know why a pendulum swings a little slower in air than in a vacuum. He worked out the drag of a slow fluid on a sphere and on a cylinder [@stokes1851]. At the end of the paper he used his law for the drops of a cloud. He found that they fall so slowly that the faint motions of the air hold them up.

**Reynolds and the dye.** In 1883 Reynolds let a thin thread of dye flow into water moving through a glass pipe [@reynolds1883]. At low speed the thread stayed straight. Above a certain speed it broke up and filled the pipe. He showed that the change depends on one ratio of speed, width, density and viscosity, the number now named after him.

**Einstein and the teacup.** In 1926 Einstein wrote a short paper on why rivers wind [@einstein1926]. He began it with a cup of tea and the leaves that gather at the centre of its bottom. The same secondary flow, he argued, cuts the outer banks of rivers. The weak flow set up by the turning of the Earth explains Baer's law.
:::

## Sources and further reading

- **Surface tension and contact angles.** OpenStax College Physics treats surface tension, the pressure in bubbles and capillary rise in its Section 11.8 [@urone2022]. Its tables of surface tensions and contact angles are the ones this chapter uses. It also works through the rise of sap in a tree.
- **Water.** The NIST WebBook gives the surface tension, the density and the viscosity of water along its saturation curve [@lemmon2026]. It computes the surface tension from the formula of the IAPWS [@iapws2014] and the density from the formulation of Wagner and Pruss [@wagner2002].
- **Capillarity.** De Gennes, Brochard-Wyart and Quéré give a short and clear book on drops, puddles, wetting and capillary rise, with simple experiments [@degennes2004]. The book treats the thickness of a puddle and the rough leaves of the lotus.
- **Viscosity of water.** The viscosity in the WebBook comes from the formulation of Huber and his team, which the IAPWS adopted in 2008 [@huber2009].
- **Slow flows.** Purcell's talk on life at low Reynolds number explains why a bacterium cannot coast and why the scallop gets nowhere [@purcell1977]. It needs few equations.
- **Raindrops.** Gunn and Kinzer timed the fall of drops of water in still air, from the smallest to the largest raindrops [@gunn1949]. @fig:srf-terminal uses their table.
- **Tall trees.** Koch and his team measured the tallest redwoods [@koch2004]. They estimated how tall a tree can grow while it still lifts water to its leaves.

## Model limits

- **A clean surface.** The values of $\gamma$ in @tbl:srf-gamma belong to clean liquids. A trace of soap or grease lowers the surface tension of water, so water in a glass that is not clean pulls less.
- **A count of neighbours.** The estimate from six neighbours in @sec:srf-surface-tension gives the size of $\gamma$, but it is 1.7 times too large. Real water molecules have about four close neighbours, held by hydrogen bonds in changing patterns.
- **One contact angle.** @eq:srf-young gives one angle for each pair of liquid and solid. On a real surface with dust and scratches, a front that moves forward has a larger angle than a front that moves back. This is why drops stick to a tilted window.
- **A narrow tube.** @eq:srf-jurin needs $r \ll \ell_\mathrm{c}$, so that the meniscus is a part of a sphere and holds little water of its own. At $r = \ell_\mathrm{c}$ the rise is well below the value of the formula.
- **At rest.** @eq:srf-jurin gives the height after the water has stopped. It says nothing about how long it takes to get there, which depends on how fast water can flow through the tube.
- **A wide puddle.** @eq:srf-puddle holds for a puddle much wider than $\ell_\mathrm{c}$. A smaller drop is thinner, and a drop much smaller than $\ell_\mathrm{c}$ is a part of a sphere.
- **A simple fluid.** @eq:srf-viscosity holds for water, air and oil, whose $\eta$ does not depend on how fast they are sheared. Ketchup, paint and custard are not like that, and their $\eta$ changes with the stirring.
- **A slow sphere.** @eq:srf-stokes needs $\mathrm{Re} \ll 1$ with the diameter, a sphere far from any wall and a fluid at rest far away. Above $\mathrm{Re}$ near 1 the drag grows faster than $v$, and above about 1000 it grows nearly as $v^2$.
- **A rough spin-down.** The time $H/\sqrt{\nu\Omega}$ of @ex:srf-spin-down is a scale, not a precise answer. Real tea does not turn as a solid body, and the walls slow it too.

## Uses today

- **Wicks.** The wick of a candle lifts molten wax to the flame by capillary rise between its threads. Oil lamps and the fibre tips of marker pens work in the same way.
- **Test strips.** A rapid test for an illness draws a drop of the sample along a strip of paper or fibre by capillary rise. On its way it passes lines that change colour.
- **Washing.** Detergents lower the surface tension of water, so that it wets greasy cloth and dishes and gets into the gaps between fibres.
- **Clothes that shed rain.** Rain jackets and some tents carry a coating on which water has a large contact angle, so drops roll off. Surfaces copied from the lotus leaf clean themselves as the drops roll.
- **Falling ball viscometers.** Labs measure the viscosity of oils and syrups by timing a ball between two marks, as in @exr:srf-falling-ball.
- **Settling tanks.** Water works let muddy water stand in wide tanks, where the grains sink by @eq:srf-terminal. Fine clay that would take days is made to clump into larger flakes first.
- **Printing.** Ink jet printers fire drops of a few picolitres, far below $\ell_\mathrm{c}$, so the surface sets their shape. After each drop the nozzle refills by capillary rise.

## Talk about it

- A paintbrush in water has loose hairs that spread out. Lift it out, and the hairs cling together in a point. Why?
- A pond skater is light, and it stands on water. Could a mouse walk on water if it had long, thin feet? What grows faster with size, the weight or the length of the feet?
- Water forms beads on a newly waxed car and spreads on an old one. What has changed?
- A friend says that hot water cleans better because it is hotter. Use @fig:srf-gamma-temperature to add a second reason.
- Why do the bubbles in a glass of soapy water grow fewer and larger over an hour?
- Shake a jar of muddy water and let it stand. What do you see after a minute, after an hour and after a day, and why?

## Where it goes

A surface of water pulls on each metre of its edge with $\qty{0.0727}{N/m}$, and it costs the same number of joules for each square metre. This pull is small, but it does not shrink with size. Below the capillary length of $\qty{2.72}{mm}$ it beats gravity. Drops are round there, a curved surface holds a step in pressure of $2\gamma/R$, and water climbs a narrow tube to the height $2\gamma\cos\theta_\mathrm{c}/(\rho g r)$. At small scales viscosity also wins over the push of moving water. A bacterium cannot coast, and a drop of fog hangs in the air. The slow layer at the bottom of a cup sweeps the tea leaves to the centre. The next chapter leaves the kitchen for music, and for the waves that a string and a column of air carry.

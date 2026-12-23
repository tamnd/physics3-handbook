---
title: Capillary rise
---

Look at the edge of the water in a clean glass. Where the water meets the glass it does not stay flat, but curves up the wall by a few millimetres. In an old mercury thermometer the silver thread curves the other way, down at the wall. Put a thin glass tube into the water, and the water inside climbs well above the level outside. All three come from one meeting: the line where the liquid, the solid and the air touch. What happens on that line decides whether a liquid climbs a tube or is pushed down in it, and how far.

## The contact angle

Where a surface of water meets a solid, it meets it at a definite angle. On clean glass the water creeps up the wall and meets it almost along the wall. On wax a drop sits up like a bead and meets the wax at a steep angle (@fig:srf-contact-angle). Each pair of liquid and solid has its own angle.

::: definition def:srf-contact-angle (Contact angle)
The **contact angle** $\theta_\mathrm{c}$ is the angle between the surface of a liquid and the surface of a solid where they meet. It is measured through the liquid. A liquid *wets* a solid when $\theta_\mathrm{c}$ is less than $\qty{90}{°}$, and it does not wet it when $\theta_\mathrm{c}$ is larger than $\qty{90}{°}$.
:::

::: figure fig:srf-contact-angle {fig=b1-08-contact-angle width=1}
The contact angle $\theta_\mathrm{c}$, measured through the liquid. (a) Water on clean glass spreads, with $\theta_\mathrm{c}$ near $\qty{0}{°}$. (b) Water on paraffin wax sits as a drop, with $\theta_\mathrm{c} = \qty{107}{°}$. (c) Water on a waxy leaf with small bumps rests on their tips with air between them, and $\theta_\mathrm{c}$ is above $\qty{150}{°}$. The drawing is not to scale.
:::

The angle comes from three pulls at the line. The surface of the water pulls with $\gamma$ along itself. The face between the solid and the air pulls the line outwards with its own tension $\gamma_\mathrm{sg}$. The face between the solid and the liquid pulls it inwards with $\gamma_\mathrm{sl}$. Along the solid the three must balance, so
$$ \gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c} . $$ {#eq:srf-young}
Young wrote this balance in 1805 [@young1805]. If the solid holds the liquid more strongly than the air, $\gamma_\mathrm{sl}$ is small, $\cos\theta_\mathrm{c}$ is near 1, and the liquid wets. On wax the water is held weakly, $\gamma_\mathrm{sl}$ is large, and $\cos\theta_\mathrm{c}$ is negative. @tbl:srf-contact lists a few measured angles.

: Contact angles of some liquids on some solids [@urone2022]. {#tbl:srf-contact}

| Liquid and solid | $\theta_\mathrm{c}$ (°) |
|:---|---:|
| water and glass | 0 |
| ethyl alcohol and glass | 0 |
| kerosene and glass | 26 |
| water and silver | 90 |
| water and paraffin wax | 107 |
| mercury and glass | 140 |

Some leaves do better than wax. On the leaf of the lotus the wax sits on tiny bumps, and a drop rests on their tips with air in between. The angle passes $\qty{150}{°}$, and drops roll off and carry the dust with them [@degennes2004].

The angle also sets the thickness of a wide puddle, the one that @sec:srf-pressure-in-drops left open. Take one metre of the edge of a puddle of thickness $e$, and find the horizontal forces on the water near the edge. The pressure of the water pushes it outwards with $\rho g e^2/2$, the mean pressure $\rho g e/2$ on the height $e$. The surface on top pulls it inwards with $\gamma$. At the solid the two faces pull with $\gamma_\mathrm{sg} - \gamma_\mathrm{sl} = \gamma\cos\theta_\mathrm{c}$ outwards, by @eq:srf-young. The balance is $\rho g e^2/2 = \gamma(1 - \cos\theta_\mathrm{c})$, so
$$ e = 2\ell_\mathrm{c}\sin\frac{\theta_\mathrm{c}}{2} , $$ {#eq:srf-puddle}
with the capillary length of @eq:srf-capillary-length. A puddle of water on wax is $2 \times \qty{2.72}{mm} \times \sin\qty{53.5}{°} = \qty{4.37}{mm}$ thick. On clean glass, with $\theta_\mathrm{c}$ near zero, water spreads into a film much thinner than a millimetre.

## Jurin's law

Now stand a narrow glass tube of inner radius $r$ in water. The water wets the glass, so near the wall its surface turns up. In a tube narrower than $\ell_\mathrm{c}$ the whole surface across the tube curves into a hollow, the *meniscus*. The surface pulls the wall down all round the contact line, and the wall pulls the water up in return. The water climbs until the weight of the column balances this pull (@fig:srf-tubes).

::: figure fig:srf-tubes {fig=b1-08-tubes width=1 interactive=srf-capillary}
Capillary rise in three glass tubes of different inner radii. The water stands highest in the narrowest tube. Right: the forces on the raised column of radius $r$ and height $h$. At the wall the column is pulled up with $\gamma\cos\theta_\mathrm{c}$ on each metre of the contact line of length $2\pi r$. The weight $\rho g\,\pi r^2 h$ pulls down. The widths are not to scale. In the moving figure, sliders set the radius, the contact angle and the liquid, and the column rises or sinks.
:::

The contact line runs round the inside of the tube, with the length $2\pi r$. On each metre of it the surface pulls with $\gamma$ along itself. The surface leaves the wall at the angle $\theta_\mathrm{c}$, so the upward part of the wall's pull on the water is $\gamma\cos\theta_\mathrm{c}$. The column above the outside level has the volume $\pi r^2 h$ and the weight $\rho g\,\pi r^2 h$. At rest the two are equal: $2\pi r\,\gamma\cos\theta_\mathrm{c} = \rho g\,\pi r^2 h$. So the height of the rise is
$$ h = \frac{2\gamma\cos\theta_\mathrm{c}}{\rho g r} = \frac{2\ell_\mathrm{c}^2\cos\theta_\mathrm{c}}{r} . $$ {#eq:srf-jurin}
Jurin found in 1718 that the height goes as one over the radius of the tube [@jurin1718], and @eq:srf-jurin bears his name. The Laplace pressure gives the same answer. The meniscus is a part of a sphere of radius $r/\cos\theta_\mathrm{c}$. By @eq:srf-laplace the water under it is below the pressure of the air by $2\gamma\cos\theta_\mathrm{c}/r$. That suction holds up a column with $\rho g h$ equal to it.

::: definition def:srf-capillary-rise (Capillary rise)
**Capillary rise** is the climb of a liquid in a narrow tube or gap above the level of the liquid outside. The pull of its surface where it wets the wall drives the climb. For a round tube of radius $r$ much smaller than $\ell_\mathrm{c}$, clean and at rest, the height is given by @eq:srf-jurin. A liquid that does not wet the wall is pushed down instead, and $h$ is negative.
:::

The conditions matter. The tube must be much narrower than $\ell_\mathrm{c}$, or the meniscus is no longer a part of a sphere and its own water adds weight. The wall must be clean and wet, since grease raises $\theta_\mathrm{c}$. The height is measured from the outside level to the bottom of the meniscus, after the water has come to rest.

::: example ex:srf-tube (A glass tube and a tall tree)
How high does water at $\qty{20}{°C}$ climb in a clean glass tube of inner radius $\qty{0.50}{mm}$? What radius would lift it $\qty{100}{m}$?

*Estimate.* By @eq:srf-jurin, $h = 2\ell_\mathrm{c}^2/r$ with $\ell_\mathrm{c}$ near $\qty{3}{mm}$. That gives $2 \times 9/0.5 = 36$ millimetres, a few centimetres.

*Solution.* Water wets glass, so $\cos\theta_\mathrm{c} = 1$, and
$$ h = \frac{2 \times \qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{5.0e-4}{m}} = \qty{0.0297}{m} = \qty{2.97}{cm} . $$
The height goes as $1/r$. For $\qty{100}{m}$ the radius must be smaller by the factor $\qty{100}{m}/\qty{0.0297}{m} = 3370$, so
$$ r = \frac{2\gamma}{\rho g h} = \frac{2 \times \qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{100}{m}} = \qty{1.48e-7}{m} = \qty{0.148}{µm} . $$

*Check.* The tube of $\qty{0.50}{mm}$ is about a fifth of $\ell_\mathrm{c}$, narrow enough for @eq:srf-jurin. A tube of $\qty{0.148}{µm}$ is several hundred times thinner than a hair.
:::

This also answers the two questions at the start of the chapter. The water stands highest in the thinnest tube, and in a tube as wide as a finger it hardly rises. A drop of washing-up liquid lowers $\gamma$ to about half, and the water in each narrow tube sinks to about half its height.

Mercury does the opposite. It does not wet glass, with $\theta_\mathrm{c} = \qty{140}{°}$, and its meniscus bulges up in the middle. In a glass tube of radius $\qty{0.50}{mm}$, @eq:srf-jurin gives $h = 2 \times \qty{0.465}{N/m} \times \cos\qty{140}{°}/(\qty{13600}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{5.0e-4}{m}) = \qty{-1.07}{cm}$. The mercury stands $\qty{1.07}{cm}$ below the outside level.

@fig:srf-jurin-log draws @eq:srf-jurin on log axes, where one over the radius is a straight line falling one decade in height for each decade in radius. The line holds for $r$ well below $\ell_\mathrm{c}$. Near $\ell_\mathrm{c}$ the rise stops following it and falls to the small curl at the wall of a wide glass.

::: figure fig:srf-jurin-log {fig=b1-08-jurin-log width=0.85}
The height of capillary rise of water at $\qty{20}{°C}$ in a clean glass tube against its inner radius, on log axes, by @eq:srf-jurin. The line falls by one decade in height for each decade in radius. The marks show a tube of $\qty{0.5}{mm}$, a vessel of a tree of $\qty{25}{µm}$, and the radius of $\qty{0.13}{µm}$ that the tallest tree would need. The shaded band near $\ell_\mathrm{c} = \qty{2.72}{mm}$ is where @eq:srf-jurin stops holding.
:::

## Water between two plates

Two flat glass plates held face to face with a narrow gap $d$ behave like a tube, but with a straight contact line. Take one metre along the plates. The water is pulled up with $\gamma\cos\theta_\mathrm{c}$ along a line on each plate, so with $2\gamma\cos\theta_\mathrm{c}$ in all. The raised water is a sheet of thickness $d$ and height $h$, with the weight $\rho g\,d h$ for each metre. The balance gives
$$ h = \frac{2\gamma\cos\theta_\mathrm{c}}{\rho g d} , $$ {#eq:srf-plates}
the height in a round tube of radius $d$. A gap of $\qty{0.20}{mm}$ lifts water $\qty{7.42}{cm}$.

Now let the plates touch along one vertical edge. Put a coin of thickness $d_0$ between them at the distance $x_0$ from that edge (@fig:srf-wedge). The gap grows in proportion to the distance $x$ from the edge, $d = d_0 x/x_0$. Put this into @eq:srf-plates, and
$$ h\,x = \frac{2\gamma\cos\theta_\mathrm{c}\,x_0}{\rho g d_0} . $$ {#eq:srf-wedge}
The product of the height and the distance is the same all along the plates, so the water line is a hyperbola. With a coin of $\qty{1.5}{mm}$ at $x_0 = \qty{10}{cm}$, the product is $\qty{9.90}{cm^2}$. The water stands $\qty{0.99}{cm}$ high at the coin, $\qty{1.98}{cm}$ at $\qty{5}{cm}$ and $\qty{4.95}{cm}$ at $\qty{2}{cm}$. Near the touching edge it climbs to the top of the plates.

::: figure fig:srf-wedge {fig=b1-08-wedge width=0.85}
Two glass plates touch along their left edge and are held apart by a coin of thickness $d_0 = \qty{1.5}{mm}$ at $x_0 = \qty{10}{cm}$. Coloured water between them rises along the hyperbola $h x = \qty{9.90}{cm^2}$ of @eq:srf-wedge. The inset shows the plates from above, with the gap $d$ growing in proportion to $x$.
:::

@eq:srf-wedge needs the gap to be much narrower than $\ell_\mathrm{c}$. At the coin the gap is $\qty{1.5}{mm}$, more than half of $\ell_\mathrm{c}$, so the line there falls a little below the hyperbola. Near the touching edge the gap is tiny, and the water fills it.

## Towels, soil and trees

A paper towel is a tangle of fibres with gaps between them of tens of micrometres. By @eq:srf-jurin a pore of radius $\qty{25}{µm}$ would lift water $\qty{0.59}{m}$, more than the length of the sheet. The towel never gets that far in a minute. Water must flow through gaps that narrow, and the longer the wet part, the slower it creeps. Soil holds water in the same way. In coarse gravel with pores of $\qty{1}{mm}$ the water rises $\qty{1.5}{cm}$ above the water table. Pores of $\qty{10}{µm}$ in fine silt would lift it $\qty{1.5}{m}$. That water stays within reach of roots between rains.

Can capillary rise also carry water to the top of a tree? The vessels that carry water in wood have radii down to about $\qty{25}{µm}$ [@urone2022], and by @eq:srf-jurin they lift water only $\qty{0.59}{m}$. The tallest known tree stands $\qty{112.7}{m}$ high [@koch2004]. By @eq:srf-jurin it would need vessels of $\qty{0.13}{µm}$, and water could hardly flow through tubes so thin. Trees lift their water another way. Water evaporates from the leaves, and the water behind it in the vessels is pulled up to take its place. Water holds together well enough to be pulled like a rope, as long as it fills the vessels without bubbles [@urone2022]. At the top of the tallest tree the water is pulled with at least $\rho g h = \qty{1.10}{MPa}$ more than at its foot.

::: check chk:srf-capillary-rise
1. How high does water at $\qty{20}{°C}$ climb in a glass tube of inner radius $\qty{1.0}{mm}$?
2. Water rises $\qty{3.0}{cm}$ in a tube. How high does it rise in a tube of half the radius?
3. By @tbl:srf-contact, does water rise or fall in a narrow silver tube? Why?
:::

---
title: How high can a mountain be?
---

A mountain presses on the rock under it. The higher the mountain, the larger the pressure, and at some height the rock at the base gives way. It flows sideways, and the mountain sinks until the pressure is small enough again. This section finds that height and tests it against the tallest mountains of eleven bodies of the solar system.

## The pressure at the base

Take a column of rock of height $h$ and density $\rho$, on a body with the gravity $g$ at its surface. Its weight per area of its base is the pressure
$$ p = \rho g h , $$ {#eq:phe-column-pressure}
the same law as for a column of water. Rock carries a pressure up to a limit $\sigma_\mathrm{y}$, the **yield stress**. Above it the rock crushes or flows. So a mountain stands only while $\rho g h \le \sigma_\mathrm{y}$, and from this bound
$$ h \le h_\mathrm{max} = \frac{\sigma_\mathrm{y}}{\rho g} . $$ {#eq:phe-hmax}
For a given rock, $h_\mathrm{max}$ goes as $1/g$. A planet with half of our gravity can carry mountains twice as high. @fig:phe-column shows the column and the pressure at its base.

::: figure fig:phe-column {fig=f1-11-column width=0.8}
A column of rock of height $h$ on the ground of a body with the gravity $g$. The weight of the column, $\rho g h$ for each area of its base, presses on the rock under it. Where this pressure is larger than the yield stress $\sigma_\mathrm{y}$, the rock at the base flows to the sides.
:::

Granite has the density $\qty{2700}{kg/m^3}$. Under a press in a laboratory it breaks at $\qty{1e8}{Pa}$ to $\qty{3e8}{Pa}$. Rock far down in a mountain is held in from the sides, and this makes it stronger. Take $\sigma_\mathrm{y} = \qty{3e8}{Pa}$ as the round value for strong rock.

::: example ex:phe-earth-peak (The highest mountain on the Earth and on Mars)
Find $h_\mathrm{max}$ on the Earth and on Mars for rock with $\sigma_\mathrm{y} = \qty{3e8}{Pa}$ and $\rho = \qty{2700}{kg/m^3}$.

*Inputs.* $g = \const{g}$ on the Earth. On Mars $g = GM/R^{2} = \qty{3.72}{m/s^2}$, from the mass and the radius of `nasa-planets`.

*The Earth.* By @eq:phe-hmax, $h_\mathrm{max} = \qty{3e8}{Pa}/(\qty{2700}{kg/m^3} \times \const{g}) = \qty{11.3}{km}$.

*Mars.* The rock is the same, so $h_\mathrm{max}$ grows by the ratio of the gravities, 2.64. It is 30 km.

*Check.* Mauna Kea rises 10.2 km from the floor of the ocean, and Olympus Mons 21.9 to 26 km from its base [@wikipeaks2026]. Both are below the bound and near it. The yield stress is known to a factor of two, so the bound is too.
:::

## The mountains of the solar system

The data set `planet-peaks` gives the tallest mountain, from base to peak, on eleven bodies. Where the source gives a range of the height, the data set keeps it. With the masses and the radii of `nasa-planets`, each body gets its gravity $g = GM/R^{2}$. @fig:phe-peaks plots the height against $1/g$ on log axes. The line is @eq:phe-hmax for strong rock. On log axes it is a straight line of slope 1.

::: figure fig:phe-peaks {fig=f1-11-peaks width=1 interactive=phe-mountain-gravity}
The tallest mountain from base to peak on eleven bodies, against one over the gravity at the surface, on log axes, from `planet-peaks` and `nasa-planets`. Full dots are bodies of rock, open dots bodies of ice and rock. Bars give the range of the height in the source, and an arrow down marks a height given as an upper limit. The line is the bound $\sigma_\mathrm{y}/(\rho g)$ for strong rock.
:::

All eleven peaks lie below the line, so the bound holds. But only the Earth and Mars come near it, at 0.90 and 0.73 of the bound. Venus reaches half of it, and Io a quarter. The Moon and Mercury reach a tenth, and Vesta and the bodies of ice less than a twentieth. The bound says how high a mountain can be, not how high it is. Something must also build the mountain. On the Earth, Venus, Mars and Io, volcanoes pile up lava, and the crust is pushed up into ridges. The Moon and Mercury have been cold for billions of years, and their mountains are the rims of old craters. Ice flows under a smaller stress than rock, so the bound for the bodies of ice lies far below the line. For Vesta the bound is larger than the body itself, and the last part of this section takes up what that means.

## When a body is round

A large body is round because its gravity flattens anything that sticks out too far. A small body can keep an irregular shape, like a potato. Where is the change? Set the highest mountain equal to the radius $R$ of the body itself.

::: derivation der:phe-round (The radius at which a body becomes round)
A body of uniform density $\rho$ has the mass $\frac{4}{3}\pi\rho R^{3}$, so its surface gravity is
$$ g = \frac{GM}{R^{2}} = \frac{4}{3}\pi G \rho R . $$
Put it into @eq:phe-hmax:
$$ \frac{h_\mathrm{max}}{R} = \frac{3\sigma_\mathrm{y}}{4\pi G \rho^{2} R^{2}} . $$ {#eq:phe-h-over-r}
The ratio falls as $1/R^{2}$. It is 1 at the radius
$$ R_\mathrm{round} = \sqrt{\frac{3\sigma_\mathrm{y}}{4\pi G\rho^{2}}} . $$ {#eq:phe-round}
:::

With $\sigma_\mathrm{y} = \qty{3e8}{Pa}$ and $\rho = \qty{2700}{kg/m^3}$, @eq:phe-round gives $R_\mathrm{round} = \qty{380}{km}$. A body of rock much smaller than this can hold any shape, and a body much larger must be nearly round. The asteroid Vesta, with a mean radius of 261 km, is below the limit. By `planet-peaks` its three axes are 569 km, 554 km and 452 km. The central peak of its largest crater rises 20 to 22 km. Ceres, with 470 km, is above the limit and round. @fig:phe-round shows @eq:phe-h-over-r with the tallest peaks of `planet-peaks` as parts of the radius of their bodies.

::: figure fig:phe-round {fig=f1-11-round width=0.8}
The height of a mountain as a part of the radius of its body, against the radius, on log axes. The line is the bound of @eq:phe-h-over-r for strong rock. It crosses 1 at 380 km. The dots are the tallest peaks of `planet-peaks`, full for rock and open for ice, with bars for the ranges of the heights.
:::

::: check chk:phe-mountains
1. A planet has the gravity $\qty{5}{m/s^2}$ and is made of granite. Find $h_\mathrm{max}$.
2. A body of ice has a third of the density and a hundredth of the yield stress of rock. By @eq:phe-round, how does $R_\mathrm{round}$ change?
3. Why is the Moon's tallest mountain far below its bound?
:::
